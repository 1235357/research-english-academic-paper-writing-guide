# Quick Reference (v7.0.0): Three-Pillar Cheat Sheet

Compact index unifying **Yu Jing's 14-module methodology (overview + 12 numbered lectures + 11-pre)**, **Zhuang Liu Lab's Writing & Figure Guides (`T1–T6` harmonized)**, and the **EGM 3-Goldfish + Visual Goldfish Cold-Read Gate + 5 Python helper scripts**. For full workflows use [playbooks/](./playbooks/), [lectures/](./lectures/), and [zlab-guides/](./zlab-guides/).

> Genre scope: these patterns primarily model empirical ML method papers. Adapt diagnostically to theory, dataset, systems, analysis, or negative-result papers without inventing novelty, methods, or positive outcomes.

---

## Pillar 1 — Yu Jing Core Chain (`L01–L12`)

### 1.1 Three concepts & problem chain
- **Actual need (需求)**: real task demand (accurate, fast, robust, interpretable, safe).
- **Scientific problem (科学问题)**: mechanism-level bottleneck behind the need (never just "improve accuracy").
- **Solution method (方法)**: technical path designed specifically for that problem.

9-step chain before drafting or revising:
1. Broad field/task background → 2. Actual need → 3. Scientific problem behind it → 4. Existing work routes → 5. Why they fail → 6. Key insight → 7. Method implementing the insight → 8. Experiments verifying claims → 9. Boundary or limitation.

- **A-level paper**: essential problem; method mirrors problem; every component justified and tested; Title/Abstract/Intro/Method/Experiments tell one story.
- **C-level pattern to reject**: "everyone studies it → step1/step2/step3 → SOTA".

### 1.2 Section & visual essentials (`L02–L12`)
- **Title (`L02`)**: problem + key innovation; concise (≈15 words or fewer); memorable name + subtitle optional; no unverified novelty claims.
- **Abstract (`L03`, five slots)**: task challenge → existing limitation → core insight/method → logical technical highlights → main evidence + broader value. Expansion of Title, compression of Intro. (See `[ZLab: S.3]` < 18 lines single-col.)
- **Introduction (`L03`, five parts)**: background → need/challenge → prior work & assumption → unresolved problem → insight, method, contributions. (See **T2** below.)
- **Related Work (`L04`)**: group by task/problem/method routes (shared idea → solved → gap → our difference); never an author-by-author list. (See **T1** below.)
- **Method (`L04`)**: problem formulation → overview → motivated modules (why needed, I/O, operation, connection, rationale vs. alternatives); allocate space by novelty; prose structure mirrors the framework figure.
- **Experiments (`L05`)**: match evidence to contribution; conclusion → factual support → mechanism/explanation → exception/boundary; group ablations by design dimension; separate observations, candidate explanations, and tested mechanisms; report uncertainty and failures.
- **Conclusion (`L05`)**: restate problem and verified findings, add insight beyond Abstract (`[ZLab: S.10]`), state limitations neutrally, note future work.
- **Academic English & ethics (`L09–L10`)**: one sentence one core meaning; define terms/symbols on first use (one symbol per concept); drop unsupported absolutes/colloquialisms/subjective praise; no fabrication, cherry-picking, or expression plagiarism.
- **Two core figures (`L06–L08`)**: motivation figure (Intro: context → assumption → contradiction → insight) and framework figure (Method: I/O → modules → flow → innovation, figure before text, show formula *effect* on real data).
- **Innovation & literature review (`L11–L12`)**: innovate on data, model, objective, or learning; run 3-stage reading (surveys/5W1H → fast map → deep line-by-line gap extraction); keep Paper/Idea/Math/English/Code lists.
- **Revision rhythm**: project start (slides) → reliable results (framework) → 1 month out (full draft) → 1 week out (10+ passes) → deadline (best reachable version).

---

## Pillar 2 — Zhuang Liu ZLab Rule IDs & 6 Tension Defaults

Full harmonized synthesis: [19-zlab-synthesis-and-tensions.md](./playbooks/19-zlab-synthesis-and-tensions.md). Primary sources (Chinese): [writing-guide-cn.md](./zlab-guides/writing-guide-cn.md) and [figure-guide-cn.md](./zlab-guides/figure-guide-cn.md).

### 2.1 Writing & Release Guide IDs
| Family | Key rules at a glance | Playbook |
|---|---|---|
| **G.1–G.5** | Reader-first & max 1 coined term (`G.1`); explicit 2–3 sentence contribution (`G.2`); conflict-driven story, e.g. *ConvNeXt*/*DyT*/*Rethinking Pruning* (`G.3`); majority experiments prove core claims (`G.4`); no overclaiming (`G.5`). | [03](./playbooks/03-abstract-and-introduction.md), [05](./playbooks/05-experiments-conclusion-references.md) |
| **S.1–S.12** | 1-point paragraphs (`S.1`); 5–8 lines 1-col / ≤14 lines 2-col, merge <3 (`S.2`); Abstract < 18 lines 1-col (`S.3`); no method/HP details in Intro (`S.4`); detail matches core novelty (`S.5`); failure cases esp. VLM/VQA/gen (`S.6`); explicit limitations (`S.7`); RW before Conclusion default (`S.8`); RW 2–4 `\paragraph{}` blocks, 6–8 lines, no subsections (`S.9`); `Conclusion and Discussion` beyond Abstract (`S.10`); concrete/question Method titles (`S.11`); no `\subsubsection` or lone `\subsection` (`S.12`). | [03](./playbooks/03-abstract-and-introduction.md), [04](./playbooks/04-related-work-and-method.md), [05](./playbooks/05-experiments-conclusion-references.md) |
| **L.1–L.10** | Cut filler (`L.1`); avoid `novel`/`critical`/`great` (`L.2`); zero grammar/typos incl. captions (`L.3`); mix lengths, limit `which`/`that`/`and`/`-ing` (`L.4`); cite or drop `commonly assumed` (`L.5`); avoid `delve`/`underscore` (`L.6`); consistent present tense per section (`L.7`); no contractions (`L.8`); expand acronyms at first use (`L.9`); `i.e.,`/`e.g.,` periods + comma (`L.10`). | [09](./playbooks/09-concise-and-rigorous.md), [17](./playbooks/17-native-register-and-ai-detection.md) |
| **F.1–F.7** | Global consistency (`F.1`); few em-dashes, delete AI dashes (`F.2`); sparing bold (`F.3`); sentence case after `:`/`—`/lists, headers, figure labels (`F.4`); MAE `\paragraph` macro (`F.5`); 1-decimal precision `81.2%` (`F.6`); consistent math-mode numbers (`F.7`). | [10](./playbooks/10-terminology-symbols-figures-references.md), [17](./playbooks/17-native-register-and-ai-detection.md) |
| **LA.1–LA.4** | No widow lines/paragraphs + `microtype` (`LA.1`); defer page compression to final 24h (`LA.2`); place floats near prose (`LA.3`); manual spacing pass after auto-layout (`LA.4`). | [18](./playbooks/18-submission-sprint-discipline.md) |
| **C.1–C.10** | Relevance (`C.1`); verify every `.bib` really exists (`C.2`); 60–90+ typical refs (`C.3`); balanced density (`C.4`); `\citet`/`\citep` removal test (`C.5`); 4-letter venues, strip page/vol, `@inproceedings` vs `@article`, published > arXiv (`C.6`); no duplicates (`C.7`); space before cite (`C.8`); chronological order (`C.9`); `#0071BC` soft blue citecolor (`C.10`). | [10](./playbooks/10-terminology-symbols-figures-references.md) |
| **AP.1–AP.8** | Same standard as main (`AP.1`); no sparse single-table pages (`AP.2`); `\newpage` isolation if previous page ≥half full (`AP.3`); sync refs/numbers (`AP.4`); prose in every section (`AP.5`); merge 1–3 line stubs (`AP.6`); TOC if >5 pages (`AP.7`); `\section*{\Large Appendix}`, not "supplementary" (`AP.8`). | [21](./playbooks/21-code-release-and-dissemination.md) |
| **P.1–P.5** | Dropbox–Overleaf sync (`P.1`); single `main.tex` (`P.2`); `\method` macro with `\xspace` (`P.3`); delete stale files (`P.4`); Grammarly in browser (`P.5`). | [21](./playbooks/21-code-release-and-dissemination.md) |
| **LLM.1–LLM.4** | Suggest minimally, don't auto-overwrite (`LLM.1`); check venue LLM policy (`LLM.2`); audit full `.tex` + PDF (`LLM.3`); run multiple strong models in fresh sessions (`LLM.4`). | [17](./playbooks/17-native-register-and-ai-detection.md), [20](./playbooks/20-egm-cold-read-acceptance-gate.md) |
| **SUB.1–SUB.4** | Exact conference page limit, not arXiv (`SUB.1`); plain-text abstract sync, strip LaTeX (`SUB.2`); `\commentsfalse`, strip comments/unused files for arXiv (`SUB.3`); note venue in arXiv comments (`SUB.4`). | [18](./playbooks/18-submission-sprint-discipline.md) |
| **CR.1–CR.4** | Core run commands in README (`CR.1`); title/authors/links/license/bib (`CR.2`); clickable links & clean markdown (`CR.3`); agent-polish repo structure/README (`CR.4`). | [21](./playbooks/21-code-release-and-dissemination.md) |
| **D.1–D.6** | GitHub release (`D.1`); X/Twitter thread (`D.2`); LinkedIn (`D.3`); website/blog (`D.4`); ~5-min talk video (`D.5`); talks/seminars (`D.6`). | [21](./playbooks/21-code-release-and-dissemination.md) |

### 2.2 Figure & Table Guide IDs (`FG.1–FG.10`)
- **`FG.1`** General principle: scan key figs/tables alone (ideally without captions/prose) to grasp core claims.
- **`FG.2`** Font: Arial/Helvetica (no Times New Roman); ~caption size at 100% zoom in compiled PDF.
- **`FG.3`** Content: concrete examples, generation samples (vision gen), PyTorch/pseudocode for simple core algorithms (*Wanda*).
- **`FG.4`** Diagrams: *MoCo*/*Wanda* simplicity, pure black lines/arrows/borders, no bold, tight spacing, box-fit text, dark-bg or bg-blocks (*DyT*/*Vero*), closed multi-page boxes.
- **`FG.5`** Plots: `#483e8c`/`#1b76d2`/`#dc8969`, landscape, pure rectangular bars, faint dashed grid, manual clean ticks, blue-orange heatmap.
- **`FG.6`** Tables: zero vertical lines, MAE `\tablestyle{4pt}{1.1}` / `x{N}` / `\shline`, generous rows, bold ONLY best per column.
- **`FG.7`** Captions: detailed self-contained (never 0.5–1 line for core figs/tables), `footnotesize`, below unless venue overrides, manual spacing.
- **`FG.8`** Layout: full-width core fig, ≤half-page from text ref, referenced at least once, 2-up minor plots, centered gap, vertical alignment.
- **`FG.9`** Variety & rhythm: mix chart types, interleave figs/tables, avoid 2 consecutive text-only pages (*Cambrian-1*).
- **`FG.10`** Tools & export: vector PDF, `bbox_inches='tight'`/`pdfcrop`, HTML/CSS or Python → Chrome Print-to-PDF (avoid AI-HTML style, 3–4 layouts) or PowerPoint/Keynote → PDF; no Google Slides; Dropbox–Overleaf sync.

### 2.3 Six tension defaults (`T1–T6`)
| ID | Tension | v7.0.0 Default |
|---|---|---|
| **T1** | Related Work placement (`S.8` vs. Intro → RW → Method) | **Before Conclusion** by default (*ConvNeXt*); after Intro only when venue/prerequisites demand it; always keep route-based synthesis ([04](./playbooks/04-related-work-and-method.md)). |
| **T2** | Coined terms & contribution bullets (`G.1–G.2` vs. L03) | Ideally **≤1 new term**; state core contribution in **2–3 crisp sentences**; end-of-Intro bullets optional, **≤3** ([03](./playbooks/03-abstract-and-introduction.md)). |
| **T3** | Method figure density (*MuKEA* vs. *MoCo*/*Wanda* `FG.4`) | **Two-Tier Visual Hierarchy**: simple core idea in Fig. 1; novel steps only in Method fig (*ET-BERT* alignment); boilerplate pipeline in secondary fig or Appendix ([14](./playbooks/14-figure-schema-and-rendering-gate.md)). |
| **T4** | Caption length (ICASSP 2-clause vs. `FG.7`) | **Detailed self-contained caption** (`footnotesize`, below) is default; 2-clause minimalism is only the narrow venue-capped exception when pixels carry 100% of labels/numbers ([14](./playbooks/14-figure-schema-and-rendering-gate.md)). |
| **T5** | Figure tooling (PowerPoint-only vs. `FG.10`) | **`draw.io`-Primary Vector Figure Workflow** (author-approval gate intact, [22](./playbooks/22-drawio-browser-visual-workflow.md)): Step 0 Visual Inspiration Harvest (cited PDFs + ZLab examples + Google Visual Search/Lens, pause on CAPTCHA) → **`draw.io` mxGraph XML** via `drawio_helper.py` (`audit --strict`, `export`) primary default; `matplotlib` PDF for plots; `app.diagrams.net` / HTML-CSS-SVG → Chrome/Edge Print-to-PDF + `pdfcrop` / PowerPoint-Keynote fallbacks → **Visual Goldfish Cold-Read** (PNG + caption only); never Google Slides or final text-to-image. |
| **T6** | Table style & page-limit timing (`FG.6`, `LA.2`, `SUB.1`) | **MAE / Kaiming He tables** (no vertical lines, best-only bold); **defer page compression until final 24h**, then hit **exact conference page limit** (not arXiv) ([15](./playbooks/15-table-taxonomy-and-layout.md), [18](./playbooks/18-submission-sprint-discipline.md)). |

---

## Pillar 3 — EGM 3-Goldfish + Visual Goldfish Gate & 5 Python Helper Scripts

### 3.1 EGM 3-Goldfish Cold-Read Acceptance Gate (`[ZLab: LLM.3–LLM.4]`)
Run three independent **fresh-session** audits — strictly excluding `story-brief.md`, private rationale, chat history, and prior verdicts from all 3 packets — full protocol in [20-egm-cold-read-acceptance-gate.md](./playbooks/20-egm-cold-read-acceptance-gate.md):
1. **Goldfish 1 — Comprehension & Fast-Reader Cold Audit**: Stage A sees only title, abstract, figures+captions, tables+captions, and section headers (`[ZLab: FG.1]`, [16](./playbooks/16-fast-reader-and-skim-path.md)); locks blind restatement before Stage B sanity-checks prose mismatches.
2. **Goldfish 2 — Hostile Critic (Full Rubric Gate)**: reads exact frozen `main.tex`, `.bib`, and `paper.pdf` cold to emit a complete **Pass / Fail / N/A / UNINSPECTED** table across the **full 79 ZLab + 10 `FG` + 12 Yu Jing (`L01–L12`)** rubric with exact `file:line` / page citations.
3. **Goldfish 3 — Submission, Evidence & Readiness Gate**: run on **re-frozen bytes after author-approved edits**; audits CLI receipts, experiment logs (`Ext. 13`, `Ext. 18`), `C.2`, `SUB.1–SUB.4`, `CR.*`, venue CFP/LLM rules (`LLM.2`), and the **Human Signoff Queue** (`LLM.1`).

### 3.2 Five Python helper scripts
Run from the skill root with `python -B` (or pass full paths to your manuscript files):

```bash
# 1. Deterministic title check (length <=15 words, red flags, casing)
python -B scripts/check_title.py "Your Proposed Paper Title: A Concise Subtitle"

# 2. Descriptive prose-rhythm / monotony check (NOT a detector target)
python -B scripts/measure_prose_rhythm.py path/to/main.tex
python -B scripts/measure_prose_rhythm.py old.tex new.tex   # compare two drafts

# 3. Generate a blank research-point canvas (demand/problem/method/validation)
python -B scripts/new_research_point_canvas.py -o canvas.md

# 4. Automated ZLab LaTeX / BibTeX / layout static audit
python -B scripts/audit_latex_zlab.py path/to/main.tex --bib refs.bib

# 5. draw.io (mxGraph XML) scaffold, audit (DRAW.1-DRAW.4), preview-html, and export
python -B scripts/drawio_helper.py scaffold --archetype pipeline -o figures/fig2.drawio
python -B scripts/drawio_helper.py audit figures/fig2.drawio --json --strict
python -B scripts/drawio_helper.py preview-html figures/fig2.drawio -o figures/fig2.html
python -B scripts/drawio_helper.py export figures/fig2.drawio --out-dir figures --pdf --png
```

For executable 6-step visual workflows (Google Visual Search + `draw.io` + Visual Goldfish), open [22-drawio-browser-visual-workflow.md](./playbooks/22-drawio-browser-visual-workflow.md). For command-level end-to-end runbooks across all 5 workflows, open [23-concrete-agent-runbooks.md](./playbooks/23-concrete-agent-runbooks.md). For post-acceptance packaging, Appendix hygiene, code release, and dissemination, open [21-code-release-and-dissemination.md](./playbooks/21-code-release-and-dissemination.md).
