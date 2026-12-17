"""Three distinct full-study motion families. No pretrained weights are downloaded."""
from __future__ import annotations
import math
import torch
from torch import nn
from torch.nn import functional as F
from ..features.normalize import N_FEAT
from ..models.gloss2motion import Gloss2Motion

def position_code(length, dim, device):
    t = torch.arange(length, device=device).float()[:, None]
    rates = torch.exp(torch.arange(0, dim, 2, device=device).float() * (-math.log(10000) / dim))
    out = torch.zeros(length, dim, device=device)
    out[:, 0::2], out[:, 1::2] = torch.sin(t * rates), torch.cos(t * rates)
    return out

def lengths_from_log(log_length, guard):
    if not torch.isfinite(log_length).all():
        raise ValueError("Nonfinite duration prediction")
    raw = torch.exp(log_length.clamp(-20, math.log(guard) + 4))
    return raw.round().long().clamp(2, guard), (raw > guard)

class NAR(nn.Module):
    """Existing Model B architecture with an explicit larger token-position capacity."""
    def __init__(self, n_vocab, spec, token_guard):
        super().__init__()
        self.core = Gloss2Motion(n_vocab, **spec, max_tokens=token_guard)
    def training_output(self, tokens, lengths, targets, teacher_forcing=1.0):
        pred, log_length = self.core(tokens, lengths)
        return pred, log_length, {}
    @torch.no_grad()
    def infer(self, tokens, guard):
        self.eval()
        memory, pad, log_length = self.core.encode(tokens)
        lengths, hits = lengths_from_log(log_length, guard)
        poses = self.core.decode(memory, pad, lengths)
        return [{"z": poses[i, :int(n)], "guard_hit": bool(hits[i]), "stop": "predicted_duration",
                 "log_length": float(log_length[i])} for i, n in enumerate(lengths)]

class AttentionGRU(nn.Module):
    def __init__(self, n_vocab, hidden=128, layers=2, dec_hidden=256, attention=128, dropout=.1):
        super().__init__()
        self.embedding = nn.Embedding(n_vocab, hidden, padding_idx=0)
        self.encoder = nn.GRU(hidden, hidden, layers, batch_first=True, bidirectional=True,
                              dropout=dropout if layers > 1 else 0)
        self.bridge = nn.Linear(2 * hidden, dec_hidden)
        self.key = nn.Linear(2 * hidden, attention, bias=False)
        self.query = nn.Linear(dec_hidden, attention)
        self.score = nn.Linear(attention, 1, bias=False)
        self.cell = nn.GRUCell(N_FEAT + 2 * hidden + 1, dec_hidden)
        self.pose = nn.Sequential(nn.Linear(dec_hidden + 2 * hidden, dec_hidden), nn.ReLU(), nn.Linear(dec_hidden, N_FEAT))
        self.length = nn.Linear(2 * hidden, 1)
        self.drop = nn.Dropout(dropout)
    def encode(self, tokens):
        valid = tokens != 0
        packed = nn.utils.rnn.pack_padded_sequence(self.embedding(tokens), valid.sum(1).cpu(),
                                                   batch_first=True, enforce_sorted=False)
        memory, hidden = self.encoder(packed)
        memory, _ = nn.utils.rnn.pad_packed_sequence(memory, batch_first=True, total_length=tokens.shape[1])
        pooled = (memory * valid[..., None]).sum(1) / valid.sum(1).clamp(min=1)[:, None]
        state = torch.tanh(self.bridge(torch.cat([hidden[-2], hidden[-1]], -1)))
        return memory, self.key(memory), valid, state, self.length(pooled).squeeze(-1)
    def step(self, previous, counter, memory, keys, valid, hidden):
        attention = self.score(torch.tanh(keys + self.query(hidden)[:, None])).squeeze(-1)
        attention = attention.masked_fill(~valid, -1e9).softmax(-1)
        context = torch.bmm(attention[:, None], memory).squeeze(1)
        hidden = self.cell(torch.cat([previous, context, counter[:, None]], -1), hidden)
        return self.pose(self.drop(torch.cat([hidden, context], -1))), hidden
    def training_output(self, tokens, lengths, targets, teacher_forcing=1.0):
        memory, keys, valid, hidden, log_length = self.encode(tokens)
        previous = targets.new_zeros(len(tokens), N_FEAT)
        out = []
        for t in range(targets.shape[1]):
            pose, hidden = self.step(previous, t / (lengths.float() - 1).clamp(min=1), memory, keys, valid, hidden)
            out.append(pose)
            use_target = torch.rand(len(tokens), 1, device=tokens.device) < teacher_forcing
            previous = torch.where(use_target, targets[:, t], pose)
        return torch.stack(out, 1), log_length, {}
    @torch.no_grad()
    def infer(self, tokens, guard):
        self.eval()
        memory, keys, valid, hidden, log_length = self.encode(tokens)
        lengths, hits = lengths_from_log(log_length, guard)
        previous = memory.new_zeros(len(tokens), N_FEAT)
        poses = []
        for t in range(int(lengths.max())):
            previous, hidden = self.step(previous, t / (lengths.float() - 1).clamp(min=1),
                                         memory, keys, valid, hidden)
            poses.append(previous)
        result = torch.stack(poses, 1)
        return [{"z": result[i, :int(n)], "guard_hit": bool(hits[i]), "stop": "predicted_duration",
                 "log_length": float(log_length[i])} for i, n in enumerate(lengths)]

class Progressive(nn.Module):
    """Project adaptation: causal continuous-pose decoder and positive learned counter increments.

    Counter input/targets use true training progress; inference feeds only prior predictions.
    The increment is scaled by the predicted duration, never a held-out length.
    """
    def __init__(self, n_vocab, d=192, heads=4, enc_layers=2, dec_layers=2, ff=512, dropout=.1):
        super().__init__()
        self.d = d
        self.embedding = nn.Embedding(n_vocab, d, padding_idx=0)
        self.encoder = nn.TransformerEncoder(nn.TransformerEncoderLayer(d, heads, ff, dropout, batch_first=True),
                                             enc_layers, enable_nested_tensor=False)
        self.decoder = nn.TransformerDecoder(nn.TransformerDecoderLayer(d, heads, ff, dropout, batch_first=True), dec_layers)
        self.pose_in = nn.Linear(N_FEAT + 1, d)
        self.pose_out = nn.Linear(d, N_FEAT)
        self.counter_step = nn.Linear(d, 1)
        self.length = nn.Linear(d, 1)
    def encode(self, tokens):
        pad = tokens == 0
        memory = self.encoder(self.embedding(tokens) + position_code(tokens.shape[1], self.d, tokens.device),
                              src_key_padding_mask=pad)
        keep = (~pad).float()
        pooled = (memory * keep[..., None]).sum(1) / keep.sum(1).clamp(min=1)[:, None]
        return memory, pad, self.length(pooled).squeeze(-1)
    def decode(self, previous, counters, memory, pad, log_length, lengths=None):
        t = previous.shape[1]
        q = self.pose_in(torch.cat([previous, counters[..., None]], -1)) + position_code(t, self.d, previous.device)
        causal = torch.triu(torch.ones(t, t, device=previous.device, dtype=torch.bool), diagonal=1)
        frame_pad = torch.arange(t, device=previous.device)[None] >= lengths[:, None] if lengths is not None else None
        h = self.decoder(q, memory, tgt_mask=causal, tgt_key_padding_mask=frame_pad, memory_key_padding_mask=pad)
        counter = counters + F.softplus(self.counter_step(h).squeeze(-1)) / torch.exp(log_length.clamp(0, 20))[:, None]
        return self.pose_out(h), counter
    def training_output(self, tokens, lengths, targets, teacher_forcing=1.0):
        memory, pad, log_length = self.encode(tokens)
        previous = torch.cat([torch.zeros_like(targets[:, :1]), targets[:, :-1]], 1)
        counters = torch.arange(targets.shape[1], device=tokens.device)[None] / lengths[:, None].float()
        if teacher_forcing < 1:
            with torch.no_grad():
                trial, _ = self.decode(previous, counters, memory, pad, log_length, lengths)
            alternative = torch.cat([torch.zeros_like(trial[:, :1]), trial[:, :-1]], 1)
            previous = torch.where(torch.rand_like(counters)[..., None] < teacher_forcing, previous, alternative)
        poses, predicted_counter = self.decode(previous, counters, memory, pad, log_length, lengths)
        counter_target = (torch.arange(targets.shape[1], device=tokens.device)[None] + 1) / lengths[:, None].float()
        valid = torch.arange(targets.shape[1], device=tokens.device)[None] < lengths[:, None]
        counter_loss = (predicted_counter - counter_target).abs()[valid].mean()
        return poses, log_length, {"counter_loss": counter_loss}
    @torch.no_grad()
    def infer(self, tokens, guard):
        self.eval()
        result = []
        for row in tokens:
            memory, pad, log_length = self.encode(row[None])
            previous = memory.new_zeros(1, 1, N_FEAT)
            counters = memory.new_zeros(1, 1)
            generated, counter_values = [], []
            stopped = False
            for _ in range(guard):
                poses, progress = self.decode(previous, counters, memory, pad, log_length)
                pose, counter = poses[:, -1:], progress[:, -1:]
                if not torch.isfinite(pose).all() or not torch.isfinite(counter).all():
                    raise ValueError("Nonfinite progressive prediction")
                generated.append(pose[0, 0])
                counter_values.append(float(counter[0, 0]))
                if len(generated) >= 2 and counter_values[-1] >= 1:
                    stopped = True
                    break
                previous = torch.cat([previous, pose], 1)
                counters = torch.cat([counters, counter], 1)
            result.append({"z": torch.stack(generated), "guard_hit": not stopped,
                           "stop": "predicted_counter" if stopped else "resource_guard",
                           "counter": counter_values, "log_length": float(log_length[0])})
        return result

    @torch.no_grad()
    def infer_batch(self, tokens, guard):
        """Several sentences decoded in lockstep; each row stops on its own predicted counter.
        Causal masking makes every row independent of the others (exact up to rounding)."""
        self.eval()
        memory, pad, log_length = self.encode(tokens)
        n = len(tokens)
        previous = memory.new_zeros(n, 1, N_FEAT)
        counters = memory.new_zeros(n, 1)
        generated = [[] for _ in range(n)]
        counter_values = [[] for _ in range(n)]
        active = [True] * n
        for _ in range(guard):
            poses, progress = self.decode(previous, counters, memory, pad, log_length)
            pose, counter = poses[:, -1:], progress[:, -1:]
            for i in range(n):
                if not active[i]:
                    continue
                if not torch.isfinite(pose[i]).all() or not torch.isfinite(counter[i]).all():
                    raise ValueError("Nonfinite progressive prediction")
                generated[i].append(pose[i, 0])
                counter_values[i].append(float(counter[i, 0]))
                if len(generated[i]) >= 2 and counter_values[i][-1] >= 1:
                    active[i] = False
            if not any(active):
                break
            previous = torch.cat([previous, pose], 1)
            counters = torch.cat([counters, counter], 1)
        return [{"z": torch.stack(generated[i]), "guard_hit": active[i],
                 "stop": "resource_guard" if active[i] else "predicted_counter",
                 "counter": counter_values[i], "log_length": float(log_length[i])} for i in range(n)]

def build_motion(name, n_vocab, config):
    if name == "model_b":
        return NAR(n_vocab, config[name], config["max_source_tokens"])
    if name == "attn_bigru":
        return AttentionGRU(n_vocab, **config[name])
    if name == "progressive":
        return Progressive(n_vocab, **config[name])
    raise ValueError(f"Unknown motion model: {name}")
