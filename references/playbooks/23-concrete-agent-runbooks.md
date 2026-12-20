# Concrete Agent Runbooks (v7.0.0): Five End-to-End Workflows

> **Provenance note (`Ext. 23`):** These command-level runbooks stitch together Yu Jing's 14-module course (`L00–L12`, `11-pre`), Princeton ZLab's 79+10 rules (`G.1–D.6`, `FG.1–FG.10`, CC-BY-4.0), and Skill Extensions `13–22` (including `drawio_helper.py` and the EGM 3-Goldfish Cold-Read Gate) into copy-pasteable execution checklists. Always read the matching transcript in `references/lectures/` and ZLab guide section in `references/zlab-guides/` first (`SKILL.md` Mandatory Protocol). Do **not** attribute tool commands or extension workflows to literal 2022 Yu Jing lecture quotes.

Always run helper scripts with `python -B` from the skill root (or pass full paths) to avoid `__pycache__/` clutter.

---

## Runbook 1 — 3-Axis Literature Review, 5W+1H Dataset Table & `三个一`

**Grounded in:** [L11-pre](../lectures/lecture-11-pre-prerequisites.md), [L11](../lectures/lecture-11-innovation-angles.md), [L12](../lectures/lecture-12-find-papers-literature-review.md), [12-find-papers-literature-review.md](./12-find-papers-literature-review.md), ZLab `C.1–C.4`, `C.9`, `G.3`.

### Step-by-Step Commands & Artifacts
1. **Generate the blank research-point canvas:**
   ```bash
   python -B scripts/new_research_point_canvas.py -o research_canvas.md
   ```
2. **Collect 3–5 year top-venue surveys, tutorials, and seed papers** (arXiv, Semantic Scholar, venue proceedings; pause cleanly if any browser site triggers CAPTCHA — never bypass). Record at least 15–30 core papers covering seminal + recent work.
3. **Run the 3-Axis Literature Mapping** inside `lit_review.md`:
   - **Axis 1 — Practical demand (`需求`):** what real capability does the task demand (accurate, fast, robust, safe, interpretable)?
   - **Axis 2 — Scientific problem (`科学问题`):** what mechanism-level bottleneck blocks that capability across multiple tasks (never just *"accuracy is low"*)?
   - **Axis 3 — Method generation (`方法`):** group papers into technical routes (*paradigm A → limitation → paradigm B → remaining gap*), **never** flat chronological lists (`L04`, `L12`).
4. **Build the 5W+1H Dataset Inspection Table** (inspect real authorized data samples/splits/evaluators where accessible; explicitly mark `document-only` where unavailable):

   | Dataset / Task | **Why** (capability) | **What** (I/O & metric) | **What** (concepts) | **How** (baseline ideas) | **What, reflective** (scientific problem) | **Where, reflective** (unsolved gap) | Inspection Mode |
   | --- | --- | --- | --- | --- | --- | --- | --- |
   | `<Name>` | ... | ... | ... | ... | ... | ... | `observed` / `document-only` |

5. **Fill `research_canvas.md` with the `三个一` verdict** (`static/11.pdf` Slide 19):
   - **1** field-recognized real need,
   - **1** essence-hitting scientific problem (check for the 3 confusions in `11-pre`: need≠problem, symptom≠mechanism, no *"hammer looking for a nail"*),
   - **1** effective method perspective + falsifiable verification plan.
6. **Exit check:** Test your working title right away:
   ```bash
   python -B scripts/check_title.py "Your Working Paper Title: Concise Scope"
   ```
   Confirm `<= ~15` words, zero hype (`novel`/`critical`/`great`), concrete scope (`L02`).

---

## Runbook 2 — `story-brief.md` & Line-Budgeted Drafting

**Grounded in:** [L02](../lectures/lecture-02-conception-and-title.md)–[L05](../lectures/lecture-05-experiments-conclusion-references.md), [03-abstract-and-introduction.md](./03-abstract-and-introduction.md)–[05-experiments-conclusion-references.md](./05-experiments-conclusion-references.md), [16-fast-reader-and-skim-path.md](./16-fast-reader-and-skim-path.md), [19-zlab-synthesis-and-tensions.md](./19-zlab-synthesis-and-tensions.md) (`T1–T6`), [20-egm-cold-read-acceptance-gate.md](./20-egm-cold-read-acceptance-gate.md).

### Step-by-Step Execution
1. **Create private `story-brief.md` (Elephant-only — NEVER attach to Goldfish cold-read packets!):**
   - Lock the **9-step Yu Jing chain**: `background → actual need → scientific problem → prior routes → why they fail → key insight → method → experiments → boundary/limitations`.
   - Lock **`T1–T6` defaults**:
     - `T1`: Related Work **before Conclusion** (`S.8`), `2–3` `\paragraph{}` blocks (`6–8` lines excl. cites, max `4`, `S.9`), zero subsections.
     - `T2`: max **1** coined core term (`G.1`); **2–3 explicit contribution sentences** (`G.2`); optional bullets `<= 3`.
     - `T3`: simple Fig. 1 + novel-steps-only Method figure.
     - `T4`: detailed self-contained captions (`FG.7`, `footnotesize`, below).
     - `T5`: `draw.io` primary default for diagrams + `matplotlib` `.pdf` for plots (`Ext. 22`).
     - `T6`: MAE zero-vertical-line tables (`FG.6`), defer page squeezing until final 24h (`LA.2`).
2. **Draft in a single `main.tex` (`P.2`) with `\method` macro (`P.3`) and `\fbox` figure placeholders (`Ext. 14`):**
   - Copy preamble macros from [19-zlab-synthesis-and-tensions.md](./19-zlab-synthesis-and-tensions.md) Section 4.
   - Keep drafting **uncrowded** — do NOT trim prose to fit pages before final 24h (`LA.2`).
3. **Enforce strict line & structure budgets during drafting:**
   - **Abstract (`S.3`):** `< 18` lines single-column equivalent; 5 slots (`challenge → gap → core approach → interlocking highlights → evidence & value`).
   - **Paragraphs (`S.1–S.2`):** 1 point/paragraph; `5–8` lines (1-col) or `<= 14` lines (2-col excl. cites); merge `< 3`-line orphans.
   - **Introduction (`S.4`):** ZERO hyperparameters, dataset versions, tool names, or forward-referenced Method details.
   - **Headings (`S.11–S.12`):** concrete/question-driven Method titles; zero `\subsubsection`; zero lone `\subsection`.
   - **Experiments (`L05`, `S.6–S.7`):** `conclusion → evidence → mechanism → anomaly`; include failure cases (mandatory for VLM/VQA/gen) and honest limitations.
4. **Run local prose & lint diagnostics (diagnostic reports only — never silently rewrite author prose, `LLM.1`):**
   ```bash
   python -B scripts/check_title.py "Your Exact Paper Title"
   python -B scripts/measure_prose_rhythm.py main.tex
   python -B scripts/audit_latex_zlab.py main.tex --bib refs.bib
   ```
5. **Fast-reader skim sanity check (`FG.1`, [16-fast-reader-and-skim-path.md](./16-fast-reader-and-skim-path.md)):** Run **Goldfish 1** (fresh session; Stage A sees title, abstract, headers, figures+captions, tables+captions ONLY; `story-brief.md` strictly excluded!) before polishing prose.

---

## Runbook 3 — `draw.io` + Google Visual Search + Visual Goldfish Loop

**Grounded in:** [22-drawio-browser-visual-workflow.md](./22-drawio-browser-visual-workflow.md), [14-figure-schema-and-rendering-gate.md](./14-figure-schema-and-rendering-gate.md), [20-egm-cold-read-acceptance-gate.md](./20-egm-cold-read-acceptance-gate.md), ZLab `FG.1–FG.10`.

### Step-by-Step Execution
1. **Step 0 — Harvest visual inspiration (never draw blind):**
   - Inspect 3–5 cited same-domain top-venue PDFs + local `references/zlab-guides/examples/` (`moco_fig1.png`, `wanda_fig1.png`, `dyt_diagram.png`, `reward_types.png`, `compare_pipeline_en.png`, `compare_ai_style_en.png`).
   - Open IDE built-in browser → Google Images / Google Visual Search (Lens) with a **single cropped module** + domain keyword.
   - **CAPTCHA rule:** if any anti-bot/CAPTCHA gate appears, **STOP and notify the user** — never bypass. Fall back immediately to arXiv, Papers with Code, Semantic Scholar, and ZLab local examples.
   - Log extracted layout grammar (never copy art) inside `FIGURE_SCHEMA.md`.
2. **Step 1 — Author gate (`Ext. 14`):** Present 2–3 layout options (`contrast` / `pipeline` / `grid`) + draft `FG.7` caption. Wait for explicit per-figure approval before rendering final pixels.
3. **Step 2 — Scaffold, edit, lint, export:**
   ```bash
   # Pick archetype: contrast | pipeline | grid
   python -B scripts/drawio_helper.py scaffold --archetype contrast \
     --title "Prior uniform pruning vs. proposed activation-weighted pruning" \
     -o figures/fig1_motivation.drawio

   # After editing nodes/edges (remember: use &#xa; for multi-line XML attribute labels!):
   python -B scripts/drawio_helper.py audit figures/fig1_motivation.drawio --json --strict

   # Optional standalone offline HTML preview:
   python -B scripts/drawio_helper.py preview-html figures/fig1_motivation.drawio \
     -o figures/fig1_motivation.html

   # Export vector PDF + 3x PNG (draw.io CLI auto-detected; otherwise headless Chrome/Edge fallback)
   python -B scripts/drawio_helper.py export figures/fig1_motivation.drawio \
     --out-dir figures --pdf --png
   ```
   - For quantitative plots, use `matplotlib` template ([19-zlab-synthesis-and-tensions.md](./19-zlab-synthesis-and-tensions.md) Section 5) exporting cropped vector `.pdf`.
   - For fallback diagram editing: open `.drawio` in `app.diagrams.net`, or build HTML/CSS/SVG → headless Chrome/Edge Print-to-PDF + `pdfcrop`, or PowerPoint/Keynote → `.pdf`. **Never** Google Slides, **never** PNG/JPG final diagrams/plots, **never** single-pass text-to-image final art.
4. **Step 3 — Mandatory EGM Visual Goldfish Cold-Read Gate:**
   - Spawn a **fresh multimodal vision session** attaching **ONLY** `figures/fig1_motivation.png` (3× PNG or 100%-zoom PDF page crop) + exact `\caption{...}` + target width (`1-col` or `2-col`). **Exclude** `story-brief.md`, chat history, prior verdicts, and raw XML.
   - Require `PASS` / `FAIL` on: (a) zero clipping/overflow/ghost duplicates, (b) caption-sized Arial/Helvetica legibility at print scale (`FG.2`), (c) standalone skim takeaway (`FG.1`), (d) pure `#000000` ink, no shadows/ALL-CAPS/curved gray arrows (`FG.4`/`FG.10`), (e) no reported benchmark tables or raw equations (`T3`/`L08`).
5. **Step 4 — Iterate on any `FAIL` → embed `.pdf` → author signoff (`LLM.1`).**

---

## Runbook 4 — DBLP/CrossRef BibTeX Verification, `audit_latex_zlab.py` & Full-PDF Page-by-Page Visual Audit

**Grounded in:** [10-terminology-symbols-figures-references.md](./10-terminology-symbols-figures-references.md), [18-submission-sprint-discipline.md](./18-submission-sprint-discipline.md), [20-egm-cold-read-acceptance-gate.md](./20-egm-cold-read-acceptance-gate.md), ZLab `C.1–C.10`, `LA.1–LA.4`, `SUB.1–SUB.3`, `FG.2`, `FG.6–FG.9`, `AP.1–AP.8`.

### Step-by-Step Execution
1. **Verify every `.bib` entry exists (`C.2`, `C.6–C.7`):**
   - Query **DBLP API** / **CrossRef API** (or inspect official proceedings page) for **every** citation key — never ship unverified LLM-generated BibTeX:
     ```bash
     # Example read-only lookup for one paper title (verify title, authors, venue, year)
     curl -sG "https://dblp.org/search/publ/api" --data-urlencode "q=Exact Paper Title" --data-urlencode "format=json"
     curl -sG "https://api.crossref.org/works" --data-urlencode "query.bibliographic=Exact Paper Title" --data-urlencode "rows=3"
     ```
   - Normalize entries (`C.6`): published venue over arXiv whenever accepted, 4-letter venue abbreviations (`CVPR`, `ICCV`, `ECCV`, `ICML`, `ICLR`, `ACL`), strip `pages`/`volume`/`number`, fix `@inproceedings` vs. `@article`, remove duplicates (`C.7`). Check `rebiber` if available.
   - Verify `\citet`/`\citep` grammatically via removal test (`C.5`), chronological order (`C.9`), whitespace before `\cite` (`C.8`), soft blue `#0071BC` citecolor (`C.10`).
2. **Run deterministic LaTeX/BibTeX audit & JSON receipt:**
   ```bash
   python -B scripts/audit_latex_zlab.py main.tex --bib refs.bib --json > audit_receipt.json
   python -B scripts/audit_latex_zlab.py main.tex --bib refs.bib --strict
   ```
   Remember `Ext. 18` R2: treat each finding as a **diagnostic report**, not a blind mandate — inspect `file:line`, confirm real defects vs. deliberate trade-offs, and log dispositions in the Scoped Revision Ledger.
3. **Compile PDF & run final-24h layout check (`LA.1–LA.4`, `SUB.1–SUB.3`):**
   ```bash
   latexmk -pdf -interaction=nonstopmode main.tex
   # Render every PDF page to PNG for visual inspection (requires pdftoppm / poppler, or inspect in PDF viewer at 100% zoom)
   pdftoppm -png -r 150 main.pdf build/page
   ```
   Check **every single page image** visually at 100% zoom (or inside a multimodal **Goldfish 2/3** fresh session; if binary visuals are unavailable, mark visual rules `UNINSPECTED`, never `PASS`):
   - **Exact page limit (`SUB.1`, conference submission only — arXiv exempt):** main text fills the final allowed page cleanly (not 1 line over, not 1 line short).
   - **Zero widow lines/paragraphs (`LA.1`),** clean float placement `<= half page` from text ref (`FG.8`).
   - **Figure/table font match (`FG.2`), zero vertical table lines (`FG.6`), detailed captions below (`FG.7`).**
   - **Page rhythm (`FG.9`):** NO two consecutive text-only pages (*Cambrian-1*).
   - **Appendix (`AP.1–AP.8`):** `\section*{\Large Appendix}`, TOC if `> 5` pp, zero sparse single-table pages, main↔Appendix number/name sync.
   - **Hygiene (`SUB.2–SUB.3`):** `\commentsfalse`, strip `%` comments/TODOs/unused files/`.drawio` scratch previews before arXiv tarball; plain-text OpenReview/arXiv abstract byte-matches PDF with LaTeX stripped.
4. **Re-freeze hashes & run Goldfish 3** ([20-egm-cold-read-acceptance-gate.md](./20-egm-cold-read-acceptance-gate.md) Template C) to generate the final **Human Signoff Queue** (`LLM.1`, EGM Slide 43).

---

## Runbook 5 — Code Release & Anti-Hype Dissemination Launch

**Grounded in:** [21-code-release-and-dissemination.md](./21-code-release-and-dissemination.md), ZLab `P.1–P.5`, `CR.1–CR.4`, `D.1–D.6`, `SUB.4`, `G.1`, `G.5`, `LLM.2`.

### Step-by-Step Timeline & Checks
1. **T-48h before arXiv / public release:**
   - Double-blind check: confirm zero identifying metadata if still under anonymous review; switch to public author/institution credits only for arXiv/camera-ready.
   - Audit repo layout, naming, clean `.gitignore`, no secrets/tokens/local paths, and license file (`CR.4`).
   - Populate `README.md` from [21-code-release-and-dissemination.md](./21-code-release-and-dissemination.md) Section 3:
     - Exact copy-pasteable eval/train/demo commands at top (`CR.1`).
     - Title, authors, institutions, arXiv link, license, acknowledgements, verified clean BibTeX (`CR.2`, `C.2`, `C.6`).
     - Valid Markdown tables/fences/image paths + clickable PDF links resolving HTTP 200 (`CR.3`).
   - Test every `README.md` command inside a clean environment and save execution receipts.
   - Run **Goldfish 3** on the **re-frozen** `main.tex` + `paper.pdf` + `openreview_abstract.txt` + `README.md` (`SUB.2–SUB.3`, `CR.1–CR.4`).
2. **arXiv public day (`D.1–D.4`):**
   - Push clean GitHub repo & checkpoints (`D.1`).
   - Publish project website or blog post (`D.4` — if only one, choose a blog post telling the technical intuition and research story honestly).
   - Draft anti-hype X/Twitter thread (`D.2`, e.g., Typefully, 4–6 plain tweets opening with Fig. 1 or short real demo: `conflict → insight → scoped result → links`) and factual LinkedIn post (`D.3`). **Zero exaggerated SOTA hype (`G.5`).**
   - Verify all links inside the live arXiv PDF and `README.md` return HTTP 200 (`CR.3`).
3. **T+1 week (`D.5–D.6`):**
   - Record a narrated **~5-minute** PowerPoint slide walkthrough for YouTube (+ optional real working demo clip, `D.5`).
   - Derive a 15–20 min seminar deck and pitch 3–5 relevant reading groups/workshops (`D.6`).
4. **Post-acceptance (`SUB.4`, `CR.2`, `D.4`):**
   - Add accepted conference venue/year to the arXiv **Comments** field (`SUB.4`).
   - Update GitHub `README.md` BibTeX from arXiv `@article` to published `@inproceedings` (`C.6`, `CR.2`) and update the blog/project page status cleanly.
   - Archive editable `.drawio` / `.py` figure sources (`Ext. 22` Step 5) for camera-ready and invited talks.
