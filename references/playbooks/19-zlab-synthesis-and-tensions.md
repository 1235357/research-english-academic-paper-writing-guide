# ZLab Synthesis, Rule Mapping, and Conflict Resolutions

> **Attribution & License:** Integrates Zhuang Liu Lab @ Princeton University's open guides by [Zhuang Liu](https://liuzhuang13.github.io/) — [`writing-guide`](https://github.com/zlab-princeton-internal/writing-guide) (79 rules, `G.1`–`D.6`) and [`figure-guide`](https://github.com/zlab-princeton-internal/figure-guide) (10 sections, `FG.1`–`FG.10`), both licensed under **CC-BY-4.0** and bundled locally in [`../zlab-guides/`](../zlab-guides/writing-guide-cn.md) ([EN writing](../zlab-guides/writing-guide-en.md), [CN figure](../zlab-guides/figure-guide-cn.md), [EN figure](../zlab-guides/figure-guide-en.md)). ZLab itself acknowledges upstream inspiration from Simon Peyton Jones, Bill Freeman, Jitendra Malik, Jia-Bin Huang, and Andrej Karpathy.

This playbook sits at the center of **v7.0.0**: it reconciles Yu Jing's 14-module academic writing course (`L00`–`L12`, `L11-pre`) and Extensions `13`–`23` with Zhuang Liu's empirical computer-vision/ML craft rules (`G.1`–`D.6`, `FG.1`–`FG.10`). Where the two traditions emphasize different defaults, Section 3 states **one decisive default and one bounded exception** so authors never face contradictory rules.

---

## 1. Canonical `FG.1`–`FG.10` Reference Keys

The upstream ZLab `figure-guide` uses section headings without numeric IDs. Throughout v7.0.0, this skill assigns stable IDs `FG.1`–`FG.10` to those exact 10 sections:

| ID | Upstream Section (`figure-guide`) | Core Standard |
| --- | --- | --- |
| `FG.1` | General Principle (总则) | A reader skimming only key figures and tables (at most glancing at captions, ideally no body text) understands the core claims. |
| `FG.2` | Font (字体) | Arial or Helvetica for all figure text; avoid serif fonts; text size close to caption size at **100% PDF zoom**. |
| `FG.3` | Content (内容) | Include concrete examples (data samples, outputs, screenshots), mandatory generation samples for vision-generation work, and PyTorch/pseudocode for core algorithms. |
| `FG.4` | Diagrams (示意图) | Simple core-idea figure (MoCo/Wanda); side-by-side contrast with concrete numbers; pure black text/borders/arrows; no bold; tight spacing; box-fit text; thin borders; sharp borderless arrows; background blocks over dividers; dark-bg/white-text option; closed multi-page boxes. |
| `FG.5` | Plots / matplotlib (Plot) | Palette `#483e8c`, `#1b76d2`, `#dc8969`; landscape aspect ratio; sharp rectangular bars (no rounded corners); faint dashed grid; manual round ticks; blue-orange heatmap (never red-green); Colab template. |
| `FG.6` | Tables (表格) | Zero vertical lines (Kaiming He / MAE style); generous row spacing; equal-width numeric columns; centered headers; bold **only** best result per column; `\tablestyle`, `x{N}`, `\shline`. |
| `FG.7` | Captions (Caption) | Detailed, self-contained captions for core figures/tables (never 0.5–1 line); smaller font (`\captionsetup{font=footnotesize}`); placed below by default; manual figure–caption–text spacing. |
| `FG.8` | Layout (布局) | Full-width core figures (one concept per row); `<= half page` from first text reference (post-Experiments); every figure/table cited at least once; 2-up minor figures; `wrapfigure` fallback; centered side-by-side gap; vertical alignment. |
| `FG.9` | Variety & Rhythm (多样性与节奏) | Mix line plots, bar charts, heatmaps, diagrams, qualitative samples, and varied tables; interleave figures and tables; avoid two consecutive text-only pages (Cambrian-1 reference). |
| `FG.10` | Tools & Export (工具与导出) | Vector `.pdf` for all plots/diagrams (JPG/PNG only for raster photos/samples); `bbox_inches='tight'` / `pdfcrop`; HTML/CSS or Python via **Chrome Print-to-PDF** vector; anti-AI-HTML style; 3–4 side-by-side layout variants; do not over-rely on text-to-image; PPT/Keynote OK; avoid Google Slides; Dropbox–Overleaf sync. |

---

## 2. Full Mapping: Yu Jing (`00`–`12`, `11-pre`) & Ext. `13`–`18` <-> ZLab (`G.1`–`D.6`, `FG.1`–`FG.10`)

Every single one of the **79 writing-guide rules** (`G.1`–`D.6`) and **10 figure-guide sections** (`FG.1`–`FG.10`) is mapped below. Prefix counts: `G` (5) + `S` (12) + `L` (10) + `F` (7) + `LA` (4) + `C` (10) + `AP` (8) + `P` (5) + `LLM` (4) + `SUB` (4) + `CR` (4) + `D` (6) = **79**.

| Course Module / Extension | Core Focus | Aligned ZLab Writing Rules (79/79) | Aligned ZLab Figure Sections (10/10) | Primary Playbook(s) |
| --- | --- | --- | --- | --- |
| `L00` Series Overview | Course scope & holistic writing mindset | `G.1` (reader-first mindset) | `FG.1` | [`lecture-00`](../lectures/lecture-00-series-overview.md) |
| `L01` Overview | Problem–method–evidence closure; writing as thinking | `G.1`, `G.2`, `G.4`, `G.5` | `FG.1` | [`01-overview.md`](./01-overview.md) |
| `L02` Conception & Title | Sharp story, problem tension, crisp title | `G.1`, `G.3`, `G.5`, `S.11` | — | [`02-conception-and-title.md`](./02-conception-and-title.md) |
| `L03` Abstract & Introduction | Conflict hook, explicit contributions, funnel narrative | `G.1`, `G.2`, `G.3`, `S.1`, `S.2`, `S.3`, `S.4` | — | [`03-abstract-and-introduction.md`](./03-abstract-and-introduction.md) |
| `L04` Related Work & Method | Non-chronological synthesis, clear novel modules | `S.5`, `S.8`, `S.9`, `S.11`, `S.12` | `FG.3` (pseudocode/PyTorch) | [`04-related-work-and-method.md`](./04-related-work-and-method.md) |
| `L05` Experiments, Conclusion & Refs | Core evidence, ablations, insights beyond abstract | `G.4`, `G.5`, `S.6`, `S.7`, `S.10`, `C.1`, `C.3`, `C.4` | `FG.3` (samples/examples) | [`05-experiments-conclusion-references.md`](./05-experiments-conclusion-references.md) |
| `L06` Motivation Figure | Visual conflict & why-us contrast at first glance | `G.3` | `FG.1`, `FG.2`, `FG.4` (MoCo/Wanda contrast) | [`06-motivation-figure.md`](./06-motivation-figure.md) |
| `L07` Framework Figure Overview | Figure-before-text skeleton, input/output, consistency | `G.1`, `S.5` | `FG.1`, `FG.2`, `FG.4`, `FG.8` | [`07-framework-figure-overview.md`](./07-framework-figure-overview.md) |
| `L08` Framework Figure Extension | Highlight novel steps, real data effects over formulas | `G.1` | `FG.3`, `FG.4`, `FG.7`, `FG.9`, `FG.10` | [`08-framework-figure-extension.md`](./08-framework-figure-extension.md) |
| `L09` Concise & Rigorous | Plain, tight, rigorous academic English | `L.1`, `L.2`, `L.3`, `L.4`, `L.5`, `L.6`, `L.7`, `L.8`, `L.9`, `L.10` | — | [`09-concise-and-rigorous.md`](./09-concise-and-rigorous.md) |
| `L10` Terms, Symbols, Figures & Refs | Formatting consistency, precision, BibTeX hygiene | `F.1`, `F.2`, `F.3`, `F.4`, `F.5`, `F.6`, `F.7`, `C.2`, `C.5`, `C.6`, `C.7`, `C.8`, `C.9`, `C.10` | `FG.2`, `FG.7`, `FG.8` | [`10-terminology-symbols-figures-references.md`](./10-terminology-symbols-figures-references.md) |
| `L11-pre` Prerequisites | Research taste, reader empathy, scoping before ideas | `G.1`, `G.4`, `G.5` | — | [`11-pre-prerequisites.md`](./11-pre-prerequisites.md) |
| `L11` Innovation Angles | Concrete contribution framing (`三个一`) | `G.2`, `G.3`, `G.5`, `S.5` | — | [`11-innovation-angles.md`](./11-innovation-angles.md) |
| `L12` Finding Papers & Lit Review | Thorough, accurate, balanced citation coverage | `L.5`, `C.1`, `C.2`, `C.3`, `C.4`, `C.9` | — | [`12-find-papers-literature-review.md`](./12-find-papers-literature-review.md) |
| `Ext. 13` Review Feedback & Evidence | Claim→contract→code→artifact→policy integrity | `G.4`, `G.5`, `C.1`, `C.2`, `LLM.1` | `FG.7` | [`13-review-feedback-evidence-contract.md`](./13-review-feedback-evidence-contract.md) |
| `Ext. 14` Figure Schema & Rendering Gate | Author-approval gate + `draw.io`-primary vector craft | `LA.3`, `LA.4` | `FG.2`, `FG.3`, `FG.4`, `FG.5`, `FG.7`, `FG.8`, `FG.9`, `FG.10` | [`14-figure-schema-and-rendering-gate.md`](./14-figure-schema-and-rendering-gate.md) |
| `Ext. 15` Table Taxonomy & Layout | Semantic table roles + MAE LaTeX execution | `F.3`, `F.4`, `F.6`, `F.7` | `FG.6`, `FG.7` | [`15-table-taxonomy-and-layout.md`](./15-table-taxonomy-and-layout.md) |
| `Ext. 16` Fast-Reader & Skim Path | Title/abstract/figures/tables-first comprehension | `G.1`, `G.2`, `G.3`, `S.3`, `S.4` | `FG.1` | [`16-fast-reader-and-skim-path.md`](./16-fast-reader-and-skim-path.md) |
| `Ext. 17` Native Register & AI Detection | Natural rhythm, anti-cliché prose, ethical LLM rules | `L.1`, `L.4`, `L.6`, `F.2`, `LLM.1`, `LLM.2`, `LLM.3`, `LLM.4` | — | [`17-native-register-and-ai-detection.md`](./17-native-register-and-ai-detection.md) |
| `Ext. 18` Submission-Sprint Discipline | Frozen baselines, layout polish, final-24h checks | `LA.1`, `LA.2`, `LA.3`, `LA.4`, `SUB.1`, `SUB.2`, `SUB.3`, `SUB.4` | `FG.8`, `FG.10` | [`18-submission-sprint-discipline.md`](./18-submission-sprint-discipline.md) |
| `Ext. 20` EGM Cold-Read Gate | Fresh-context 3-Goldfish audit across all rules | `LLM.1`, `LLM.2`, `LLM.3`, `LLM.4` (+ full 79-rule rubric) | `FG.1`–`FG.10` | [`20-egm-cold-read-acceptance-gate.md`](./20-egm-cold-read-acceptance-gate.md) |
| `Ext. 21` Code Release & Dissemination | Overleaf setup, Appendix craft, GitHub & outreach | `AP.1`, `AP.2`, `AP.3`, `AP.4`, `AP.5`, `AP.6`, `AP.7`, `AP.8`, `P.1`, `P.2`, `P.3`, `P.4`, `P.5`, `CR.1`, `CR.2`, `CR.3`, `CR.4`, `D.1`, `D.2`, `D.3`, `D.4`, `D.5`, `D.6`, `SUB.4` | `FG.10` (Dropbox–Overleaf sync) | [`21-code-release-and-dissemination.md`](./21-code-release-and-dissemination.md) |
| `Ext. 22` Draw.io & Visual Workflow | Step 0 Visual Search, `drawio_helper.py`, Visual Goldfish | `LA.3`, `LA.4`, `LLM.1`, `LLM.4` | `FG.1`–`FG.10` | [`22-drawio-browser-visual-workflow.md`](./22-drawio-browser-visual-workflow.md) |
| `Ext. 23` Concrete Agent Runbooks | 5 command-level end-to-end academic workflows | `G.1`–`D.6` (operational index) | `FG.1`–`FG.10` | [`23-concrete-agent-runbooks.md`](./23-concrete-agent-runbooks.md) |

---

## 3. Decisive Resolution of the 6 Core Tensions (`T1`–`T6`)

Use these exact defaults in every manuscript and Goldfish review pass. Do not mix conflicting options inside the same paper.

| # | Tension | Competing Defaults | Decisive v7.0.0 Resolution | Bounded Exception |
| --- | --- | --- | --- | --- |
| **T1** | **Related Work Position** | Traditional CV/NLP/ML order (after Intro, common in `L04`) vs. `S.8` (before Conclusion, ConvNeXt style). | **Default: before Conclusion** (`S.8`, ConvNeXt) to preserve an unbroken `Intro → Method` motivation flow. Keep it compact: 2–3 solid `\paragraph{}` blocks (6–8 lines each, excl. citations), max 4 blocks (`S.9`), never subsections. **Always** preserve `L04`'s progressive, non-chronological synthesis (group by problem/paradigm, end each group with the gap your work closes). | Place Related Work right after Introduction **only** when venue convention mandates it or readers truly need prior taxonomy before understanding the Method (first check whether 2–3 sentences in Intro suffice). |
| **T2** | **Terminologies & Contribution Bullets** | Naming sub-modules freely / mandatory Intro bullet list (`L03`) vs. `G.1` corollary (max one new term) & `G.2` (bullets optional). | **Max-one-new-term discipline** (`G.1` corollary: most great papers introduce one memorable term like Transformer or ResNet; reuse plain English for helper components). State core contributions in **2–3 explicit sentences** in both Abstract and Intro (`G.2`). Intro contribution bullets are **optional** when those 2–3 sentences already scan cleanly, or **at most 3 sharp, non-redundant bullets** when they materially aid fast-reader skimming (`L03`, `Ext. 16`). | Multi-part benchmark/system papers may name a second term only if it refers to an independently released artifact (e.g., dataset name + model name), and every acronym is expanded on first use (`L.9`). |
| **T3** | **Figure Simplicity vs. Full Pipeline** | Detailed multi-stage Method diagram (`L07`–`L08`, e.g. MuKEA) vs. ultra-minimal core-idea figure (`FG.4`, MoCo/Wanda). | **Two-Tier Visual Hierarchy.** **Tier 1 (Fig. 1 / core idea):** MoCo-level simplicity or Wanda-level left–right concrete-number contrast (`FG.4`, `L06`). **Tier 2 (Method figure):** show **only** the novel steps and formula *effects* (ET-BERT style, `L08`, `FG.4`), keeping `L07` input/output + figure–text naming consistency, crisp pure-black thin lines/arrows, Arial/Helvetica, no bold, and box-fit text. Push boilerplate engineering pipelines (standard loaders, preprocessing, logging) to secondary figures or the Appendix. | **Numeric boundary (`Ext. 14` + `FG.4`):** never dump reported benchmark result tables or raw un-worked equations into a framework diagram; **illustrative/toy concrete numbers** (e.g., Wanda's pruning weights or a `0.12 / 0.81` scoring convention) are encouraged because they show what the operation *does*. |
| **T4** | **Detailed Self-Contained Captions vs. Minimalism** | Two-clause minimalist captions (narrow `Ext. 14` venue-capped case) vs. detailed self-contained captions (`FG.7`). | **Default: detailed, self-contained captions** (`FG.7`) for every key figure and table — never 0.5–1 line. State what is shown, setup/contract, takeaway, and symbol/bold/dash conventions (`Ext. 13`), paired with anti-fluff discipline (`L.1`). Set `\captionsetup{font=footnotesize}` (or at least `small` if venue permits) and place captions **below** figures and tables unless venue templates override. | Restrict 2-clause minimalist captions **strictly** to narrow venue-capped cases (e.g., tight 4-page workshops) **and only when** the figure or table alone encodes 100% of labels, units, and numbers unambiguously. |
| **T5** | **Tooling & Vector Figure Workflow** | PowerPoint-only modular editing (`Ext. 14`) vs. code-driven `draw.io`/HTML/Python vector generation (`FG.10`, `Ext. 22`). | **`draw.io`-Primary Vector Figure Workflow** under `Ext. 14`'s **explicit per-figure author-approval rendering gate** (design schema first; never auto-render unrequested final art; full pipeline in [`22-drawio-browser-visual-workflow.md`](./22-drawio-browser-visual-workflow.md)):<br>**(a) Step 0 Visual Inspiration Harvest:** never draw blind — cited same-domain top-venue PDFs + bundled ZLab examples → IDE built-in browser → Google Images / Google Visual Search (Lens) seed crop (pause cleanly on CAPTCHA/anti-bot, never bypass; arXiv/PWC/S2 fallback) → multimodal vision layout-grammar extraction.<br>**(b) Diagrams (Primary Default):** code-driven **`draw.io` (mxGraph XML)** via `scripts/drawio_helper.py` (`scaffold` → `audit --strict` `DRAW.1–DRAW.4` → `export --pdf --png`, auto-detecting local `draw.io` CLI or headless Chrome/Edge `preview-html` fallback).<br>**(c) Data Plots:** `matplotlib` -> vector `.pdf` (`pdf.fonttype: 42`, Arial/Helvetica, `#483e8c`/`#1b76d2`/`#dc8969`, landscape, sharp rectangular bars, manual round ticks, faint dashed grid, blue-orange heatmap, `bbox_inches='tight'`).<br>**(d) Fallbacks:** IDE browser `app.diagrams.net`, **HTML/CSS/SVG -> headless Chrome/Edge Print-to-PDF vector + `pdfcrop`** (3–4 layout variants, Anti-AI-HTML gate), or **PowerPoint/Keynote -> vector PDF**.<br>**(e) Step 3 Visual Goldfish Gate:** rendered high-DPI `.png` / 100%-zoom PDF preview + caption **only** to a fresh-context multimodal vision reviewer before author signoff.<br>**Never** use Google Slides, **never** export plots/diagrams as PNG/JPG (or HTML→PNG→PDF), and **never** use single-pass text-to-image AI output as final paper art. | Raster photos, dataset samples, environment screenshots, and qualitative generation outputs (`FG.3`) are natively raster and use high-resolution PNG/JPG. |
| **T6** | **Table Semantics + MAE Styling & Page-Limit Timing** | Rich semantic table types (`Ext. 15`) + frozen-baseline caution (`Ext. 18`) vs. minimal visual tables (`FG.6`) + exact page-limit filling (`LA.2`, `SUB.1`). | **Stack both cleanly.** Choose *what* each table proves using `Ext. 15`'s taxonomy (positioning, dataset attributes, benchmark-defining method-breadth table, separated cross-protocol reference table, ablation table). Typeset *how* it looks using `FG.6` Kaiming He / MAE LaTeX execution: **zero vertical lines**, generous row spacing, equal-width numeric columns (`x{N}`), centered sentence-case headers (`F.4`), **bold only the best result per column**, 1-decimal precision (`F.6`), consistent math-mode numerals (`F.7`), `\tablestyle`, and `\shline`.<br>**Timing:** Draft freely with zero premature squeezing (`LA.2`). Enforce **exact** conference page limit (not one line short, not one line over) **only in the final 24 hours** (`SUB.1`, conference submission only — not arXiv). Always respect `Ext. 18` frozen-baseline approval and raw-number receipt safety. | Checkmarks (`✓`/`✗`) belong exclusively to Table 1 positioning/capability matrices (`Ext. 15`), never to attribute/composition tables. Cross-protocol reference numbers stay in a separate table or labeled block, never ranked alongside native results. |

---

## 4. Copy-Ready LaTeX Preamble & Table Snippets

These exact macros combine ZLab's [`writing-guide`](../zlab-guides/writing-guide-en.md) (`Useful LaTeX commands`), [`figure-guide`](../zlab-guides/figure-guide-en.md), and [`examples/good_table.tex`](../zlab-guides/examples/good_table.tex). Verify compatibility with your venue's `.sty` (never override mandated venue margins or caption sizes).

```latex
% --- Typography & widow-line reduction (LA.1) ---
\usepackage{microtype}

% --- Method name macros with automatic trailing space (P.3) ---
\usepackage{xspace}
\newcommand{\method}{MethodName\xspace}
\newcommand{\methodshort}{MN\xspace}

% --- Soft citation & internal link colors (C.10, MAE palette) ---
\usepackage{xcolor}
\definecolor{citecolor}{HTML}{0071BC} % citation links
\definecolor{linkcolor}{HTML}{ED1C24} % internal links (refs, TOC, etc.)
\usepackage[pagebackref=false, breaklinks=true, colorlinks,
            citecolor=citecolor, linkcolor=linkcolor, bookmarks=false]{hyperref}

% --- Clean URL line breaks (C.6, CR.3) ---
\usepackage{url}
\def\UrlBreaks{\do\/\do-}

% --- Compact MAE-style paragraph titles: capitalize first word only (F.5) ---
\renewcommand{\paragraph}[1]{\vspace{1.25mm}\noindent\textbf{#1}}

% --- Author comment toggle: flip to \commentsfalse before submission/arXiv (SUB.3) ---
\newif\ifcomments \commentstrue
\newcommand{\ab}[1]{\ifcomments{\color{orange}[AB: #1]}\fi}

% --- Caption sizing & placement: smaller than body, below floats (FG.7) ---
\usepackage[font=footnotesize,position=bottom]{caption}

% --- MAE / Kaiming He table primitives (FG.6) ---
\usepackage{array}
\newcolumntype{x}[1]{>{\centering\arraybackslash}p{#1pt}}

\newlength\savewidth
\newcommand\shline{\noalign{\global\savewidth\arrayrulewidth
  \global\arrayrulewidth 1pt}\hline\noalign{\global\arrayrulewidth\savewidth}}

\newcommand{\tablestyle}[2]{\setlength{\tabcolsep}{#1}%
  \renewcommand{\arraystretch}{#2}\centering\footnotesize}
```

### Copy-Ready `FG.6` Good Table Example

Matches [`../zlab-guides/examples/good_table.tex`](../zlab-guides/examples/good_table.tex) (compare directly against the negative example [`../zlab-guides/examples/bad_table.tex`](../zlab-guides/examples/bad_table.tex)). Upgrade the caption in core result tables to meet `FG.7` self-contained detail (split, seed/statistic, setup, and bold convention).

```latex
\begin{table}[t]
{\tablestyle{4pt}{1.1}
\begin{tabular}{lx{54}x{54}x{54}}
method & top-1 acc. (\%) & params (M) & FLOPs (G) \\
\shline
ResNet-50 & 76.1 & 25.6 & 4.1 \\
ViT-B & 81.8 & 86.6 & 17.6 \\
ours & \textbf{83.1} & 28.4 & 4.5 \\
\shline
\end{tabular}}
\caption{Comparison with prior backbones on ImageNet-1K validation (224$\times$224 input, single-crop evaluation). \textbf{Bold} marks the best result per column. Metrics are reported to one decimal place (F.6) with zero vertical lines (FG.6).}
\label{tab:imagenet_main}
\end{table}
```

---

## 5. Copy-Ready `matplotlib` Vector Plot Template (`FG.5`)

Directly aligned with ZLab's [`examples/make_page_demo.py`](../zlab-guides/examples/make_page_demo.py) and official [Colab plot template](https://colab.research.google.com/drive/1qNRjVUKKWr_9oKR1StkBW4ojTWewuq2W?usp=sharing). After generating any `.pdf`, inspect it **embedded inside the compiled LaTeX PDF at 100% zoom** (`FG.2`) so rendered text closely matches caption size.

```python
"""ZLab FG.2 / FG.5 / FG.10 vector matplotlib template.

Produces publication-ready, cropped vector PDFs matching examples/make_page_demo.py:
- Arial / Helvetica sans-serif font, editable TrueType text (pdf.fonttype=42)
- Font sizes scaled to match footnotesize caption (~8-9 pt) at 1-col CVPR width (3.25 in)
- Recommended palette: #483e8c (purple), #1b76d2 (blue), #dc8969 (orange/coral)
- Landscape aspect ratio, manual round ticks, faint dashed grid, sharp rectangular bars
- Heatmap default: blue-orange diverging colormap (never red-green)
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Canonical ZLab palette (FG.5)
ZLAB_PURPLE = "#483e8c"
ZLAB_BLUE = "#1b76d2"
ZLAB_ORANGE = "#dc8969"

def configure_zlab_style():
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
        "pdf.fonttype": 42,       # selectable text in PDF (FG.10)
        "ps.fonttype": 42,
        "axes.unicode_minus": False,
    })

def make_line_plot(out_pdf="fig_scaling.pdf"):
    configure_zlab_style()
    # 1-column CVPR width ~3.25 in; landscape rectangle (never square/portrait)
    fig, ax = plt.subplots(figsize=(3.25, 2.1))
    xs = [1, 2, 4, 8, 16, 32]
    pos = list(range(len(xs)))
    ours = [62.0, 68.5, 73.8, 77.6, 80.1, 81.4]
    base = [55.2, 60.1, 65.0, 69.3, 73.0, 75.8]

    ax.plot(pos, ours, "-^", color=ZLAB_BLUE, lw=2.2, ms=6, label="Ours")
    ax.plot(pos, base, "-v", color=ZLAB_ORANGE, lw=2.2, ms=6, label="Baseline")

    # Manual clean ticks (never auto-generated decimals like 30.3, 71.1)
    ax.set_xticks(pos, [str(v) for v in xs])
    ax.set_yticks([55, 60, 65, 70, 75, 80])
    ax.tick_params(labelsize=8)
    ax.set_xlabel("Training compute (GPU days)", fontsize=9)
    ax.set_ylabel("Top-1 accuracy (%)", fontsize=9)
    ax.set_title("ImageNet-1K", fontsize=9.5)

    # Faint dashed grid for readability (FG.5)
    ax.grid(True, ls="--", lw=0.6, color="#b0b0b0")
    ax.legend(loc="lower right", fontsize=8, fancybox=True,
              framealpha=1.0, edgecolor="#d0d0d0")

    fig.tight_layout(pad=0.1)
    fig.savefig(out_pdf, bbox_inches="tight", pad_inches=0.01)
    plt.close(fig)

def make_bar_plot(out_pdf="fig_ablation.pdf"):
    configure_zlab_style()
    fig, ax = plt.subplots(figsize=(3.25, 2.0))
    labels = ["Base", "+Part A", "+Part B", "Ours"]
    vals = [71.2, 74.5, 76.0, 79.4]
    colors = [ZLAB_ORANGE, ZLAB_PURPLE, ZLAB_PURPLE, ZLAB_BLUE]

    # Sharp rectangular bars — NO rounded corners (FG.5)
    x = np.arange(len(labels))
    ax.bar(x, vals, width=0.58, color=colors, edgecolor="#000000", linewidth=0.6)
    ax.set_xticks(x, labels)
    ax.set_yticks([65, 70, 75, 80])
    ax.set_ylim(65, 82)
    ax.tick_params(labelsize=8)
    ax.set_ylabel("Score (%)", fontsize=9)
    ax.yaxis.grid(True, ls="--", lw=0.6, color="#b0b0b0")
    ax.set_axisbelow(True)

    fig.tight_layout(pad=0.1)
    fig.savefig(out_pdf, bbox_inches="tight", pad_inches=0.01)
    plt.close(fig)

def make_heatmap(matrix, out_pdf="fig_heatmap.pdf"):
    configure_zlab_style()
    fig, ax = plt.subplots(figsize=(3.25, 2.2))
    # Color-blind-safe blue-orange palette; NEVER red-green (FG.5)
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list(
        "zlab_bo", [ZLAB_BLUE, "#ffffff", ZLAB_ORANGE]
    )
    im = ax.imshow(matrix, cmap=cmap, aspect="auto")
    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.ax.tick_params(labelsize=8)
    ax.tick_params(labelsize=8)
    fig.tight_layout(pad=0.1)
    fig.savefig(out_pdf, bbox_inches="tight", pad_inches=0.01)
    plt.close(fig)
```

---

## 6. Quick Anti-AI-HTML Diagram Gate (`FG.4`, `FG.10`)

**Primary default (`v7.0.0`, `Ext. 22`):** build diagrams in code-driven `draw.io` (mxGraph XML) via `scripts/drawio_helper.py` (`scaffold` → `audit --strict` → `export --pdf --png` → Visual Goldfish). When falling back to HTML/CSS/SVG -> **Chrome/Edge Print-to-PDF** vector + `pdfcrop` (see [`../zlab-guides/examples/diagram_ai_style.html`](../zlab-guides/examples/diagram_ai_style.html) vs. [`diagram_simple.html`](../zlab-guides/examples/diagram_simple.html)), request **3–4 layout variants side by side** in one HTML sheet, pick one, and verify every item before embedding:

- [ ] No ALL-CAPS category labels or eyebrow tags (use sentence case, `F.4`).
- [ ] No bold across whole boxes/labels (regular weight; bold at most 1–2 emphasis words, `FG.4`).
- [ ] Text, borders, and arrows are **pure black `#000000`** (gray allowed only for secondary hints, never the darkest tone).
- [ ] No CSS drop shadows, gradients, pill badges, or curved gray connector arrows; use thin, sharp, straight, borderless black arrows.
- [ ] Boxes have thin black borders (or soft flat background blocks with white gaps replacing dividers, Vero style) and **box-fit text** (not floating in wide empty margins).
- [ ] Exported via **Chrome Print-to-PDF** (vector text selectable) and cropped with `pdfcrop` — never HTML -> PNG -> PDF.
