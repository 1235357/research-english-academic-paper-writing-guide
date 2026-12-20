#!/usr/bin/env python3
"""Zero-dependency draw.io (mxGraph XML) helper for academic paper diagrams.

Python 3 stdlib only. UTF-8 LF. Companion to:
  references/playbooks/22-drawio-browser-visual-workflow.md
  references/playbooks/14-figure-schema-and-rendering-gate.md
  references/playbooks/20-egm-cold-read-acceptance-gate.md

Subcommands:
  scaffold      Generate ZLab + Yu Jing compliant starter .drawio XML
                for contrast, pipeline, or grid archetypes.
  audit         Deterministic XML linter for DRAW.1-DRAW.4 checks.
  preview-html  Project .drawio XML into a self-contained offline SVG/HTML.
  export        Export PDF/PNG via local draw.io CLI, or auto-fallback to
                headless Chrome/Edge rendering preview-html + install notes.

Usage:
  python -B scripts/drawio_helper.py scaffold --archetype pipeline -o fig.drawio
  python -B scripts/drawio_helper.py audit fig.drawio [--json] [--strict]
  python -B scripts/drawio_helper.py preview-html fig.drawio -o fig.html
  python -B scripts/drawio_helper.py export fig.drawio [--out-dir out] [--pdf] [--png]
"""

from __future__ import annotations

import argparse
import base64
import html
import json
import math
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import xml.etree.ElementTree as ET
import zlib
from dataclasses import dataclass
from typing import Any

# Canonical ZLab FG.5 / FG.4 palette
ZLAB_PURPLE = "#483e8c"
ZLAB_BLUE = "#1b76d2"
ZLAB_ORANGE = "#dc8969"
INK_BLACK = "#000000"
BG_PANEL = "#f4f5f7"
BG_PANEL_ALT = "#eef2f7"
BG_PANEL_WARM = "#faf2ee"
WHITE = "#ffffff"

SERIF_PATTERNS = (
    "times new roman",
    "times",
    "georgia",
    "palatino",
    "garamond",
    "cambria",
    "bookman",
    "computer modern",
    "libertine",
    "crimson",
    "minion",
    "baskerville",
    "courier",
)

# Short technical acronyms allowed in ALL CAPS inside diagram labels (DRAW.3).
ALLOWED_ACRONYMS = frozenset({
    "AI", "API", "AUC", "BN", "CPU", "CNN", "CSS", "CV", "DPO", "EMA", "FFN",
    "FLOP", "FPS", "GAN", "GNN", "GPU", "GRU", "HTML", "HTTP", "ID", "IO",
    "JSON", "KL", "KV", "LLM", "LN", "LSTM", "MAE", "MAP", "MHSA", "ML", "MLP",
    "MSE", "NLP", "OCR", "ODE", "PDF", "PNG", "QA", "RAG", "RAM", "RELU", "RGB",
    "RL", "RLHF", "RNN", "ROI", "SGD", "SQL", "SSL", "SVG", "TPU", "UI", "URL",
    "UX", "VAE", "VIT", "VLM", "VQA", "XML", "YAML",
})

# Common ALL-CAPS words that indicate shouting/AI-slop even as a single token.
KNOWN_SLOP_SINGLE_CAPS = frozenset({
    "OVERVIEW", "PIPELINE", "ARCHITECTURE", "FRAMEWORK", "SYSTEM", "MODULE",
    "STAGE", "PHASE", "STEP", "INPUT", "OUTPUT", "RESULT", "RESULTS", "SUMMARY",
    "METHOD", "MODEL", "ENCODER", "DECODER", "FEATURE", "FEATURES", "FUSION",
    "ATTENTION", "LOSS", "TRAINING", "INFERENCE", "BASELINE", "PROPOSED",
    "OURS", "PRIOR", "LEGACY", "EXAMPLE", "CONTEXT", "WORKFLOW", "PROCESS",
    "DIAGRAM", "FIGURE", "TABLE", "METRIC", "METRICS", "SCORE", "SCORES",
    "DATA", "DATASET", "BENCHMARK", "ANALYSIS", "ABLATION", "KEY", "CORE",
    "MAIN", "NOTE", "NOTES", "GOAL", "PROBLEM", "SOLUTION", "INSIGHT",
    "BACKGROUND", "EVALUATION", "OPTIMIZATION", "ALIGNMENT", "RETRIEVAL",
    "MEMORY", "AGENT", "TOOLS", "TASK", "TASKS", "LABEL", "LABELS", "QUERY",
    "EMBEDDING", "TOKENS", "PROJECTION", "CLASSIFIER", "PREDICTION",
    "EXTRACTION", "REPRESENTATION", "CONTRAST", "COMPARISON",
})


def _xml_attr(val: str) -> str:
    return (
        html.escape(str(val), quote=True)
        .replace("\r\n", "&#xa;")
        .replace("\r", "&#xa;")
        .replace("\n", "&#xa;")
    )


def _cell_vertex(
    cid: str,
    value: str,
    x: float,
    y: float,
    w: float,
    h: float,
    style: str,
    parent: str = "1",
) -> str:
    return (
        f'        <mxCell id="{_xml_attr(cid)}" value="{_xml_attr(value)}" '
        f'style="{_xml_attr(style)}" vertex="1" parent="{_xml_attr(parent)}">\n'
        f'          <mxGeometry x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" as="geometry"/>\n'
        f'        </mxCell>'
    )


def _cell_edge(
    cid: str,
    source: str,
    target: str,
    style: str,
    value: str = "",
    parent: str = "1",
    points: list[tuple[float, float]] | None = None,
) -> str:
    pts_xml = ""
    if points:
        items = "".join(
            f'<mxPoint x="{px:g}" y="{py:g}"/>' for px, py in points
        )
        pts_xml = f'\n            <Array as="points">{items}</Array>\n          '
    geom = f'<mxGeometry relative="1" as="geometry">{pts_xml}</mxGeometry>'
    return (
        f'        <mxCell id="{_xml_attr(cid)}" value="{_xml_attr(value)}" '
        f'style="{_xml_attr(style)}" edge="1" parent="{_xml_attr(parent)}" '
        f'source="{_xml_attr(source)}" target="{_xml_attr(target)}">\n'
        f'          {geom}\n'
        f'        </mxCell>'
    )


def _wrap_mxfile(name: str, width: int, height: int, cells: list[str]) -> str:
    body = "\n".join(cells)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<mxfile host="drawio_helper.py" modified="2026-01-01T00:00:00.000Z" version="24.0.0" type="device">\n'
        f'  <diagram id="page-1" name="{_xml_attr(name)}">\n'
        f'    <mxGraphModel dx="{width}" dy="{height}" grid="1" gridSize="10" guides="1" '
        f'tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" '
        f'pageWidth="{width}" pageHeight="{height}" math="0" shadow="0" background="#ffffff">\n'
        '      <root>\n'
        '        <mxCell id="0"/>\n'
        '        <mxCell id="1" parent="0"/>\n'
        f'{body}\n'
        '      </root>\n'
        '    </mxGraphModel>\n'
        '  </diagram>\n'
        '</mxfile>\n'
    )


def _box_style(fill: str = WHITE, font_color: str = INK_BLACK, font_size: int = 12,
               stroke: str = INK_BLACK, stroke_width: float = 1.2, dashed: bool = False,
               align: str = "center", valign: str = "middle", spacing: int = 6,
               spacing_top: int = 0) -> str:
    parts = [
        "rounded=0",
        "whiteSpace=wrap",
        "html=1",
        f"fillColor={fill}",
        f"strokeColor={stroke}",
        f"strokeWidth={stroke_width:g}",
        f"fontFamily=Arial",
        f"fontSize={font_size}",
        f"fontColor={font_color}",
        "fontStyle=0",
        "shadow=0",
        f"align={align}",
        f"verticalAlign={valign}",
        f"spacing={spacing}",
    ]
    if spacing_top:
        parts.append(f"spacingTop={spacing_top}")
    if dashed:
        parts.append("dashed=1")
        parts.append("dashPattern=6 4")
    return ";".join(parts) + ";"


def _panel_style(fill: str = BG_PANEL, stroke: str = INK_BLACK, font_size: int = 13,
                 stroke_width: float = 1.0, dashed: bool = False) -> str:
    parts = [
        "rounded=0",
        "whiteSpace=wrap",
        "html=1",
        "container=1",
        "collapsible=0",
        f"fillColor={fill}",
        f"strokeColor={stroke}",
        f"strokeWidth={stroke_width:g}",
        "fontFamily=Arial",
        f"fontSize={font_size}",
        f"fontColor={INK_BLACK}",
        "fontStyle=0",
        "shadow=0",
        "align=left",
        "verticalAlign=top",
        "spacingLeft=10",
        "spacingTop=6",
    ]
    if dashed:
        parts.append("dashed=1")
        parts.append("dashPattern=6 4")
    return ";".join(parts) + ";"


def _text_style(font_size: int = 14, align: str = "left") -> str:
    return (
        f"text;html=1;strokeColor=none;fillColor=none;align={align};verticalAlign=middle;"
        f"whiteSpace=wrap;fontFamily=Arial;fontSize={font_size};fontColor={INK_BLACK};"
        f"fontStyle=0;shadow=0;"
    )


def _edge_style(dashed: bool = False, exit_port: tuple[float, float] | None = None,
                entry_port: tuple[float, float] | None = None, stroke_width: float = 1.2) -> str:
    parts = [
        "edgeStyle=orthogonalEdgeStyle",
        "rounded=0",
        "curved=0",
        "orthogonalLoop=1",
        "jettySize=auto",
        "html=1",
        f"strokeColor={INK_BLACK}",
        f"strokeWidth={stroke_width:g}",
        "endArrow=block",
        "endFill=1",
        "endSize=6",
        "fontFamily=Arial",
        "fontSize=11",
        f"fontColor={INK_BLACK}",
        "fontStyle=0",
        "shadow=0",
        "labelBackgroundColor=#ffffff",
    ]
    if dashed:
        parts.append("dashed=1")
        parts.append("dashPattern=5 4")
    if exit_port is not None:
        parts.append(f"exitX={exit_port[0]:g}")
        parts.append(f"exitY={exit_port[1]:g}")
        parts.append("exitDx=0")
        parts.append("exitDy=0")
    if entry_port is not None:
        parts.append(f"entryX={entry_port[0]:g}")
        parts.append(f"entryY={entry_port[1]:g}")
        parts.append("entryDx=0")
        parts.append("entryDy=0")
    return ";".join(parts) + ";"


def build_scaffold(archetype: str, title: str | None = None,
                   width: int | None = None, height: int | None = None) -> str:
    if archetype == "contrast":
        w = width or 760
        h = height or 294
        doc_title = title or "Prior uniform weighting vs. proposed adaptive weighting"
        cells = [
            _cell_vertex("title", doc_title, 20, 12, w - 40, 26, _text_style(14, "left")),
            # Left panel: Prior baseline
            _cell_vertex("panel_prior", "(a) Prior approach", 20, 48, 344, 226,
                         _panel_style(BG_PANEL, INK_BLACK, 13)),
            _cell_vertex("p_in", "Input matrix\n[0.4, 0.2, 0.8]", 16, 46, 118, 56,
                         _box_style(WHITE, INK_BLACK, 12), parent="panel_prior"),
            _cell_vertex("p_op", "Fixed threshold\n(drop < 0.5)", 158, 46, 168, 56,
                         _box_style(ZLAB_ORANGE, INK_BLACK, 12), parent="panel_prior"),
            _cell_vertex("p_out", "Loses salient cue\n[0.0, 0.0, 0.8]", 158, 152, 168, 54,
                         _box_style(WHITE, INK_BLACK, 12, dashed=True), parent="panel_prior"),
            _cell_edge("p_e1", "p_in", "p_op", _edge_style(exit_port=(1, 0.5), entry_port=(0, 0.5)),
                       parent="panel_prior"),
            _cell_edge("p_e2", "p_op", "p_out", _edge_style(exit_port=(0.5, 1), entry_port=(0.5, 0)),
                       value="pruned", parent="panel_prior"),
            # Right panel: Proposed approach
            _cell_vertex("panel_ours", "(b) Proposed approach", 396, 48, 344, 226,
                         _panel_style(BG_PANEL_ALT, INK_BLACK, 13)),
            _cell_vertex("o_in", "Input matrix\n[0.4, 0.2, 0.8]", 16, 46, 118, 56,
                         _box_style(WHITE, INK_BLACK, 12), parent="panel_ours"),
            _cell_vertex("o_op", "Context-scaled score\n(w * |x|)", 158, 46, 168, 56,
                         _box_style(ZLAB_BLUE, WHITE, 12), parent="panel_ours"),
            _cell_vertex("o_out", "Retains salient cue\n[0.7, 0.0, 0.8]", 158, 152, 168, 54,
                         _box_style(ZLAB_PURPLE, WHITE, 12), parent="panel_ours"),
            _cell_edge("o_e1", "o_in", "o_op", _edge_style(exit_port=(1, 0.5), entry_port=(0, 0.5)),
                       parent="panel_ours"),
            _cell_edge("o_e2", "o_op", "o_out", _edge_style(exit_port=(0.5, 1), entry_port=(0.5, 0)),
                       value="kept", parent="panel_ours"),
        ]
        return _wrap_mxfile("contrast", w, h, cells)

    if archetype == "pipeline":
        w = width or 880
        h = height or 276
        doc_title = title or "Method overview: novel alignment stage inside standard encoder"
        cells = [
            _cell_vertex("title", doc_title, 20, 12, w - 40, 26, _text_style(14, "left")),
            _cell_vertex("in_box", "Input sample\n(image + query)", 20, 96, 122, 62,
                         _box_style(WHITE, INK_BLACK, 12)),
            _cell_vertex("enc", "Frozen backbone\n(standard encoder)", 172, 96, 134, 62,
                         _box_style(BG_PANEL, INK_BLACK, 12)),
            # Highlighted novel block container
            _cell_vertex("novel_grp", "Proposed module (novel step)", 360, 50, 326, 168,
                         _panel_style(BG_PANEL_ALT, INK_BLACK, 12, dashed=True)),
            _cell_vertex("mod_a", "Cross-modal\nalignment gate", 20, 46, 128, 62,
                         _box_style(ZLAB_BLUE, WHITE, 12), parent="novel_grp"),
            _cell_vertex("mod_b", "Adaptive token\naggregation", 178, 46, 128, 62,
                         _box_style(ZLAB_PURPLE, WHITE, 12), parent="novel_grp"),
            _cell_vertex("loss", "Contrastive objective", 178, 126, 128, 30,
                         _box_style(ZLAB_ORANGE, INK_BLACK, 11), parent="novel_grp"),
            _cell_edge("ne1", "mod_a", "mod_b",
                       _edge_style(exit_port=(1, 0.5), entry_port=(0, 0.5)), parent="novel_grp"),
            _cell_edge("ne2", "mod_b", "loss",
                       _edge_style(dashed=True, exit_port=(0.5, 1), entry_port=(0.5, 0)), parent="novel_grp"),
            _cell_vertex("out_box", "Prediction head\n(output logits)", 736, 96, 124, 62,
                         _box_style(WHITE, INK_BLACK, 12)),
            _cell_edge("e1", "in_box", "enc", _edge_style(exit_port=(1, 0.5), entry_port=(0, 0.5))),
            _cell_edge("e2", "enc", "mod_a", _edge_style(exit_port=(1, 0.5), entry_port=(0, 0.5)),
                       value="h_0"),
            _cell_edge("e3", "mod_b", "out_box", _edge_style(exit_port=(1, 0.5), entry_port=(0, 0.5)),
                       value="z"),
            _cell_vertex("note", "Dashed border marks the proposed contribution; routine layers stay compact.",
                         20, 236, w - 40, 24, _text_style(11, "left")),
        ]
        return _wrap_mxfile("pipeline", w, h, cells)

    if archetype == "grid":
        w = width or 760
        h = height or 334
        doc_title = title or "Categorized concrete examples (flat background blocks, white gaps)"
        cells = [
            _cell_vertex("title", doc_title, 20, 12, w - 40, 26, _text_style(14, "left")),
            # Top-left
            _cell_vertex("g1", "1. Factual lookup", 20, 50, 228, 124,
                         _panel_style(BG_PANEL, WHITE, 12, stroke_width=0)),
            _cell_vertex("g1_in", "Query: release year?", 14, 34, 200, 30,
                         _box_style(WHITE, INK_BLACK, 11), parent="g1"),
            _cell_vertex("g1_out", "Check: exact match = 1.0", 14, 80, 200, 30,
                         _box_style(ZLAB_BLUE, WHITE, 11), parent="g1"),
            # Top-middle
            _cell_vertex("g2", "2. Structural constraint", 266, 50, 228, 124,
                         _panel_style(BG_PANEL_ALT, WHITE, 12, stroke_width=0)),
            _cell_vertex("g2_in", "Query: valid JSON schema?", 14, 34, 200, 30,
                         _box_style(WHITE, INK_BLACK, 11), parent="g2"),
            _cell_vertex("g2_out", "Check: parser pass = 1.0", 14, 80, 200, 30,
                         _box_style(ZLAB_PURPLE, WHITE, 11), parent="g2"),
            # Top-right
            _cell_vertex("g3", "3. Code execution", 512, 50, 228, 124,
                         _panel_style(BG_PANEL_WARM, WHITE, 12, stroke_width=0)),
            _cell_vertex("g3_in", "Query: unit test suite?", 14, 34, 200, 30,
                         _box_style(WHITE, INK_BLACK, 11), parent="g3"),
            _cell_vertex("g3_out", "Check: all tests green", 14, 80, 200, 30,
                         _box_style(ZLAB_ORANGE, INK_BLACK, 11), parent="g3"),
            # Bottom-left
            _cell_vertex("g4", "4. Format hygiene", 20, 192, 228, 124,
                         _panel_style(BG_PANEL_ALT, WHITE, 12, stroke_width=0)),
            _cell_vertex("g4_in", "Query: length <= 120 words?", 14, 34, 200, 30,
                         _box_style(WHITE, INK_BLACK, 11), parent="g4"),
            _cell_vertex("g4_out", "Check: word count ok", 14, 80, 200, 30,
                         _box_style(ZLAB_BLUE, WHITE, 11), parent="g4"),
            # Bottom-middle
            _cell_vertex("g5", "5. Reasoning trace", 266, 192, 228, 124,
                         _panel_style(BG_PANEL_WARM, WHITE, 12, stroke_width=0)),
            _cell_vertex("g5_in", "Query: intermediate step?", 14, 34, 200, 30,
                         _box_style(WHITE, INK_BLACK, 11), parent="g5"),
            _cell_vertex("g5_out", "Check: rubric score 0.8", 14, 80, 200, 30,
                         _box_style(ZLAB_ORANGE, INK_BLACK, 11), parent="g5"),
            # Bottom-right
            _cell_vertex("g6", "6. Pairwise preference", 512, 192, 228, 124,
                         _panel_style(BG_PANEL, WHITE, 12, stroke_width=0)),
            _cell_vertex("g6_in", "Query: draft A vs. draft B?", 14, 34, 200, 30,
                         _box_style(WHITE, INK_BLACK, 11), parent="g6"),
            _cell_vertex("g6_out", "Check: human win = A", 14, 80, 200, 30,
                         _box_style(ZLAB_PURPLE, WHITE, 11), parent="g6"),
        ]
        # Connect inside each cell cleanly so edges match example progression
        for i in range(1, 7):
            cells.append(
                _cell_edge(f"ge{i}", f"g{i}_in", f"g{i}_out",
                           _edge_style(exit_port=(0.5, 1), entry_port=(0.5, 0), stroke_width=1.0),
                           parent=f"g{i}")
            )
        return _wrap_mxfile("grid", w, h, cells)

    raise ValueError(f"Unsupported archetype: {archetype!r}")


# ---------------------------------------------------------------------------
# XML parsing & style helpers (handles plain and compressed draw.io diagrams)
# ---------------------------------------------------------------------------

def parse_style(style_str: str) -> dict[str, str]:
    out: dict[str, str] = {}
    if not style_str:
        return out
    for token in style_str.split(";"):
        token = token.strip()
        if not token:
            continue
        if "=" in token:
            k, v = token.split("=", 1)
            out[k.strip()] = v.strip()
        else:
            out[token] = "1"
    return out


def strip_html_lines(raw: str) -> list[str]:
    if not raw:
        return []
    text = html.unescape(raw)
    text = re.sub(r"(?i)<br\s*/?>", "\n", text)
    text = re.sub(r"(?i)</(div|p|li|tr)>", "\n", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in text.split("\n")]
    return [ln for ln in lines if ln]


def strip_html_text(raw: str) -> str:
    return " ".join(strip_html_lines(raw)).strip()


def parse_hex_color(val: str | None) -> tuple[int, int, int] | None:
    if not val:
        return None
    s = val.strip().lower()
    if s in ("none", "default", "transparent", "inherit", ""):
        return None
    if s == "black":
        return (0, 0, 0)
    if s == "white":
        return (255, 255, 255)
    if s == "gray" or s == "grey":
        return (128, 128, 128)
    m = re.fullmatch(r"#([0-9a-f]{3})", s)
    if m:
        h = m.group(1)
        return (int(h[0] * 2, 16), int(h[1] * 2, 16), int(h[2] * 2, 16))
    m = re.fullmatch(r"#([0-9a-f]{6})", s)
    if m:
        h = m.group(1)
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
    m = re.fullmatch(r"rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)(?:\s*,\s*[\d.]+)?\s*\)", s)
    if m:
        return (int(m.group(1)), int(m.group(2)), int(m.group(3)))
    return None


def luminance(rgb: tuple[int, int, int]) -> float:
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]


def is_gray_ink(rgb: tuple[int, int, int]) -> bool:
    sat = max(rgb) - min(rgb)
    lum = luminance(rgb)
    return sat <= 18 and 18.0 <= lum <= 210.0


def is_near_black(rgb: tuple[int, int, int]) -> bool:
    return max(rgb) <= 18


def is_near_white(rgb: tuple[int, int, int]) -> bool:
    return min(rgb) >= 240


def decode_diagram_element(diagram: ET.Element) -> ET.Element:
    model = diagram.find("mxGraphModel")
    if model is not None:
        return model
    encoded = (diagram.text or "").strip()
    if not encoded:
        raise ValueError(f"Empty <diagram> element: {diagram.attrib.get('name', '?')}")
    raw = base64.b64decode(encoded)
    xml_bytes = zlib.decompress(raw, -15)
    xml_text = urllib.parse.unquote(xml_bytes.decode("utf-8"))
    return ET.fromstring(xml_text)


@dataclass
class ParsedPage:
    index: int
    name: str
    model: ET.Element
    cells: dict[str, ET.Element]
    parent_map: dict[str, str]
    children_map: dict[str, list[str]]
    width: float
    height: float
    background: str
    model_shadow: bool


def load_drawio_pages(path: pathlib.Path) -> list[ParsedPage]:
    raw_text = path.read_text(encoding="utf-8")
    root = ET.fromstring(raw_text)
    if root.tag == "mxGraphModel":
        diagrams = [("page-1", root)]
    elif root.tag == "mxfile":
        diagrams = []
        for idx, diag in enumerate(root.findall("diagram")):
            name = diag.attrib.get("name") or f"page-{idx + 1}"
            diagrams.append((name, decode_diagram_element(diag)))
    else:
        raise ValueError(f"Unexpected root XML tag: <{root.tag}> (expected <mxfile> or <mxGraphModel>)")

    pages: list[ParsedPage] = []
    for idx, (name, model) in enumerate(diagrams):
        root_node = model.find("root")
        if root_node is None:
            raise ValueError(f"Page {name!r} missing <root> inside <mxGraphModel>")
        cells: dict[str, ET.Element] = {}
        parent_map: dict[str, str] = {}
        children_map: dict[str, list[str]] = {}
        for elem in root_node:
            # Handle <object id="..." label="..."> wrapping <mxCell .../>
            if elem.tag in ("object", "UserObject"):
                inner = elem.find("mxCell")
                if inner is None:
                    continue
                cid = elem.attrib.get("id", "")
                if cid:
                    inner.attrib["id"] = cid
                if "label" in elem.attrib and "value" not in inner.attrib:
                    inner.attrib["value"] = elem.attrib["label"]
                cell = inner
            elif elem.tag == "mxCell":
                cell = elem
            else:
                continue
            cid = cell.attrib.get("id", "")
            if not cid:
                continue
            cells[cid] = cell
            par = cell.attrib.get("parent", "")
            parent_map[cid] = par
            children_map.setdefault(par, []).append(cid)

        pw = _parse_float(model.attrib.get("pageWidth"), 800.0)
        ph = _parse_float(model.attrib.get("pageHeight"), 400.0)
        bg = model.attrib.get("background") or WHITE
        m_shadow = model.attrib.get("shadow", "0") == "1"
        pages.append(ParsedPage(
            index=idx,
            name=name,
            model=model,
            cells=cells,
            parent_map=parent_map,
            children_map=children_map,
            width=pw,
            height=ph,
            background=bg,
            model_shadow=m_shadow,
        ))
    return pages


def _parse_float(val: str | None, default: float = 0.0) -> float:
    if val is None or val == "":
        return default
    try:
        return float(val)
    except ValueError:
        return default


def _cell_geom(cell: ET.Element) -> tuple[float, float, float, float, bool]:
    """Return (x, y, w, h, is_relative)."""
    g = cell.find("mxGeometry")
    if g is None:
        return (0.0, 0.0, 0.0, 0.0, False)
    rel = g.attrib.get("relative") == "1"
    return (
        _parse_float(g.attrib.get("x"), 0.0),
        _parse_float(g.attrib.get("y"), 0.0),
        _parse_float(g.attrib.get("width"), 0.0),
        _parse_float(g.attrib.get("height"), 0.0),
        rel,
    )


def _abs_bbox(cid: str, page: ParsedPage) -> tuple[float, float, float, float]:
    cell = page.cells[cid]
    x, y, w, h, _ = _cell_geom(cell)
    cur = page.parent_map.get(cid, "")
    seen = {cid}
    while cur and cur in page.cells and cur not in seen:
        seen.add(cur)
        pc = page.cells[cur]
        if pc.attrib.get("vertex") == "1":
            px, py, _, _, _ = _cell_geom(pc)
            x += px
            y += py
        cur = page.parent_map.get(cur, "")
    return (x, y, w, h)


def _is_serif_font(font_str: str) -> bool:
    for part in font_str.lower().split(","):
        p = part.strip().strip("'\"")
        if not p:
            continue
        if p == "sans-serif":
            return False
        if p == "serif":
            return True
        if any(pat in p for pat in SERIF_PATTERNS):
            return True
    return False


def _is_all_caps_slop(text: str) -> str | None:
    """Return offending snippet if label shouts in ALL-CAPS AI-slop style."""
    for raw_line in strip_html_lines(text):
        tokens = re.findall(r"[A-Za-z]{2,}", raw_line)
        if not tokens:
            continue
        caps_tokens = [t for t in tokens if t.isupper()]
        if not caps_tokens:
            continue
        non_acronym_caps = [t for t in caps_tokens if t not in ALLOWED_ACRONYMS]
        if len(non_acronym_caps) >= 2:
            return raw_line
        for t in non_acronym_caps:
            if t in KNOWN_SLOP_SINGLE_CAPS:
                return raw_line
            if len(t) >= 6 and len(tokens) == 1:
                return raw_line
    return None


def _is_invisible_group(style: dict[str, str], cell: ET.Element) -> bool:
    fill = style.get("fillColor", "").lower()
    stroke = style.get("strokeColor", "").lower()
    if style.get("group") == "1" and fill in ("none", "") and stroke in ("none", ""):
        return True
    if fill == "none" and stroke == "none" and not strip_html_text(cell.attrib.get("value", "")):
        return True
    return False


def _is_edge_label_vertex(cid: str, page: ParsedPage, style: dict[str, str]) -> bool:
    par = page.parent_map.get(cid, "")
    if par in page.cells and page.cells[par].attrib.get("edge") == "1":
        return True
    if style.get("edgeLabel") == "1":
        return True
    return False


# ---------------------------------------------------------------------------
# Subcommand 2: audit (DRAW.1 - DRAW.4)
# ---------------------------------------------------------------------------

def audit_drawio(path: pathlib.Path) -> dict[str, Any]:
    pages = load_drawio_pages(path)
    findings: list[dict[str, Any]] = []

    def add(rule: str, page: ParsedPage, cell_id: str, severity: str, message: str) -> None:
        findings.append({
            "rule": rule,
            "page": page.name,
            "cell_id": cell_id,
            "severity": severity,
            "message": message,
        })

    for page in pages:
        if page.model_shadow:
            add("DRAW.2", page, "mxGraphModel", "MAJOR",
                "Global shadow=1 enabled on mxGraphModel (use shadow=0 for flat academic diagrams).")

        bold_vertices: list[tuple[str, str]] = []
        font_colors: list[tuple[str, tuple[int, int, int], str]] = []
        stroke_colors: list[tuple[str, tuple[int, int, int], str]] = []
        sibling_boxes: dict[str, list[tuple[str, float, float, float, float]]] = {}

        for cid, cell in page.cells.items():
            if cid in ("0", "1"):
                continue
            is_vertex = cell.attrib.get("vertex") == "1"
            is_edge = cell.attrib.get("edge") == "1"
            if not is_vertex and not is_edge:
                continue

            style = parse_style(cell.attrib.get("style", ""))
            raw_val = cell.attrib.get("value", "")
            unescaped_val = html.unescape(raw_val)
            plain_val = strip_html_text(raw_val)

            # ---- DRAW.1: Serif or tiny font (< 11pt) ----
            ff = style.get("fontFamily", "")
            if ff and _is_serif_font(ff):
                add("DRAW.1", page, cid, "MAJOR",
                    f"Serif/non-sans fontFamily={ff!r}; use Arial or Helvetica (FG.2).")
            for m_ff in re.finditer(r"font-family\s*:\s*([^;\"'>]+)", unescaped_val, re.I):
                if _is_serif_font(m_ff.group(1)):
                    add("DRAW.1", page, cid, "MAJOR",
                        f"Inline HTML serif font-family={m_ff.group(1).strip()!r}; use Arial/Helvetica (FG.2).")
            for m_face in re.finditer(r"<font[^>]*\bface\s*=\s*['\"]?([^'\">]+)", unescaped_val, re.I):
                if _is_serif_font(m_face.group(1)):
                    add("DRAW.1", page, cid, "MAJOR",
                        f"Inline <font face={m_face.group(1).strip()!r}> serif font; use Arial/Helvetica (FG.2).")

            fs_str = style.get("fontSize")
            if fs_str is not None and fs_str != "":
                fs = _parse_float(fs_str, 12.0)
                if fs < 11.0:
                    add("DRAW.1", page, cid, "MAJOR",
                        f"Tiny fontSize={fs:g}pt (< 11pt floor); raise to caption-legible size (FG.2).")
            for m_fs in re.finditer(r"font-size\s*:\s*(\d+(?:\.\d+)?)\s*(pt|px)", unescaped_val, re.I):
                sz = float(m_fs.group(1))
                unit = m_fs.group(2).lower()
                # Convert px to approximate pt (0.75 * px) only if px is specified
                pt_equiv = sz if unit == "pt" else sz * 0.75
                if pt_equiv < 11.0:
                    add("DRAW.1", page, cid, "MAJOR",
                        f"Inline HTML font-size:{sz:g}{unit} (~{pt_equiv:.1f}pt < 11pt floor).")

            # ---- DRAW.2: Drop shadows, bold abuse, gray-as-darkest ink ----
            if style.get("shadow") == "1":
                add("DRAW.2", page, cid, "MAJOR",
                    "Drop shadow (shadow=1) creates AI/web-card styling; set shadow=0 (FG.4, FG.10).")

            if is_vertex and plain_val:
                fstyle_val = style.get("fontStyle", "0")
                try:
                    fstyle_int = int(fstyle_val)
                except ValueError:
                    fstyle_int = 0
                has_html_bold = bool(re.search(
                    r"(?i)<(?:b|strong)\b|font-weight\s*:\s*(?:bold|[6-9]00)", unescaped_val
                ))
                if (fstyle_int & 1) or has_html_bold:
                    bold_vertices.append((cid, plain_val))
                    words = plain_val.split()
                    if len(words) >= 3:
                        add("DRAW.2", page, cid, "MINOR",
                            f"Bold abuse on multi-word label ({plain_val!r}); reserve bold for 1-2 emphasis words max (FG.4).")

            fill_rgb = parse_hex_color(style.get("fillColor"))
            dark_fill = fill_rgb is not None and luminance(fill_rgb) < 150.0
            fc_str = style.get("fontColor")
            fc_rgb = parse_hex_color(fc_str) if fc_str else ((0, 0, 0) if (plain_val and not dark_fill) else None)
            if fc_rgb is not None and not (dark_fill and is_near_white(fc_rgb)) and not is_near_white(fc_rgb):
                font_colors.append((cid, fc_rgb, fc_str or "#000000"))
                if is_gray_ink(fc_rgb) and 25.0 <= luminance(fc_rgb) <= 170.0:
                    add("DRAW.2", page, cid, "MINOR",
                        f"Gray fontColor={fc_str} used for label {plain_val!r}; prefer pure #000000 ink (FG.4).")

            sc_str = style.get("strokeColor")
            if sc_str and sc_str.lower() not in ("none", "transparent"):
                sc_rgb = parse_hex_color(sc_str)
                if sc_rgb is not None and not is_near_white(sc_rgb):
                    stroke_colors.append((cid, sc_rgb, sc_str))
                    if is_gray_ink(sc_rgb) and 25.0 <= luminance(sc_rgb) <= 170.0 and style.get("dashed") != "1":
                        add("DRAW.2", page, cid, "MINOR",
                            f"Gray strokeColor={sc_str}; prefer pure #000000 borders/arrows (FG.4).")

            # ---- DRAW.3: ALL-CAPS AI-slop, sloppy curved edges, rounded bar abuse ----
            if plain_val:
                slop = _is_all_caps_slop(raw_val)
                if slop is not None:
                    add("DRAW.3", page, cid, "MAJOR",
                        f"ALL-CAPS label {slop!r} triggers AI-HTML slop; use sentence case (F.4, FG.10).")

            if is_edge:
                edge_style_name = style.get("edgeStyle", "").lower()
                if style.get("curved") == "1" or edge_style_name in (
                    "entityrelationedgestyle", "isometricedgestyle"
                ):
                    add("DRAW.3", page, cid, "MAJOR",
                        "Curved edge style detected; use crisp straight or orthogonal arrows (curved=0, rounded=0) (FG.4, FG.10).")
            elif is_vertex and not _is_edge_label_vertex(cid, page, style):
                _, _, w, h, rel = _cell_geom(cell)
                if style.get("rounded") == "1":
                    arc = _parse_float(style.get("arcSize"), 12.0)
                    aspect = max(w / h, h / w) if w > 0 and h > 0 else 1.0
                    looks_bar = (
                        (aspect >= 2.2 and min(w, h) <= 60.0 and min(w, h) > 0)
                        or ("bar" in cid.lower())
                        or (style.get("shape", "").lower().endswith("bar"))
                    )
                    if arc >= 20.0 or looks_bar:
                        add("DRAW.3", page, cid, "MAJOR",
                            f"Rounded bar/pill abuse (rounded=1, arcSize={arc:g}, {w:g}x{h:g}); use sharp corners rounded=0 (FG.5, FG.10).")

            # ---- DRAW.4: Dangling arrows, overlapping sibling boxes, empty unlabeled boxes ----
            if is_edge:
                src = cell.attrib.get("source", "").strip()
                tgt = cell.attrib.get("target", "").strip()
                if not src or src not in page.cells or page.cells[src].attrib.get("vertex") != "1":
                    add("DRAW.4", page, cid, "BLOCKER",
                        f"Dangling arrow: missing or invalid source={src!r}.")
                if not tgt or tgt not in page.cells or page.cells[tgt].attrib.get("vertex") != "1":
                    add("DRAW.4", page, cid, "BLOCKER",
                        f"Dangling arrow: missing or invalid target={tgt!r}.")

            if is_vertex and not _is_edge_label_vertex(cid, page, style) and not _is_invisible_group(style, cell):
                x, y, w, h, rel = _cell_geom(cell)
                is_image = style.get("shape") == "image" or "image=" in style
                is_line = style.get("shape") == "line" or style.get("line") == "1"
                has_children = any(
                    page.cells[ch].attrib.get("vertex") == "1" or page.cells[ch].attrib.get("edge") == "1"
                    for ch in page.children_map.get(cid, [])
                    if ch in page.cells
                )
                if not plain_val and not is_image and not is_line and not has_children and (w > 18 or h > 18):
                    add("DRAW.4", page, cid, "MAJOR",
                        f"Empty unlabeled box ({w:g}x{h:g}); add concise label or remove decorative box.")

                if not rel and w > 0 and h > 0 and not is_line:
                    par = page.parent_map.get(cid, "1")
                    sibling_boxes.setdefault(par, []).append((cid, x, y, w, h))

        # Page-level DRAW.2 check: bold abuse (>= 2 bolded vertices)
        if len(bold_vertices) >= 2:
            ids = ", ".join(c for c, _ in bold_vertices[:5])
            add("DRAW.2", page, f"page:{page.name}", "MAJOR",
                f"Bold used on {len(bold_vertices)} vertices ({ids}); diagrams should avoid bolding whole labels (FG.4).")

        # Page-level DRAW.2 check: gray as darkest ink
        if font_colors:
            darkest_fc = min(font_colors, key=lambda t: luminance(t[1]))
            if is_gray_ink(darkest_fc[1]) and not any(is_near_black(t[1]) for t in font_colors):
                add("DRAW.2", page, darkest_fc[0], "MAJOR",
                    f"Darkest fontColor on page is gray ({darkest_fc[2]}); use pure #000000 so it does not look like a webpage (FG.4).")
        if stroke_colors:
            darkest_sc = min(stroke_colors, key=lambda t: luminance(t[1]))
            if is_gray_ink(darkest_sc[1]) and not any(is_near_black(t[1]) for t in stroke_colors):
                add("DRAW.2", page, darkest_sc[0], "MAJOR",
                    f"Darkest strokeColor on page is gray ({darkest_sc[2]}); use pure #000000 borders/arrows (FG.4).")

        # Page-level DRAW.4 check: overlapping sibling boxes
        for par, boxes in sibling_boxes.items():
            for i in range(len(boxes)):
                id_a, ax, ay, aw, ah = boxes[i]
                for j in range(i + 1, len(boxes)):
                    id_b, bx, by, bw, bh = boxes[j]
                    ox = min(ax + aw, bx + bw) - max(ax, bx)
                    oy = min(ay + ah, by + bh) - max(ay, by)
                    if ox > 2.0 and oy > 2.0:
                        add("DRAW.4", page, f"{id_a}+{id_b}", "MAJOR",
                            f"Overlapping sibling boxes {id_a!r} and {id_b!r} (parent={par!r}, overlap={ox:.1f}x{oy:.1f}px).")

    counts: dict[str, int] = {"DRAW.1": 0, "DRAW.2": 0, "DRAW.3": 0, "DRAW.4": 0}
    for f in findings:
        counts[f["rule"]] = counts.get(f["rule"], 0) + 1

    return {
        "file": str(path),
        "pages": len(pages),
        "total_findings": len(findings),
        "counts": counts,
        "findings": findings,
    }


# ---------------------------------------------------------------------------
# Subcommand 3: preview-html (self-contained offline SVG projection)
# ---------------------------------------------------------------------------

def _anchor_point(bbox: tuple[float, float, float, float], port: tuple[float, float] | None,
                  toward: tuple[float, float]) -> tuple[float, float]:
    x, y, w, h = bbox
    if port is not None:
        return (x + port[0] * w, y + port[1] * h)
    cx, cy = x + w / 2.0, y + h / 2.0
    dx, dy = toward[0] - cx, toward[1] - cy
    if abs(dx) < 1e-6 and abs(dy) < 1e-6:
        return (cx, cy)
    if abs(dx) * h >= abs(dy) * w:
        return (x + w, cy) if dx > 0 else (x, cy)
    return (cx, y + h) if dy > 0 else (cx, y)


def _ortho_points(p1: tuple[float, float], p2: tuple[float, float],
                  exit_port: tuple[float, float] | None,
                  entry_port: tuple[float, float] | None,
                  waypoints: list[tuple[float, float]]) -> list[tuple[float, float]]:
    if waypoints:
        return [p1] + waypoints + [p2]
    x1, y1 = p1
    x2, y2 = p2
    if abs(x1 - x2) < 1.0 or abs(y1 - y2) < 1.0:
        return [p1, p2]
    ex_horiz = exit_port is not None and exit_port[0] in (0.0, 1.0) and exit_port[1] not in (0.0, 1.0)
    en_horiz = entry_port is not None and entry_port[0] in (0.0, 1.0) and entry_port[1] not in (0.0, 1.0)
    if ex_horiz and not en_horiz:
        return [p1, (x2, y1), p2]
    if not ex_horiz and en_horiz:
        return [p1, (x1, y2), p2]
    if ex_horiz and en_horiz:
        mx = (x1 + x2) / 2.0
        return [p1, (mx, y1), (mx, y2), p2]
    my = (y1 + y2) / 2.0
    return [p1, (x1, my), (x2, my), p2]


def _depth(cid: str, page: ParsedPage) -> int:
    d = 0
    cur = page.parent_map.get(cid, "")
    seen = {cid}
    while cur and cur in page.cells and cur not in seen:
        seen.add(cur)
        d += 1
        cur = page.parent_map.get(cur, "")
    return d


def render_preview_html(path: pathlib.Path, page_index: int = 0) -> tuple[str, int, int]:
    pages = load_drawio_pages(path)
    if page_index < 0 or page_index >= len(pages):
        raise IndexError(f"Page index {page_index} out of range (0..{len(pages) - 1})")
    page = pages[page_index]

    vertices = [
        cid for cid, c in page.cells.items()
        if cid not in ("0", "1") and c.attrib.get("vertex") == "1"
    ]
    edges = [
        cid for cid, c in page.cells.items()
        if cid not in ("0", "1") and c.attrib.get("edge") == "1"
    ]

    # Compute canvas bounds cleanly
    max_x, max_y = page.width, page.height
    for cid in vertices:
        c = page.cells[cid]
        st = parse_style(c.attrib.get("style", ""))
        if _is_edge_label_vertex(cid, page, st):
            continue
        x, y, w, h = _abs_bbox(cid, page)
        max_x = max(max_x, x + w + 16)
        max_y = max(max_y, y + h + 16)
    cw = int(math.ceil(max_x))
    ch = int(math.ceil(max_y))

    svg_parts: list[str] = [
        '<defs>',
        '  <marker id="arrow-block" viewBox="0 0 10 8" refX="9" refY="4" markerWidth="8" markerHeight="6" '
        'markerUnits="userSpaceOnUse" orient="auto">'
        '<path d="M0,0 L10,4 L0,8 z" fill="#000000"/></marker>',
        '  <marker id="arrow-open" viewBox="0 0 10 8" refX="9" refY="4" markerWidth="8" markerHeight="6" '
        'markerUnits="userSpaceOnUse" orient="auto">'
        '<path d="M1,1 L9,4 L1,7" fill="none" stroke="#000000" stroke-width="1.3"/></marker>',
        '  <filter id="drop-shadow" x="-15%" y="-15%" width="140%" height="140%">'
        '<feDropShadow dx="2" dy="3" stdDeviation="3" flood-opacity="0.28"/></filter>',
        '</defs>',
        f'<rect x="0" y="0" width="{cw}" height="{ch}" fill="{html.escape(page.background)}"/>',
    ]

    # Dynamic colored markers cache for non-black strokes
    marker_ids: dict[str, str] = {"#000000": "arrow-block"}

    def ensure_marker(color: str, open_head: bool = False) -> str:
        norm = color.lower()
        key = f"{norm}:{'open' if open_head else 'block'}"
        if norm == "#000000" and not open_head:
            return "arrow-block"
        if norm == "#000000" and open_head:
            return "arrow-open"
        if key not in marker_ids:
            mid = f"arrow-{len(marker_ids)}"
            marker_ids[key] = mid
            if open_head:
                svg_parts.insert(
                    1,
                    f'  <marker id="{mid}" viewBox="0 0 10 8" refX="9" refY="4" markerWidth="8" markerHeight="6" '
                    f'markerUnits="userSpaceOnUse" orient="auto">'
                    f'<path d="M1,1 L9,4 L1,7" fill="none" stroke="{html.escape(norm)}" stroke-width="1.3"/></marker>',
                )
            else:
                svg_parts.insert(
                    1,
                    f'  <marker id="{mid}" viewBox="0 0 10 8" refX="9" refY="4" markerWidth="8" markerHeight="6" '
                    f'markerUnits="userSpaceOnUse" orient="auto">'
                    f'<path d="M0,0 L10,4 L0,8 z" fill="{html.escape(norm)}"/></marker>',
                )
        return marker_ids[key]

    # Render vertices sorted by nesting depth (containers first)
    vertices_sorted = sorted(vertices, key=lambda c: _depth(c, page))
    for cid in vertices_sorted:
        cell = page.cells[cid]
        style = parse_style(cell.attrib.get("style", ""))
        if _is_edge_label_vertex(cid, page, style):
            continue
        x, y, w, h = _abs_bbox(cid, page)
        if w <= 0 or h <= 0:
            continue
        fill = style.get("fillColor", WHITE)
        if fill.lower() == "default":
            fill = WHITE
        stroke = style.get("strokeColor", INK_BLACK)
        if stroke.lower() == "default":
            stroke = INK_BLACK
        sw = _parse_float(style.get("strokeWidth"), 1.0)
        dashed = style.get("dashed") == "1"
        dash_attr = ' stroke-dasharray="6,4"' if dashed else ""
        if "dashPattern" in style and dashed:
            dp = style["dashPattern"].replace(" ", ",")
            dash_attr = f' stroke-dasharray="{html.escape(dp)}"'
        has_shadow = page.model_shadow or style.get("shadow") == "1"
        filter_attr = ' filter="url(#drop-shadow)"' if has_shadow else ""

        is_text_only = style.get("text") == "1"
        shape = style.get("shape", "").lower()
        stroke_attr = f'stroke="{html.escape(stroke)}" stroke-width="{sw:g}"' if stroke.lower() != "none" and sw > 0 else 'stroke="none"'
        fill_attr = f'fill="{html.escape(fill)}"' if fill.lower() != "none" else 'fill="none"'

        if not is_text_only:
            if style.get("ellipse") == "1" or shape == "ellipse":
                svg_parts.append(
                    f'<ellipse cx="{x + w / 2:g}" cy="{y + h / 2:g}" rx="{w / 2:g}" ry="{h / 2:g}" '
                    f'{fill_attr} {stroke_attr}{dash_attr}{filter_attr}/>'
                )
            elif style.get("rhombus") == "1" or shape == "rhombus":
                pts = f"{x + w / 2:g},{y:g} {x + w:g},{y + h / 2:g} {x + w / 2:g},{y + h:g} {x:g},{y + h / 2:g}"
                svg_parts.append(f'<polygon points="{pts}" {fill_attr} {stroke_attr}{dash_attr}{filter_attr}/>')
            elif shape == "cylinder" or shape == "cylinder3":
                ry = min(10.0, h * 0.16)
                d = (
                    f"M{x:g},{y + ry:g} A{w / 2:g},{ry:g} 0 0,1 {x + w:g},{y + ry:g} "
                    f"L{x + w:g},{y + h - ry:g} A{w / 2:g},{ry:g} 0 0,1 {x:g},{y + h - ry:g} Z"
                )
                svg_parts.append(f'<path d="{d}" {fill_attr} {stroke_attr}{dash_attr}{filter_attr}/>')
                svg_parts.append(
                    f'<ellipse cx="{x + w / 2:g}" cy="{y + ry:g}" rx="{w / 2:g}" ry="{ry:g}" '
                    f'{fill_attr} {stroke_attr}/>'
                )
            else:
                rx = 0.0
                if style.get("rounded") == "1":
                    arc = _parse_float(style.get("arcSize"), 12.0)
                    rx = min(w, h) * (arc / 100.0)
                svg_parts.append(
                    f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx:g}" ry="{rx:g}" '
                    f'{fill_attr} {stroke_attr}{dash_attr}{filter_attr}/>'
                )

        lines = strip_html_lines(cell.attrib.get("value", ""))
        if lines:
            ff = style.get("fontFamily", "Arial, Helvetica, sans-serif")
            if ff.lower() in ("arial", "helvetica"):
                ff = "Arial, Helvetica, sans-serif"
            fs = _parse_float(style.get("fontSize"), 12.0)
            fc = style.get("fontColor", INK_BLACK)
            if fc.lower() == "default":
                fc = INK_BLACK
            try:
                fstyle_int = int(style.get("fontStyle", "0"))
            except ValueError:
                fstyle_int = 0
            fw = "700" if (fstyle_int & 1) else "400"
            fi = "italic" if (fstyle_int & 2) else "normal"
            align = style.get("align", "center")
            valign = style.get("verticalAlign", "middle")
            sp_left = _parse_float(style.get("spacingLeft"), _parse_float(style.get("spacing"), 4.0))
            sp_top = _parse_float(style.get("spacingTop"), _parse_float(style.get("spacing"), 4.0))

            if align == "left":
                tx = x + max(4.0, sp_left)
                anchor = "start"
            elif align == "right":
                tx = x + w - max(4.0, sp_left)
                anchor = "end"
            else:
                tx = x + w / 2.0
                anchor = "middle"

            line_h = fs * 1.28
            total_h = len(lines) * line_h
            if valign == "top":
                ty = y + sp_top + fs * 0.92
            elif valign == "bottom":
                ty = y + h - total_h + fs * 0.85 - 4.0
            else:
                ty = y + (h - total_h) / 2.0 + fs * 0.88

            tspans = "".join(
                f'<tspan x="{tx:g}" dy="{0 if idx == 0 else line_h:g}">{html.escape(ln)}</tspan>'
                for idx, ln in enumerate(lines)
            )
            svg_parts.append(
                f'<text x="{tx:g}" y="{ty:g}" text-anchor="{anchor}" '
                f'font-family="{html.escape(ff)}" font-size="{fs:g}px" '
                f'font-weight="{fw}" font-style="{fi}" fill="{html.escape(fc)}">'
                f'{tspans}</text>'
            )

    # Render edges on top of boxes
    for cid in edges:
        cell = page.cells[cid]
        style = parse_style(cell.attrib.get("style", ""))
        src = cell.attrib.get("source", "")
        tgt = cell.attrib.get("target", "")
        if src not in page.cells or tgt not in page.cells:
            continue
        sb = _abs_bbox(src, page)
        tb = _abs_bbox(tgt, page)
        sc = (sb[0] + sb[2] / 2.0, sb[1] + sb[3] / 2.0)
        tc = (tb[0] + tb[2] / 2.0, tb[1] + tb[3] / 2.0)

        ex_port = None
        if "exitX" in style and "exitY" in style:
            ex_port = (_parse_float(style["exitX"]), _parse_float(style["exitY"]))
        en_port = None
        if "entryX" in style and "entryY" in style:
            en_port = (_parse_float(style["entryX"]), _parse_float(style["entryY"]))

        g = cell.find("mxGeometry")
        waypoints: list[tuple[float, float]] = []
        if g is not None:
            arr = g.find("Array[@as='points']")
            if arr is not None:
                par = page.parent_map.get(cid, "")
                ox, oy = (0.0, 0.0)
                if par in page.cells and page.cells[par].attrib.get("vertex") == "1":
                    pb = _abs_bbox(par, page)
                    ox, oy = pb[0], pb[1]
                for pt in arr.findall("mxPoint"):
                    waypoints.append((ox + _parse_float(pt.attrib.get("x")), oy + _parse_float(pt.attrib.get("y"))))

        p1 = _anchor_point(sb, ex_port, tc)
        p2 = _anchor_point(tb, en_port, sc)
        stroke = style.get("strokeColor", INK_BLACK)
        if stroke.lower() == "default":
            stroke = INK_BLACK
        sw = _parse_float(style.get("strokeWidth"), 1.2)
        dashed = style.get("dashed") == "1"
        dash_attr = ' stroke-dasharray="5,4"' if dashed else ""
        if "dashPattern" in style and dashed:
            dash_attr = f' stroke-dasharray="{html.escape(style["dashPattern"].replace(" ", ","))}"'

        end_arrow = style.get("endArrow", "block").lower()
        marker_attr = ""
        if end_arrow != "none":
            mid = ensure_marker(stroke, open_head=(end_arrow == "open"))
            marker_attr = f' marker-end="url(#{mid})"'

        curved = style.get("curved") == "1"
        if curved:
            mx = (p1[0] + p2[0]) / 2.0
            my = (p1[1] + p2[1]) / 2.0 - 24.0
            if waypoints:
                mx, my = waypoints[0]
            d = f"M{p1[0]:g},{p1[1]:g} Q{mx:g},{my:g} {p2[0]:g},{p2[1]:g}"
            pts_for_label = [(p1[0], p1[1]), (mx, my), (p2[0], p2[1])]
        else:
            if style.get("edgeStyle", "").lower() == "orthogonaledgestyle":
                pts = _ortho_points(p1, p2, ex_port, en_port, waypoints)
            else:
                pts = [p1] + waypoints + [p2]
            d = "M" + " L".join(f"{px:g},{py:g}" for px, py in pts)
            pts_for_label = pts

        svg_parts.append(
            f'<path d="{d}" fill="none" stroke="{html.escape(stroke)}" stroke-width="{sw:g}"'
            f'{dash_attr}{marker_attr}/>'
        )

        # Edge label (either cell.value or child edgeLabel vertex)
        label_text = strip_html_text(cell.attrib.get("value", ""))
        if not label_text:
            for ch in page.children_map.get(cid, []):
                if ch in page.cells and page.cells[ch].attrib.get("vertex") == "1":
                    label_text = strip_html_text(page.cells[ch].attrib.get("value", ""))
                    if label_text:
                        break
        if label_text:
            mid_idx = len(pts_for_label) // 2
            if len(pts_for_label) == 2:
                lx = (pts_for_label[0][0] + pts_for_label[1][0]) / 2.0
                ly = (pts_for_label[0][1] + pts_for_label[1][1]) / 2.0
            else:
                pa = pts_for_label[max(0, mid_idx - 1)]
                pb = pts_for_label[min(len(pts_for_label) - 1, mid_idx)]
                lx = (pa[0] + pb[0]) / 2.0
                ly = (pa[1] + pb[1]) / 2.0
            fs = _parse_float(style.get("fontSize"), 11.0)
            fc = style.get("fontColor", INK_BLACK)
            est_w = max(20.0, len(label_text) * fs * 0.56 + 6.0)
            est_h = fs + 4.0
            svg_parts.append(
                f'<rect x="{lx - est_w / 2:g}" y="{ly - est_h / 2:g}" width="{est_w:g}" height="{est_h:g}" '
                f'fill="{WHITE}" stroke="none"/>'
            )
            svg_parts.append(
                f'<text x="{lx:g}" y="{ly + fs * 0.34:g}" text-anchor="middle" '
                f'font-family="Arial, Helvetica, sans-serif" font-size="{fs:g}px" '
                f'fill="{html.escape(fc)}">{html.escape(label_text)}</text>'
            )

    svg_body = "\n  ".join(svg_parts)
    doc = (
        '<!DOCTYPE html>\n'
        '<html lang="en">\n'
        '<head>\n'
        '<meta charset="utf-8">\n'
        f'<title>{html.escape(path.stem)} - {html.escape(page.name)}</title>\n'
        '<style>\n'
        f'  @page {{ size: {cw}px {ch}px; margin: 0; }}\n'
        '  * { box-sizing: border-box; }\n'
        f'  html, body {{ margin: 0; padding: 0; width: {cw}px; height: {ch}px; '
        f'background: {html.escape(page.background)}; overflow: hidden; }}\n'
        '  svg { display: block; }\n'
        '</style>\n'
        '</head>\n'
        '<body>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{cw}" height="{ch}" viewBox="0 0 {cw} {ch}">\n'
        f'  {svg_body}\n'
        '</svg>\n'
        '</body>\n'
        '</html>\n'
    )
    return doc, cw, ch


# ---------------------------------------------------------------------------
# Subcommand 4: export (draw.io CLI -> headless Chrome/Edge fallback)
# ---------------------------------------------------------------------------

def find_drawio_cli() -> pathlib.Path | None:
    for name in ("draw.io", "drawio"):
        hit = shutil.which(name)
        if hit:
            return pathlib.Path(hit)
    local_app = os.environ.get("LOCALAPPDATA", "")
    candidates = [
        r"C:\Program Files\draw.io\draw.io.exe",
        r"C:\Program Files (x86)\draw.io\draw.io.exe",
        os.path.join(local_app, r"Programs\draw.io\draw.io.exe") if local_app else "",
        "/Applications/draw.io.app/Contents/MacOS/draw.io",
        "/usr/bin/drawio",
        "/usr/local/bin/drawio",
        "/snap/bin/drawio",
    ]
    for cand in candidates:
        if cand and pathlib.Path(cand).exists():
            return pathlib.Path(cand)
    return None


def find_browser_cli() -> pathlib.Path | None:
    for name in ("chrome", "google-chrome", "chromium", "chromium-browser", "msedge"):
        hit = shutil.which(name)
        if hit:
            return pathlib.Path(hit)
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        "/usr/bin/google-chrome",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
    ]
    for cand in candidates:
        if pathlib.Path(cand).exists():
            return pathlib.Path(cand)
    return None


INSTALL_INSTRUCTIONS = """\
draw.io CLI not found on this machine. For native mxGraph vector export, install draw.io Desktop:
  Windows: winget install JGraph.Draw
  macOS:   brew install --cask drawio
  Linux:   https://github.com/jgraph/drawio-desktop/releases (.deb / AppImage)
Browser fallback (zero install):
  Open https://app.diagrams.net -> File -> Open from -> Device -> select your .drawio file
  Export PDF: File -> Export as -> PDF... -> enable "Crop" -> Download
  Export PNG: File -> Export as -> PNG... -> Zoom 300%, Border Width 8 -> Download"""


def _export_via_drawio(
    drawio_bin: pathlib.Path,
    src: pathlib.Path,
    pdf_out: pathlib.Path | None,
    png_out: pathlib.Path | None,
    scale: float,
    border: int,
) -> list[str]:
    outputs: list[str] = []
    if pdf_out is not None:
        cmd = [str(drawio_bin), "--export", "--format", "pdf", "--crop",
               "--output", str(pdf_out), str(src)]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0 or not pdf_out.exists() or pdf_out.stat().st_size == 0:
            raise RuntimeError(f"draw.io PDF export failed (rc={res.returncode}): {res.stderr or res.stdout}")
        outputs.append(str(pdf_out))
    if png_out is not None:
        cmd = [str(drawio_bin), "--export", "--format", "png",
               "--scale", f"{scale:g}", "--border", str(border),
               "--output", str(png_out), str(src)]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0 or not png_out.exists() or png_out.stat().st_size == 0:
            raise RuntimeError(f"draw.io PNG export failed (rc={res.returncode}): {res.stderr or res.stdout}")
        outputs.append(str(png_out))
    return outputs


def _export_via_browser(
    browser_bin: pathlib.Path,
    html_path: pathlib.Path,
    width: int,
    height: int,
    pdf_out: pathlib.Path | None,
    png_out: pathlib.Path | None,
    scale: float,
) -> list[str]:
    outputs: list[str] = []
    uri = html_path.resolve().as_uri()
    with tempfile.TemporaryDirectory(prefix="drawio-browser-") as profile_dir:
        base = [
            str(browser_bin),
            "--headless=new",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            "--disable-extensions",
            "--hide-scrollbars",
            f"--user-data-dir={profile_dir}",
        ]
        if pdf_out is not None:
            cmd = base + [
                "--no-pdf-header-footer",
                f"--print-to-pdf={pdf_out}",
                uri,
            ]
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            if res.returncode != 0 or not pdf_out.exists() or pdf_out.stat().st_size == 0:
                raise RuntimeError(f"Browser PDF export failed (rc={res.returncode}): {res.stderr or res.stdout}")
            if not pdf_out.read_bytes()[:5] == b"%PDF-":
                raise RuntimeError(f"Browser PDF output missing %PDF- header: {pdf_out}")
            outputs.append(str(pdf_out))
        if png_out is not None:
            cmd = base + [
                f"--force-device-scale-factor={scale:g}",
                f"--window-size={width},{height}",
                f"--screenshot={png_out}",
                uri,
            ]
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            if res.returncode != 0 or not png_out.exists() or png_out.stat().st_size == 0:
                raise RuntimeError(f"Browser PNG export failed (rc={res.returncode}): {res.stderr or res.stdout}")
            if png_out.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
                raise RuntimeError(f"Browser PNG output missing PNG signature: {png_out}")
            outputs.append(str(png_out))
    return outputs


# ---------------------------------------------------------------------------
# CLI entrypoint
# ---------------------------------------------------------------------------

def cmd_scaffold(args: argparse.Namespace) -> int:
    xml_text = build_scaffold(args.archetype, title=args.title, width=args.width, height=args.height)
    out = pathlib.Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(xml_text, encoding="utf-8", newline="\n")
    print(f"Scaffolded {args.archetype} diagram -> {out}")
    return 0


def cmd_audit(args: argparse.Namespace) -> int:
    src = pathlib.Path(args.file)
    if not src.exists():
        print(f"ERROR: file not found: {src}", file=sys.stderr)
        return 2
    report = audit_drawio(src)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"Audit: {report['file']} ({report['pages']} page(s), {report['total_findings']} finding(s))")
        c = report["counts"]
        print(f"  Counts: DRAW.1={c['DRAW.1']} DRAW.2={c['DRAW.2']} DRAW.3={c['DRAW.3']} DRAW.4={c['DRAW.4']}")
        for f in report["findings"]:
            print(f"  [{f['rule']}] ({f['severity']}) page={f['page']} cell={f['cell_id']}: {f['message']}")
    if args.strict and report["total_findings"] > 0:
        return 1
    return 0


def cmd_preview_html(args: argparse.Namespace) -> int:
    src = pathlib.Path(args.file)
    if not src.exists():
        print(f"ERROR: file not found: {src}", file=sys.stderr)
        return 2
    doc, cw, ch = render_preview_html(src, page_index=args.page)
    out = pathlib.Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8", newline="\n")
    print(f"Preview HTML ({cw}x{ch}px) -> {out}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    src = pathlib.Path(args.file)
    if not src.exists():
        print(f"ERROR: file not found: {src}", file=sys.stderr)
        return 2
    want_pdf = args.pdf or (not args.pdf and not args.png)
    want_png = args.png or (not args.pdf and not args.png)
    out_dir = pathlib.Path(args.out_dir) if args.out_dir else src.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = args.stem or src.stem
    pdf_out = (out_dir / f"{stem}.pdf") if want_pdf else None
    png_out = (out_dir / f"{stem}.png") if want_png else None

    drawio_bin = None if args.force_browser else find_drawio_cli()
    result: dict[str, Any] = {
        "source": str(src),
        "backend": "",
        "outputs": [],
        "notes": "",
    }

    if drawio_bin is not None:
        result["backend"] = f"draw.io-cli ({drawio_bin})"
        result["outputs"] = _export_via_drawio(drawio_bin, src, pdf_out, png_out, args.scale, args.border)
    else:
        browser_bin = find_browser_cli()
        result["notes"] = INSTALL_INSTRUCTIONS
        if browser_bin is None:
            print(INSTALL_INSTRUCTIONS, file=sys.stderr)
            print("ERROR: Neither draw.io CLI nor Chrome/Edge was found for export.", file=sys.stderr)
            return 2
        doc, cw, ch = render_preview_html(src, page_index=args.page)
        result["backend"] = f"browser-fallback ({browser_bin})"
        if args.html_out:
            html_path = pathlib.Path(args.html_out)
            html_path.parent.mkdir(parents=True, exist_ok=True)
            html_path.write_text(doc, encoding="utf-8", newline="\n")
            result["preview_html"] = str(html_path)
            result["outputs"] = _export_via_browser(browser_bin, html_path, cw, ch, pdf_out, png_out, args.scale)
        else:
            with tempfile.TemporaryDirectory(prefix="drawio-html-") as tmpd:
                html_path = pathlib.Path(tmpd) / f"{stem}.html"
                html_path.write_text(doc, encoding="utf-8", newline="\n")
                result["outputs"] = _export_via_browser(browser_bin, html_path, cw, ch, pdf_out, png_out, args.scale)
        pdfcrop_bin = shutil.which("pdfcrop")
        if pdfcrop_bin and pdf_out is not None:
            result["pdfcrop_hint"] = f"pdfcrop {pdf_out} {pdf_out}"

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Backend: {result['backend']}")
        for outp in result["outputs"]:
            print(f"Exported -> {outp}")
        if result.get("preview_html"):
            print(f"Preview HTML -> {result['preview_html']}")
        if result["notes"]:
            print("\n" + result["notes"])
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="drawio_helper.py",
        description="ZLab + Yu Jing draw.io (mxGraph XML) scaffold, audit, preview, and export helper (stdlib only).",
    )
    sub = p.add_subparsers(dest="command", required=True)

    ps = sub.add_parser("scaffold", help="Generate compliant starter .drawio XML.")
    ps.add_argument("--archetype", choices=("contrast", "pipeline", "grid"), default="pipeline",
                    help="Diagram layout archetype (default: pipeline).")
    ps.add_argument("-o", "--output", required=True, help="Output .drawio path.")
    ps.add_argument("--title", default=None, help="Optional sentence-case diagram title.")
    ps.add_argument("--width", type=int, default=None, help="Optional canvas width in px.")
    ps.add_argument("--height", type=int, default=None, help="Optional canvas height in px.")
    ps.set_defaults(func=cmd_scaffold)

    pa = sub.add_parser("audit", help="Audit .drawio XML against DRAW.1-DRAW.4.")
    pa.add_argument("file", help="Path to .drawio file.")
    pa.add_argument("--json", action="store_true", help="Emit JSON report.")
    pa.add_argument("--strict", action="store_true", help="Exit 1 if any finding is reported.")
    pa.set_defaults(func=cmd_audit)

    pp = sub.add_parser("preview-html", help="Project .drawio XML to self-contained offline SVG/HTML.")
    pp.add_argument("file", help="Path to .drawio file.")
    pp.add_argument("-o", "--output", required=True, help="Output .html path.")
    pp.add_argument("--page", type=int, default=0, help="0-based diagram page index (default: 0).")
    pp.set_defaults(func=cmd_preview_html)

    pe = sub.add_parser("export", help="Export PDF and/or PNG (draw.io CLI or headless Chrome/Edge fallback).")
    pe.add_argument("file", help="Path to .drawio file.")
    pe.add_argument("--out-dir", default=None, help="Output directory (default: input file directory).")
    pe.add_argument("--stem", default=None, help="Output filename stem (default: input stem).")
    pe.add_argument("--pdf", action="store_true", help="Export vector PDF.")
    pe.add_argument("--png", action="store_true", help="Export high-DPI PNG.")
    pe.add_argument("--scale", type=float, default=3.0, help="PNG scale factor / browser DPR (default: 3).")
    pe.add_argument("--border", type=int, default=8, help="PNG border in px for draw.io CLI (default: 8).")
    pe.add_argument("--page", type=int, default=0, help="0-based diagram page index for browser fallback.")
    pe.add_argument("--html-out", default=None, help="Keep generated preview HTML at this path.")
    pe.add_argument("--force-browser", action="store_true", help="Skip draw.io CLI and use browser fallback.")
    pe.add_argument("--json", action="store_true", help="Emit JSON result summary.")
    pe.set_defaults(func=cmd_export)

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
