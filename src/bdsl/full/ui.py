"""Optional local Gradio launcher. Imports only on explicit invocation; never installs/shares."""
from __future__ import annotations
import copy
from .rendering import infer

def launch(ctx):
    try:
        import gradio as gr
    except ImportError as e:
        raise ValueError("Optional Gradio is not installed. Use the infer + serve + comparison viewer commands; no install attempted.") from e
    def submit(query):
        local = copy.copy(ctx)
        local.args = copy.copy(ctx.args); local.args.query = query
        result = infer(local)
        return result["predicted_gloss"], result["viewer_url"], result["reference"]
    with gr.Blocks(title="Bangla-to-BdSL research demo") as demo:
        gr.Markdown("# Bangla-to-BdSL avatar\nResearch prototype trained with synthetic Bangla inputs. Meaning review: NOT_PERFORMED. Start the local viewer server separately.")
        query = gr.Textbox(label="Bangla sentence")
        button = gr.Button("Generate motion")
        gloss = gr.Textbox(label="Predicted Names gloss")
        viewer = gr.Textbox(label="Open this local comparison viewer URL")
        reference = gr.JSON(label="Exact or nearest reference provenance")
        button.click(submit, inputs=query, outputs=[gloss, viewer, reference])
    demo.launch(server_name="127.0.0.1", server_port=ctx.args.port + 1, share=False, inbrowser=False)
    return {"status": "STOPPED", "public_share": False}
