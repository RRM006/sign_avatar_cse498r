"""Bangla input sentences for Model A, made on the Lab PC from FinalSheet2.xlsx.

FinalSheet2 gives each video its meaning in Bangla words (the `Names` column, the study's gloss).
Model A learns "Bangla sentence -> gloss", so each meaning also needs an input sentence. This module
makes ONE input sentence for each different meaning, with fixed rules, in a fixed order:

1. spelling fixes for common misspellings (for example মংগলবার -> মঙ্গলবার);
2. one of 348 hand-written fixes when the meaning matches one exactly (sentence_rewrites.json);
3. meanings whose words look contradictory or ambiguous keep their words and are flagged
   (`source_meaning_needs_video`);
4. case and agreement fixes that only use words already in the meaning: destination case
   ("আমি ভারত যাব" -> "আমি ভারতে যাব"), verb agreement, an existing day moved to the front,
   separated case particles joined;
5. a final "।", or "?" for a question.

It never adds a subject, action, object, time or context. When no safe change exists, the sentence
keeps the meaning's own words (type `same_as_gloss`; otherwise `expanded`). Different meanings always
get different sentences: if two meanings would end with the same sentence, one of them keeps its own
words instead. The same FinalSheet2 therefore always gives exactly the same sentences
(see `EXPECTED_FINGERPRINT`, checked by ./verify.sh and the setup checks).
"""
from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

VERSION = "lab-pc-sentences-v1"
REWRITES_FILE = Path(__file__).with_name("sentence_rewrites.json")
NEEDS_VIDEO = "source_meaning_needs_video"
# Fingerprint of the sentences made from the owner-confirmed FinalSheet2.xlsx (SHA-256
# 15348b36...ad64c) by this exact code; tested before delivery. A different value on another PC
# means the rules behave differently there, so preparation must not continue.
EXPECTED_FINGERPRINT = "a36a390fcc5d2de31523f42903b27f5351024b3297196ecf964bfdfd7284e970"
EXPECTED_FINALSHEET_SHA256 = "15348b36e11ea8f0c6f03098268a4c8b94f57d53503bee0b314afb6d6f8ad64c"


def nfc(text) -> str:
    return unicodedata.normalize("NFC", str(text))


def canonical(text) -> str:
    """The comparison form of a meaning or sentence: NFC, the punctuation । . ! ? , removed, single spaces."""
    return re.sub(r"[।.!?,\s]+", " ", nfc(text)).strip()


def _rx(pattern: str):
    return re.compile(nfc(pattern))


# 1. Spelling fixes (pattern -> replacement), applied in this order to every meaning.
_SPELLING = [(_rx(a), nfc(b)) for a, b in [
    ("মংগলবার", "মঙ্গলবার"), ("রোববার", "রবিবার"),
    ("বৃ্‌হস্পতিবার", "বৃহস্পতিবার"),
    ("বিহস্পতিবার", "বৃহস্পতিবার"), ("বুধবাব", "বুধবার"), ("দু্‌ধ", "দুধ"),
    ("আনারশ", "আনারস"), ("কাঠাল", "কাঁঠাল"), ("পেয়াজ", "পেঁয়াজ"), ("লবন", "লবণ"), ("পসন্দ", "পছন্দ"),
    ("শ্রীলংকা", "শ্রীলঙ্কা"), ("সৌদিআরব", "সৌদি আরব"), ("সৈদি আরব", "সৌদি আরব"), ("সৌদি রব", "সৌদি আরব"),
    ("হস্পিটাল|হসপিটাল|হসপিটালে", "হাসপাতাল"), ("দূর্বল", "দুর্বল"), ("সুস্থ্য", "সুস্থ"),
    ("শারিরীক|শারীরিক", "শারীরিক"), ("প্রশংসা পত্র", "প্রশংসাপত্র"), ("সনদ পত্র", "সনদপত্র"),
    ("পড়া লেখা", "পড়ালেখা"), ("খালতো", "খালাতো"), ("আত্মিয়", "আত্মীয়"), ("স্ত্রি", "স্ত্রী"),
    ("গৃহিনী|গৃহিণি", "গৃহিণী"), ("দুখিত|দুঃখীত|দুখঃখিত", "দুঃখিত"), ("ইদুর", "ইঁদুর"),
    ("আগষ্ট", "আগস্ট"), ("ফেব্রুয়ারী", "ফেব্রুয়ারি"), ("চাকরিজীবি|চাকরিজিবি", "চাকরিজীবী"),
    ("ব্যাবসায়ি|ব্যবসায়ি|ব্যাবসায়ী", "ব্যবসায়ী"), ("মুরগী", "মুরগি"), ("মাথা বেথা", "মাথাব্যথা"),
    ("শর্দি", "সর্দি"), ("গোসুল", "গোসল"), ("তুমাকে", "তোমাকে"), ("তুমার", "তোমার"),
    ("সৃতিসৌধ|স্মৃতিশৌধ", "স্মৃতিসৌধ"), ("দূরুত্ব", "দূরত্ব"), ("সহযোগীতা", "সহযোগিতা"),
    ("প্রতিবিন্ধী|প্রতিবন্দি|প্রতিবন্ধি", "প্রতিবন্ধী"), ("পোড়াশোনা|পড়াশুনা", "পড়াশোনা"), ("খুশী", "খুশি"),
    ("দেখেবে", "দেখবে"), ("লখতে|লেখতে", "লিখতে"), ("অই", "ওই"), ("ভাল(?= |$)", "ভালো"),
]]

_COUNTRY = {nfc(k): nfc(v) for k, v in {
    "অস্ট্রেলিয়া": "অস্ট্রেলিয়ায়", "আফ্রিকা": "আফ্রিকায়", "আমেরিকা": "আমেরিকায়", "ইংল্যান্ড": "ইংল্যান্ডে",
    "ইউরোপ": "ইউরোপে", "এশিয়া": "এশিয়ায়", "কানাডা": "কানাডায়", "চীন": "চীনে", "চিন": "চীনে",
    "জাপান": "জাপানে", "নেপাল": "নেপালে", "পাকিস্তান": "পাকিস্তানে", "বাংলাদেশ": "বাংলাদেশে",
    "ভারত": "ভারতে", "ভুটান": "ভুটানে", "মালদ্বীপ": "মালদ্বীপে", "রাশিয়া": "রাশিয়ায়",
    "শ্রীলঙ্কা": "শ্রীলঙ্কায়", "সৌদি আরব": "সৌদি আরবে", "বিদেশ": "বিদেশে"}.items()}
_PLACE = {nfc(k): nfc(v) for k, v in {
    "বাড়ি": "বাড়িতে", "স্কুল": "স্কুলে", "অফিস": "অফিসে", "ক্ষেত এ": "ক্ষেতে", "মসজিদ এ": "মসজিদে",
    "চিড়িয়াখানা": "চিড়িয়াখানায়", "সংসদ ভবন এ": "সংসদ ভবনে", "স্মৃতিসৌধ": "স্মৃতিসৌধে"}.items()}
_GENITIVE = {nfc(k): nfc(v) for k, v in {
    "মা": "মায়ের", "বাবা": "বাবার", "ভাই": "ভাইয়ের", "বোন": "বোনের", "চাচা": "চাচার", "মামা": "মামার",
    "হাসপাতাল": "হাসপাতালের", "স্কুল": "স্কুলের", "খালা": "খালার", "ফুফু": "ফুফুর", "খালু": "খালুর",
    "মামি": "মামির", "মামী": "মামির"}.items()}

_MONTHS = nfc("জানুয়ারি|ফেব্রুয়ারি|মার্চ|এপ্রিল|মে|জুন|জুলাই|আগস্ট|সেপ্টেম্বর|অক্টোবর|নভেম্বর|ডিসেম্বর")
_DAYS = nfc("রবিবার|সোমবার|মঙ্গলবার|বুধবার|বৃহস্পতিবার|শুক্রবার|শনিবার")
_SUBJECT = nfc("(?:আমার |তোমার |আপনার )?(?:খালাতো বোন|খালাতো ভাই|চাচাতো বোন|চাচাতো ভাই|ফুফাতো বোন|"
               "ফুফাতো ভাই|মামাতো বোন|মামাতো ভাই|ছোট বোন|ছোট ভাই|বড় বোন|বড় ভাই|বাবা|মা|বোন|ভাই|মামা|"
               "মামি|মামী|খালা|খালু|চাচা|চাচি|চাচী|ফুফা|ফুফু|ছেলে|মেয়ে|স্ত্রী|স্বামী)|আমরা সবাই|তোমরা সবাই|"
               "তারা সবাই|আমি|তুমি|আমরা|তোমরা|তারা|সে|সবাই")

# 3. Words that make a meaning look contradictory or ambiguous: keep it and flag it for a video check.
_SUSPICIOUS = _rx("(?:পাকিস্তানি যাবে|ভুটানের$|ভারত চাবি|আফ্রিকার ছবি|ভালো যাবে|ইশারা বাসা|রান্না খেতে বল|"
                  "আমি খেতে পছন্দ করে|আমি কেটে পছন্দ করে|ভাইবোনে|ওজন .+ লিটার|গতকাল.+করবো|হাস(?: |$)|দীপ|"
                  "ঘোরা|দিক দেখতে|বিচার|শাখ|ভার খা|জর(?: |$)|জোর(?: |$))")
# 4. Templates that only rearrange or inflect words that are already there.
_TRAVEL = _rx("^(" + _SUBJECT + ") (?:(" + _MONTHS + "|" + _DAYS + ")(?:তে|য়ে|য়|ে|ের)?"
              "(?: মাসে(?:ই|র)?| মাসের| এ| তে)? )?(.+?) (যাব|যাবো|যাবে|যাবা|যাবি)$")
_MONTH_ONLY = _rx("^(" + _MONTHS + ")$")
_PLACE_RX = _rx("^(?:বাড়ি|স্কুল|অফিস|ক্ষেত এ|মসজিদ এ|চিড়িয়াখানা|সংসদ ভবন এ|স্মৃতিসৌধ)$")
_MEAL = _rx("^(" + _SUBJECT + ") (" + _DAYS + ")(?:ে| এ)? (দুধ|ভাত|মাংস|মাছ|চা|কফি) "
            "(খায়|খাই|খাও|খাবে|খাবো|খাবা|খাবেহ)( না)?$")
_SEEN = _rx("^(" + _SUBJECT + ") (.+?) (দেখে নাই|দেখে নি|দেখি নাই|দেখেনি|দেখেছো)$")
_CASE_PARTICLE = _rx(" (ক্ষেত|স্কুল|মসজিদ|হাসপাতাল|সংসদ ভবন|টব) এ(?= |$)")
_GENITIVE_RX = _rx("(মা|বাবা|ভাই|বোন|চাচা|মামা|হাসপাতাল|স্কুল|খালা|ফুফু|খালু|মামি|মামী) এর "
                   "(?=বাড়ি|বাসা|রান্না|নাম|বিড়াল)")
_QUESTION = _rx("(?:^|\\s)(?:কি|কী|কেমন|কোথায়|কোথা|কবে|কখন|কয়টা|কয়টায়|কত|কিভাবে|কীভাবে|কেন|কোন সময়|"
                "কোন দিকে|কই)(?:\\s|$)")
_NOT_QUESTION = _rx("(?:আমি জানি|চাই|খুব|সুন্দর)")
_FINAL_MARK = _rx("[।.!?]+$")
_EXPERIENCER = (nfc("আমরা পাখি পছন্দ"), nfc("আমাদের পাখি পছন্দ"))


def _first_person(w: str) -> bool:
    return w == nfc("আমি") or w.startswith(nfc("আমরা"))


def _second_person(w: str) -> bool:
    return w == nfc("তুমি") or w.startswith(nfc("তোমরা"))


def _verb(subject: str, verb: str) -> str:
    """Verb form that agrees with the subject (only for verbs the meaning already has)."""
    if verb.startswith(nfc("যাব")):
        return nfc("যাব") if _first_person(subject) else nfc("যাবে")
    if verb.startswith(nfc("খাব")):
        return nfc("খাব") if _first_person(subject) else nfc("খাবে")
    if re.search(nfc("দেখে নাই|দেখে নি|দেখি নাই|দেখেনি"), verb):
        return nfc("দেখিনি") if _first_person(subject) else nfc("দেখোনি") if _second_person(subject) else nfc("দেখেনি")
    if verb == nfc("দেখেছো"):
        return nfc("দেখেছ")
    return verb


def spelling(text: str) -> str:
    for pattern, replacement in _SPELLING:
        text = pattern.sub(replacement, text)
    return re.sub(r"\s+", " ", text).strip()


def is_question(text: str) -> bool:
    return bool(_QUESTION.search(text)) and not _NOT_QUESTION.search(text)


def load_rewrites(path: Path = REWRITES_FILE) -> dict:
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    return {nfc(k): v for k, v in doc["rewrites"].items()}


def sentence_for(key: str, rewrites: dict | None = None) -> dict:
    """The input sentence for one meaning. `key` is the meaning in canonical form."""
    rewrites = load_rewrites() if rewrites is None else rewrites
    key = canonical(key)
    s = spelling(key)
    kind, method, flags = "same_as_gloss", "spelling_and_punctuation", []
    if key in rewrites:
        item = rewrites[key]
        sentence = nfc(item["sentence"])
        kind = item.get("type") or "expanded"
        if kind == "expanded" and canonical(sentence) == key:
            kind = "same_as_gloss"
        return {"sentence": sentence, "type": kind, "method": "hand_written_fix", "flags": list(item.get("flags") or [])}
    if _SUSPICIOUS.search(s):
        return {"sentence": s + "।", "type": "same_as_gloss", "method": "kept_needs_video_check",
                "flags": [NEEDS_VIDEO]}
    m = _TRAVEL.search(s)
    if m:
        subject, time, place, verb = m.group(1), m.group(2), m.group(3), m.group(4)
        agreed = _verb(subject, verb)
        if place in _COUNTRY:
            when = ""
            if time:
                when = time + (nfc(" মাসেই") if nfc("মাসেই") in key else nfc(" মাসে")) if _MONTH_ONLY.search(time) else time
            s = (when + " " if when else "") + subject + " " + _COUNTRY[place] + " " + agreed
            kind, method = "expanded", "destination_case"
        elif _PLACE_RX.search(place):
            s = (time + " " if time else "") + subject + " " + _PLACE[place] + " " + agreed
            kind, method = "expanded", "destination_case"
        elif agreed != verb:
            s = re.sub(re.escape(verb) + "$", agreed, s)
            kind = "same_as_gloss" if (verb == nfc("যাবো") and _first_person(subject)) else "expanded"
            method = "verb_agreement"
    m = _MEAL.search(s) if kind == "same_as_gloss" else None
    if m:
        s = m.group(2) + " " + m.group(1) + " " + m.group(3) + " " + _verb(m.group(1), m.group(4)) + (m.group(5) or "")
        kind, method = "expanded", "existing_day_first"
    m = _SEEN.search(s) if kind == "same_as_gloss" else None
    if m:
        s = m.group(1) + " " + m.group(2) + " " + _verb(m.group(1), m.group(3))
        kind, method = "expanded", "verb_agreement"
    joined = _CASE_PARTICLE.sub(lambda x: " " + x.group(1) + nfc("ে"), s)
    joined = _GENITIVE_RX.sub(lambda x: _GENITIVE[x.group(1)] + " ", joined)
    if joined != s:
        s, kind, method = joined, "expanded", "case_particles_joined"
    if s == _EXPERIENCER[0]:
        s, kind, method = _EXPERIENCER[1], "expanded", "experiencer_case"
    sentence = _FINAL_MARK.sub("", s) + ("?" if is_question(s) else "।")
    if canonical(sentence) == key:
        kind = "same_as_gloss"
    return {"sentence": sentence, "type": kind, "method": method, "flags": flags}


def _own_words(key: str, flags) -> dict:
    return {"sentence": key + ("?" if is_question(key) else "।"), "type": "same_as_gloss",
            "method": "own_words_kept_unique", "flags": list(flags)}


def generate(rows, rewrites: dict | None = None) -> dict:
    """Sentences for a list of {"index", "gloss"} rows in sheet order.

    Returns per-meaning results (`meanings`, in first-appearance order), per-row results (`rows`),
    `related_groups` (meanings that would have had the same sentence: near-duplicates, which the
    split keeps in one set), counts (`stats`) and a `fingerprint` of the whole table.
    """
    rewrites = load_rewrites() if rewrites is None else rewrites
    order, out = [], {}
    for r in rows:
        key = canonical(r["gloss"])
        if not key:
            raise ValueError(f"Index {r['index']} has an empty meaning in FinalSheet2.xlsx")
        if key not in out:
            order.append(key)
            out[key] = sentence_for(key, rewrites)
    used_rewrites = sum(k in rewrites for k in order)
    kept_unique = 0
    parent = {k: k for k in order}       # meanings whose sentences clashed: near-duplicates

    def root(k):
        while parent[k] != k:
            parent[k] = parent[parent[k]]
            k = parent[k]
        return k

    while True:
        groups = defaultdict(list)
        for key in order:
            groups[canonical(out[key]["sentence"])].append(key)
        clashes = [(text, keys) for text, keys in groups.items() if len(keys) > 1]
        if not clashes:
            break
        for text, keys in clashes:
            keeper = text if text in keys else keys[0]
            for key in keys:
                parent[root(key)] = root(keeper)
                if key != keeper:
                    out[key] = _own_words(key, out[key]["flags"])
                    kept_unique += 1
    related = defaultdict(list)
    for key in order:
        related[root(key)].append(key)
    related_groups = [keys for keys in related.values() if len(keys) > 1]
    table = []
    for r in rows:
        g = out[canonical(r["gloss"])]
        table.append({"index": str(r["index"]), "gloss": r["gloss"], "sentence": g["sentence"],
                      "type": g["type"], "method": g["method"], "flags": g["flags"]})
    stats = {"rows": len(table), "meanings": len(order),
             "expanded_meanings": sum(out[k]["type"] == "expanded" for k in order),
             "same_as_gloss_meanings": sum(out[k]["type"] == "same_as_gloss" for k in order),
             "expanded_rows": sum(t["type"] == "expanded" for t in table),
             "same_as_gloss_rows": sum(t["type"] == "same_as_gloss" for t in table),
             "hand_written_fixes_used": used_rewrites, "kept_own_words_to_stay_unique": kept_unique,
             "near_duplicate_meaning_groups": len(related_groups),
             "flagged_needs_video_meanings": sum(NEEDS_VIDEO in out[k]["flags"] for k in order)}
    return {"version": VERSION, "meanings": [{"key": k, **out[k]} for k in order], "rows": table,
            "related_groups": related_groups, "stats": stats, "fingerprint": fingerprint(table)}


def fingerprint(table) -> str:
    """SHA-256 of (Index, sentence, type) for every row, in sheet order."""
    payload = json.dumps([[t["index"], t["sentence"], t["type"]] for t in table], ensure_ascii=False,
                         separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def read_finalsheet(path) -> list[dict]:
    """FinalSheet2.xlsx rows as {"index", "gloss"} in sheet order (read-only)."""
    from bdsl.full.common import index
    from bdsl.full.data import workbook_rows
    rows, seen = [], set()
    for r in workbook_rows(path, ("Index", "Names")):
        if r["Index"] is None or str(r["Index"]).strip() == "":
            continue
        key = index(r["Index"])
        if key in seen:
            raise ValueError(f"Index {key} appears twice in {Path(path).name}")
        if not isinstance(r["Names"], str) or not canonical(r["Names"]):
            raise ValueError(f"Index {key} has no meaning (Names) in {Path(path).name}")
        seen.add(key)
        rows.append({"index": key, "gloss": r["Names"]})
    return rows
