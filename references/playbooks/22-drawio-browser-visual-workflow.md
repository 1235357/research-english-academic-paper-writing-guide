# Draw.io, Browser Visual Inspiration & Visual Goldfish Workflow (v7.0.0)

> **Provenance note (`Ext. 22`):** This playbook operationalizes **T5** (`v7.0.0`) by turning [14-figure-schema-and-rendering-gate.md](./14-figure-schema-and-rendering-gate.md), [19-zlab-synthesis-and-tensions.md](./19-zlab-synthesis-and-tensions.md), and ZLab [`FG.1–FG.10`](../zlab-guides/figure-guide-en.md) into a single executable, agent-runnable **6-step visual pipeline** centered on:
> 1. **Step 0 Visual Inspiration Harvest** (cited top-venue papers + bundled ZLab examples + IDE built-in browser Google Images / Google Visual Search / Lens — never draw blind),
> 2. **Code-driven `draw.io` (mxGraph XML) as Primary Default** via [`../../scripts/drawio_helper.py`](../../scripts/drawio_helper.py),
> 3. **Browser (`app.diagrams.net` / HTML-CSS-SVG Print-to-PDF) and PowerPoint/Keynote fallbacks** (never Google Slides, never raster PNG/JPG final diagrams/plots, never single-pass text-to-image final art),
> 4. **Mandatory EGM Visual Goldfish Cold-Read Gate** (rendered PNG / 100%-zoom PDF preview + caption **only** to a fresh-context multimodal vision reviewer).
>
> Yu Jing's 2022 course ([L06](../lectures/lecture-06-motivation-figure.md)–[L08](../lectures/lecture-08-framework-figure-extension.md)) grounds **figure logic, figure-before-text, formula effects on real data, and visual consistency** — it predates `draw.io` CLI automation, Google Visual Search browser workflows, and multimodal Visual Goldfish review. Always keep that provenance explicit.

---

## Pipeline Overview

```text
Step 0: Visual Inspiration Harvest (DO NOT draw blind!)
   -> Cited same-domain top-venue PDFs + references/zlab-guides/examples/
   -> IDE built-in browser -> Google Images / Google Visual Search (Lens) seed crop
   -> Pause cleanly on CAPTCHA/anti-bot (NEVER bypass!) -> arXiv/PWC/S2/ZLab fallback
   -> Multimodal vision layout-grammar extraction (panel count, arrow grammar, hierarchy)
        |
Step 1: Blueprint + 2-3 Layout Options + Author Gate (Ext. 14)
   -> FIGURE_SCHEMA.md entry + T3 Two-Tier Visual Hierarchy + T4 draft caption
   -> Present 2-3 options (contrast / pipeline / grid); obtain explicit per-figure approval
        |
Step 2: Code-Driven Production
   -> PRIMARY DEFAULT (diagrams): draw.io mxGraph XML via scripts/drawio_helper.py
   -> Data plots: matplotlib -> vector .pdf (FG.5, bbox_inches='tight')
   -> Fallbacks: app.diagrams.net / HTML-CSS-SVG -> headless Chrome/Edge Print-to-PDF + pdfcrop,
                 or PowerPoint/Keynote -> vector .pdf
   -> Deterministic audit: python -B scripts/drawio_helper.py audit fig.drawio --strict
        |
Step 3: Mandatory EGM Visual Goldfish Cold-Read Gate
   -> Packet = rendered high-DPI .png (or 100%-zoom PDF page crop) + exact caption ONLY
   -> EXCLUDE chat history, story-brief.md, prior verdicts, and raw XML notes
   -> Fresh-context multimodal vision reviewer inspects actual pixels -> PASS / FAIL -> fix loop
        |
Step 4: LaTeX Embedding, Page-Rhythm Audit & Author Signoff
   -> Embed vector .pdf -> audit_latex_zlab.py -> 100%-zoom PDF visual check (FG.2, FG.8-FG.9)
   -> Explicit human visual signoff (LLM.1, EGM Slide 43)
        |
Step 5: Camera-Ready Reproducibility Archive
   -> Store editable .drawio / .html / .py plot scripts beside exported .pdf (CR.1-CR.4)
```

---

## Step 0 — Visual Inspiration Harvest (Never Draw Blind)

Starting from a blank canvas creates generic boxes and AI-slop cards. Build a concrete, **same-domain, same-figure-type** visual reference library before writing a single line of XML or code:

### Source Order (Fastest, Highest-Signal First)
1. **Cited same-domain top-venue papers already in your `.bib`:** Pull PDFs of 3–5 strong accepted papers solving a closely related problem (e.g., CVPR/ICCV/ECCV/NeurIPS/ICML/ACL). Open the exact figure type you need (motivation contrast, framework overview, ablation plot, or qualitative grid).
2. **Bundled ZLab visual exemplars (`references/zlab-guides/examples/`):** Inspect relevant local benchmarks directly:
   - Motivation / simple mechanism: [`moco_fig1.png`](../zlab-guides/examples/moco_fig1.png), [`wanda_fig1.png`](../zlab-guides/examples/wanda_fig1.png)
   - Framework / dark-bg / flat-grid styling: [`dyt_diagram.png`](../zlab-guides/examples/dyt_diagram.png), [`reward_types.png`](../zlab-guides/examples/reward_types.png), [`wanda_algo.png`](../zlab-guides/examples/wanda_algo.png)
   - Clean vs. AI-HTML diagram contrast: [`compare_pipeline_en.png`](../zlab-guides/examples/compare_pipeline_en.png), [`compare_ai_style_en.png`](../zlab-guides/examples/compare_ai_style_en.png), [`diagram_simple.html`](../zlab-guides/examples/diagram_simple.html)
   - Plot & page-scale typography: [`plot_template.png`](../zlab-guides/examples/plot_template.png), [`compare_page_en.png`](../zlab-guides/examples/compare_page_en.png)
3. **IDE built-in browser → Google Images / Google Visual Search (Lens):**
   - Crop **one module or single sub-panel** (never the entire messy page) from a strong seed figure.
   - Search by image using Google Visual Search / Lens inside the IDE built-in browser and append **task/domain keywords** (e.g., `"video grounding"`, `"pruning activation"`, `"multimodal alignment"`) to filter out wrong-domain layouts.
   - Feed the strongest same-domain match back in for one more hop to collect 4–6 clean references.
4. **Hard CAPTCHA / anti-bot safety boundary:**
   > If Google Images, Google Visual Search / Lens, or any publisher site presents a **CAPTCHA, "verify you are human" challenge, login wall, or anti-bot gate**, **STOP immediately and report the block to the user** (or ask the user to complete it directly in the visible browser UI). **NEVER** solve, wait out, click through, automate around, scrape cached copies, or bypass any anti-bot gate.
5. **Zero-blockage fallback sources** (use immediately when blocked or offline):
   - **arXiv** (`https://arxiv.org/list/cs.CV/recent` etc. — inspect HTML/PDF papers directly),
   - **Papers with Code** (`https://paperswithcode.com/` task pages),
   - **Semantic Scholar** (`https://www.semanticscholar.org/` figure extraction tab),
   - **Bundled ZLab examples** listed above, plus Yu Jing's named case-study PDFs in [lecture-index.md](../lecture-index.md) (`MuKEA`, `ET-BERT`, `DualVD`, `CogTree`, `DAM`).

### Multimodal Vision Layout-Grammar Extraction
Open each collected reference image with your vision reader and extract **structural grammar only** (never copy copyrighted artwork or literal labels):
- **Panel geometry & reading direction:** left-to-right linear, top-down split, `(a)/(b)` side-by-side contrast, or `2×3` flat grid with white gaps.
- **Visual hierarchy (`T3`):** what occupies the spotlight (accent color `#1b76d2` / `#483e8c` / `#dc8969`) vs. muted neutral context (`#f4f5f7`).
- **Concrete representation (`FG.3`, `L08`):** how data/matrix/formula *effects* appear (mini toy vectors, heatmaps, sample thumbnails, short PyTorch block).
- **Arrow & boundary grammar:** solid black forward flow, dashed feedback/objective, container borders vs. flat background blocks.
- **Density check:** word count per box, approximate font-size ratio vs. caption, breathing room around arrow labels.

Log these notes under `References:` inside `FIGURE_SCHEMA.md` (see [14-figure-schema-and-rendering-gate.md](./14-figure-schema-and-rendering-gate.md)).

---

## Step 1 — Blueprint, 2–3 Layout Options & Author Gate (`Ext. 14`)

Before rendering final pixels:
1. Confirm the figure's single **reader question**, **core claim**, and source-grounded artifacts (real module names, real toy/illustrative convention numbers — zero reported benchmark tables or un-worked equation blocks inside framework diagrams, `T3`).
2. Propose **2–3 genuinely distinct layout options** rather than tweaking one fragile sketch:
   - `contrast` — side-by-side `(a) Prior approach` vs. `(b) Proposed approach` (ideal for Fig. 1 motivation, *Wanda*/*L06*).
   - `pipeline` — left-to-right linear method diagram highlighting **only** novel steps in a dashed container (*ET-BERT*/*L07–L08*).
   - `grid` — `2×3` (or `2×2`) flat-panel category/example matrix with white gaps and zero cluttered dividers (*Vero*/*FG.4*).
3. Draft the **detailed, self-contained caption** (`T4` / `FG.7`: setup, conventions, core takeaway; `footnotesize`, placed below).
4. **Author-approval gate (`Ext. 14`):** Keep the LaTeX manuscript using a clean `\fbox` placeholder until the author explicitly approves rendering **that specific figure** and picks the preferred option.

---

## Step 2 — Code-Driven Production (`draw.io` Primary Default + Fallbacks)

### Primary Default for Diagrams — Code-Driven `draw.io` (mxGraph XML)
Use [`../../scripts/drawio_helper.py`](../../scripts/drawio_helper.py) (zero-dependency Python 3 stdlib; handles both uncompressed and compressed `.drawio` files):

```bash
# 1. Generate a ZLab + Yu Jing compliant starter .drawio (contrast | pipeline | grid)
python -B scripts/drawio_helper.py scaffold \
  --archetype pipeline \
  --title "Method overview: adaptive gating inside frozen encoder" \
  -o figures/fig2_method.drawio

# 2. Customize nodes/edges/toy examples cleanly in mxGraph XML
#    (tip: use &#xa; for multi-line labels inside XML value="..." attributes —
#    raw newlines are collapsed to spaces by XML attribute normalization!)

# 3. Run deterministic XML lint gate (must pass 0 findings under --strict)
python -B scripts/drawio_helper.py audit figures/fig2_method.drawio --strict --json

# 4. Generate self-contained offline SVG/HTML preview (optional standalone view)
python -B scripts/drawio_helper.py preview-html figures/fig2_method.drawio -o figures/fig2_method.html

# 5. Export vector PDF + high-DPI 3x PNG for Visual Goldfish Cold-Read
#    Auto-uses draw.io CLI (--export --format pdf --crop / --format png --scale 3 --border 8)
#    when installed, OR cleanly falls back to headless Chrome/Edge rendering preview-html
#    and prints exact draw.io CLI install + app.diagrams.net instructions.
python -B scripts/drawio_helper.py export figures/fig2_method.drawio --out-dir figures --pdf --png
```

#### Deterministic `DRAW.1–DRAW.4` Rules Enforced by `audit`
| Rule | Checks Caught | Pass Standard |
| --- | --- | --- |
| **`DRAW.1`** | Serif fonts (`Times New Roman`, `Georgia`, etc.) or tiny font size (`< 11pt`) in cell style or inline HTML. | `Arial` or `Helvetica` only; `>= 11pt` (`FG.2`). |
| **`DRAW.2`** | Drop shadows (`shadow=1`), bold abuse (`>= 2` bolded vertices or bolded `>= 3`-word labels), gray-as-darkest text/stroke. | `shadow=0`, regular weight (max 1–2 emphasis words), pure `#000000` ink (`FG.4`). |
| **`DRAW.3`** | ALL-CAPS AI-slop labels (`FEATURE EXTRACTION`, `PIPELINE`), sloppy curved edges (`curved=1`), rounded bar/pill abuse (`rounded=1` + `arcSize >= 20` or bar shape). | Sentence case (`F.4`), straight/orthogonal arrows (`curved=0;rounded=0`), sharp box corners (`FG.5`, `FG.10`). |
| **`DRAW.4`** | Dangling arrows (missing/invalid `source` or `target`), overlapping sibling boxes, empty unlabeled boxes. | Every arrow connects valid vertices; zero sibling collisions; every visible box labeled. |

> **Native `draw.io` CLI install (optional, recommended for native mxGraph PDF crop):**
> - Windows: `winget install JGraph.Draw`
> - macOS: `brew install --cask drawio`
> - Linux: `.deb` / AppImage from `https://github.com/jgraph/drawio-desktop/releases`
> When absent, `drawio_helper.py export` auto-detects headless Chrome or Edge and exports crisp vector PDF + 3× PNG from the projected inline SVG.

### Track A for Data Plots — `matplotlib` → Vector `.pdf` (`FG.5`, `FG.10`)
Use the copy-ready template in [19-zlab-synthesis-and-tensions.md](./19-zlab-synthesis-and-tensions.md) Section 5:
- `pdf.fonttype: 42`, Arial/Helvetica, `#483e8c` / `#1b76d2` / `#dc8969`, landscape aspect ratio, sharp rectangular bars, faint dashed grid, manually chosen round Y-axis ticks, blue-orange heatmaps (never red-green), `bbox_inches='tight'`.

### Approved Diagram Fallbacks (When `draw.io` Is Not Ideal)
1. **IDE built-in browser / `app.diagrams.net`:** Open your `.drawio` file via `File -> Open from -> Device`, perform final micro-dragging visually, then export `File -> Export as -> PDF...` (Crop checked) + `PNG...` (300% zoom, 8px border).
2. **HTML/CSS/SVG → headless Chrome/Edge Print-to-PDF + `pdfcrop`:** True vector PDF only (`--no-pdf-header-footer --print-to-pdf=out.pdf`), passing the Anti-AI-HTML checklist ([19-zlab-synthesis-and-tensions.md](./19-zlab-synthesis-and-tensions.md) Section 6). Render 3–4 layout variants side by side on one HTML sheet before committing.
3. **PowerPoint / Keynote → vector `.pdf`:** Good when dense bespoke vector art or real screenshot annotation dominates. Keep the `.pptx`/`.key` source beside the `.pdf`.

### Strictly Forbidden Tooling
- **Google Slides** (weak vector/font fidelity, poor crop/reproducibility).
- **PNG/JPG as final format** for plots or diagrams (raster photos, screenshots, dataset samples, and qualitative generation outputs are the only valid raster assets, `FG.3`, `FG.10`).
- **HTML → PNG → PDF** (looks blurry at zoom; destroys selectable text).
- **Single-pass text-to-image AI output** as final paper art (`Ext. 14` AI-material line: isolated raw fragments only, never whole diagram structure).

---

## Step 3 — Mandatory EGM Visual Goldfish Cold-Read Gate

**Never trust XML lint alone.** Deterministic checks catch syntax and style rules, **not** visual text overflow, clipped arrows, cramped whitespace, awkward label placement, or misleading visual hierarchy.

Launch a **fresh, isolated multimodal vision session** (zero history, e.g., new chat or isolated subagent) obeying the EGM isolation contract ([20-egm-cold-read-acceptance-gate.md](./20-egm-cold-read-acceptance-gate.md)):

- **Attached ONLY:**
  1. Rendered high-DPI `.png` preview (3× scale from Step 2) **or** a 100%-zoom rendered PDF page crop showing the figure in context,
  2. Exact draft `\caption{...}` text,
  3. Target column width (`1-col ~3.25 in` or `2-col ~6.875 in`).
- **STRICTLY EXCLUDED:** chat history, `story-brief.md`, prior Visual Goldfish reports, revision ledger, and raw `.drawio` XML / authoring notes.
- **Reviewer pixel checks (return `PASS` / `FAIL` per line with exact box/region location):**
  1. **Zero clipping / overflow / collision:** every multi-line label sits cleanly inside its box with breathing room; zero arrow shafts cutting across text; zero ghost duplicate labels (`Ext. 14` tell #7).
  2. **Legibility at final print width (`FG.2`):** text remains crisp and roughly caption-sized when scaled to target 1-col or 2-col width at 100% zoom; sans-serif throughout.
  3. **Standalone skim comprehension (`FG.1`, `L06–L07`):** state the figure's main message in 1–2 sentences *from the image alone* before checking the caption; flag any mismatch or missing concrete example (`FG.3`).
  4. **Anti-slop & color hygiene (`FG.4`, `FG.5`, `FG.10`):** pure `#000000` ink/lines/arrows, no drop shadows, no ALL-CAPS shouting, no curved gray connectors, no rounded bar corners, balanced spacing (neither sparse desert nor arrow tangle).
  5. **Numeric & formula hygiene (`T3`, `L08`):** no reported benchmark tables or un-worked equation blocks inside framework diagrams (illustrative/toy convention numbers OK).

Any `FAIL` → fix the `.drawio`/`.py`/`.html` source, re-run `audit --strict`, re-export, and re-run Visual Goldfish on the **new** PNG bytes.

---

## Step 4 — LaTeX Embedding, Page-Rhythm Audit & Author Visual Signoff

1. Replace the `\fbox` placeholder in `main.tex` with `\includegraphics[width=\textwidth]{figures/figX.pdf}` (or `\columnwidth` for minor 2-up figures, `FG.8`).
2. Compile the full paper PDF and inspect **at 100% zoom**:
   - **`FG.2`**: figure label sizes match caption size inside the compiled page (never tiny ticks!).
   - **`FG.8`**: core figures span full width (`1 concept per row`); `<= half page` from first text ref (from Experiments onward); every figure/table cited at least once; 2-up side-by-side gap centered & tops/subcaptions aligned.
   - **`FG.9`**: variety across diagrams/plots/bars/heatmaps/samples; interleaved figures and tables; **zero two consecutive text-only pages** (*Cambrian-1*).
3. Run static LaTeX/BibTeX check: `python -B scripts/audit_latex_zlab.py main.tex --bib refs.bib`.
4. **Author visual signoff (`LLM.1`, EGM Slide 43):** Present the compiled PDF page preview, Visual Goldfish report, and `drawio_helper.py audit` receipt to the author. Agent `PASS` is **never** human signoff.

---

## Step 5 — Camera-Ready Reproducibility Archive

Store editable sources right beside every exported `.pdf` (and sync locally via Dropbox–Overleaf, `P.1`, `FG.10`):

```text
figures/
  fig1_motivation.drawio       # editable primary source (mxGraph XML)
  fig1_motivation.pdf          # cropped vector PDF included by main.tex
  fig1_motivation.preview.png  # 3x snapshot for Visual Goldfish receipt (exclude from arXiv source tarball, SUB.3)
  fig2_method.drawio
  fig2_method.pdf
  fig3_scaling.py              # matplotlib script reading raw receipt JSON
  fig3_scaling.pdf
  FIGURE_SCHEMA.md             # reference log (Step 0), archetypes, draft captions
```

- Before arXiv upload (`SUB.3`): strip unused previews, `.drawio`/`.html` scratch files, and `%` comments from the public arXiv LaTeX tarball while archiving editable sources inside your versioned project/code repo (`CR.1–CR.4`) for camera-ready tweaks and future talks (`D.5–D.6`).
- Check **figure-text consistency** after any last-minute rename (`AP.4`, `L10`, `P.3`): update `.drawio` / `.py`, re-audit, re-export PDF, and re-run Step 3 Visual Goldfish on changed pixels.
