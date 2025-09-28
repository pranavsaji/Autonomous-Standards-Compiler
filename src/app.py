# src/app.py
from __future__ import annotations

import json
from pathlib import Path

import gradio as gr
from src.mcp.server import compile_standard, verify_system
from src.utils.pdf import extract_text_from_pdf  # <-- NEW

SOC2_SAMPLE_PATH = Path("resources/standards/soc2/soc2_cc1_excerpt.md")


def _resolve_text(standard: str, textbox_text: str, pdf_file) -> str:
    """
    If a PDF is uploaded, extract text.
    Otherwise use textbox; if empty and standard==soc2, fall back to sample.
    """
    if pdf_file is not None and getattr(pdf_file, "name", None):
        return extract_text_from_pdf(pdf_file.name)
    if (not textbox_text or textbox_text.strip() == "") and standard == "soc2":
        return SOC2_SAMPLE_PATH.read_text()
    return textbox_text


def do_compile(standard: str, text: str, pdf_file):
    text_resolved = _resolve_text(standard, text, pdf_file)
    out = compile_standard(standard, text_resolved)
    controls = json.dumps(out["compilation"]["controls"], indent=2)
    graph = json.dumps(out["graph"], indent=2)
    results = json.dumps(out["results"], indent=2)
    report = out["report"]
    return controls, graph, results, f"Audit report generated at: {report}"


def do_verify(standard: str, text: str, pdf_file, system_inventory_json: str):
    try:
        inv = json.loads(system_inventory_json) if system_inventory_json.strip() else {"systems": {}}
    except Exception as e:
        return f"Invalid JSON: {e}", "", ""
    text_resolved = _resolve_text(standard, text, pdf_file)
    out = verify_system(standard, text_resolved, inv)
    results = json.dumps(out["results"], indent=2)
    return "OK", results, f"Audit report generated at: {out['report']}"


with gr.Blocks(title="Autonomous Standards Compiler") as demo:
    gr.Markdown("# 🧮 Autonomous Standards Compiler — SOC2 Type I (V1)\nCompile → Verify → Report")

    with gr.Tab("Compile"):
        std = gr.Dropdown(choices=["soc2"], value="soc2", label="Standard")
        with gr.Row():
            txt = gr.Textbox(label="Standards Text (leave empty or combine with PDF)", lines=8)
            pdf = gr.File(label="Upload Standard as PDF", file_types=[".pdf"])
        btn = gr.Button("Compile")
        controls_out = gr.Code(label="Compiled Controls (JSON)")
        graph_out = gr.Code(label="Control Graph (JSON)")
        results_out = gr.Code(label="Verification Snapshot (JSON)")
        report_out = gr.Textbox(label="Audit Report Path", interactive=False)

        btn.click(
            do_compile,
            inputs=[std, txt, pdf],
            outputs=[controls_out, graph_out, results_out, report_out],
        )

    with gr.Tab("Verify"):
        std2 = gr.Dropdown(choices=["soc2"], value="soc2", label="Standard")
        with gr.Row():
            txt2 = gr.Textbox(label="Standards Text (leave empty or combine with PDF)", lines=8)
            pdf2 = gr.File(label="Upload Standard as PDF", file_types=[".pdf"])
        inv = gr.Code(
            label="System Inventory JSON",
            value='{\n  "systems": {\n    "auth": {"sso_enforced": true, "mfa_required": true},\n    "iam": {"offboarding_playbook": false}\n  }\n}',
        )
        vbtn = gr.Button("Verify")
        vstatus = gr.Textbox(label="Status", interactive=False)
        vresults = gr.Code(label="Results (JSON)")
        vreport = gr.Textbox(label="Audit Report Path", interactive=False)

        vbtn.click(
            do_verify,
            inputs=[std2, txt2, pdf2, inv],
            outputs=[vstatus, vresults, vreport],
        )

if __name__ == "__main__":
    demo.launch()
