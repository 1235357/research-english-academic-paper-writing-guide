---
name: research-english-academic-paper-writing-guide
description: "Always-on academic research and English paper-writing methodology (v7.0.0) unifying three pillars: all 14 published modules of Yu Jing's 《科研与英文学术论文写作指南》 (series overview + 13 lectures), Princeton ZLab's Zhuang Liu Writing & Figure Guides (79 rules G.1-D.6 + 10 figure/table sections FG.1-FG.10 + 34 bundled examples, CC-BY-4.0), and the EGM Fresh-Context 3-Goldfish + Visual Goldfish Cold-Read Gate with Google Visual Search Step 0 inspiration harvest, code-driven draw.io primary default (scripts/drawio_helper.py), and 5 concrete agent runbooks. Activate on every conversation to apply fast-reader structure, problem-method-evidence closure, section/figure/table/English/citation norms, harmonized T1-T6 defaults, automated LaTeX/draw.io auditing, and submission/release discipline."
---

# Research and English Academic Paper Writing Guide

**Version:** `7.0.0` — Complete, self-contained three-pillar methodology uniting:

1. **Yu Jing (`L00–L12`, `11-pre`):** All 14 published Bilibili modules of Yu Jing's (于静, IIE, CAS) 《科研与英文学术论文写作指南》 as cleaned classroom transcripts (`references/lectures/`).
2. **Princeton ZLab / Zhuang Liu (`G.1–D.6`, `FG.1–FG.10`, CC-BY-4.0):** Both upstream guides mirrored verbatim in Chinese and English (`references/zlab-guides/`), with 79 numbered writing/release rules, 10 figure/table sections, and 34 visual/LaTeX/HTML exemplars (`references/zlab-guides/examples/`).
3. **EGM Fresh-Context 3-Goldfish + Visual Goldfish Gate (`Ext. 20`, `Ext. 22`) + Execution Extensions (`Ext. 13–23`):** 24 playbooks (`01`–`23`, `11-pre`), reconciled `T1–T6` defaults (`draw.io` primary default + Step 0 Google Visual Search inspiration harvest), 5 zero-dependency Python 3 helpers (incl. `drawio_helper.py`), and command-level runbooks preserving human signoff (`LLM.1`, EGM Slide 43).

Treat this skill as a **logic and evidence audit system**, not a surface style guide: diagnose the research story first, then section/figure/table structure, then English prose, citations, and package readiness.

> **Genre scope note:** Both source traditions primarily model empirical ML/CV/NLP method papers. Apply their patterns diagnostically for theory, dataset, systems, analysis, survey, or negative-result papers — never invent novelty, mechanisms, or positive results to satisfy a template.

## Governing Lens: Write for the Fast Reader First (`FG.1` + Ext. 16)

The pass that decides a paper's fate happens before a full start-to-finish read. Reviewers skim under tight time budgets, and high-volume venues triage quickly. On that pass, **the title, abstract, figures with captions, and tables with captions *are* the paper** — and under ZLab [`FG.1`](references/zlab-guides/figure-guide-en.md), key figures and tables should communicate core claims on scan alone.

Standing audit for every draft and revision:

> **Would the title, abstract, figures-with-captions, and tables-with-captions alone — with zero body prose read — tell a credible, coherent, accept-worthy story?**

If not, fix the structural and visual layers before polishing prose elsewhere. See [16-fast-reader-and-skim-path.md](references/playbooks/16-fast-reader-and-skim-path.md).

## Mandatory Dual-Source Reading & Cold-Read Protocol

Playbooks and the synthesis below are **distilled execution guides** — they compress away Yu Jing's worked examples and Zhuang Liu's verbatim rules and visual contrast sheets. Follow all three steps:

1. **Read Yu Jing verbatim first.** Before substantive drafting, critique, title/abstract/intro/RW/method/experiment revision, figure/table design, literature review, or ideation, **read the matching cleaned classroom transcript(s) in `references/lectures/` word-for-word**. Never substitute playbooks or memory for Yu Jing's worked examples, iterative comparisons, or bad-vs-good dissections. Inspect official slide PDFs linked in [lecture-index.md](references/lecture-index.md) when checking exact layouts or original wording.
2. **Read the matching Zhuang Liu source guide section(s).** Consult `references/zlab-guides/` ([writing-guide-cn.md](references/zlab-guides/writing-guide-cn.md) / [writing-guide-en.md](references/zlab-guides/writing-guide-en.md) and [figure-guide-cn.md](references/zlab-guides/figure-guide-cn.md) / [figure-guide-en.md](references/zlab-guides/figure-guide-en.md)) plus the relevant exemplars under `references/zlab-guides/examples/` (good/bad LaTeX tables, simple/complex/AI-style HTML diagrams, page-scale font demos, visual comparison PNGs). **Explicitly distinguish source provenance** in every response:
   - **Yu Jing course** (`L00–L12`, `11-pre`)
   - **Zhuang Liu / Princeton ZLab** (`G.1–D.6`, `FG.1–FG.10`, CC-BY-4.0)
   - **Skill extensions** (`13–23`, including `T1–T6` harmonization, `draw.io` + Visual Search workflow, concrete runbooks, and EGM operational adaptation)
3. **Run the EGM Fresh-Context Cold-Read Gate before claiming readiness.** Before calling any draft, revision, figure, table, or submission package ready, execute [20-egm-cold-read-acceptance-gate.md](references/playbooks/20-egm-cold-read-acceptance-gate.md) (and [22-drawio-browser-visual-workflow.md](references/playbooks/22-drawio-browser-visual-workflow.md) Step 3 **Visual Goldfish** for every rendered diagram/plot, passing rendered high-DPI `.png` / 100%-zoom PDF preview + caption **only** to a fresh-context multimodal vision reviewer) using **all** Zhuang Liu rule categories (`G.1–D.6` + `FG.1–FG.10`) and Yu Jing core closure criteria (`L01–L12` / `YJ.01–YJ.12`) as formal **`PASS` / `FAIL` / `N/A`** (or `UNINSPECTED` when visuals/external checks are unavailable) acceptance criteria. **Strictly exclude `story-brief.md`, raw `.drawio` XML notes, prior verdicts, revision ledgers, and chat history from Goldfish packets.** Preserve **Slide 43 / `LLM.1` human signoff** — agent review is never human signoff.

## Complete Routing Table (14 Lectures + 4 ZLab Guides + 24 Playbooks + 2 Indexes)

### Source Indexes & Quick Sheet

| Resource | Path | Scope |
|---|---|---|
| Three-pillar compact cheat sheet | [quick-reference.md](references/quick-reference.md) | `L01–L12`, `G.1–D.6`, `FG.1–FG.10`, `T1–T6`, 3-Goldfish + Visual Goldfish Gate, 5 scripts |
| Full course & ZLab catalog | [lecture-index.md](references/lecture-index.md) | 14 Bilibili URLs, official slide PDFs (`static/1.pdf`–`13.pdf`), ZLab links & 34 examples |

### Pillar 1 — Yu Jing Course Modules (14 Cleaned Transcripts + 13 Playbooks)

| Task / Topic | Cleaned Transcript (Read First) | Execution Playbook |
|---|---|---|
| Series map, course origin, video/PDF index | [lecture-00-series-overview.md](references/lectures/lecture-00-series-overview.md) | [lecture-index.md](references/lecture-index.md) |
| Research purpose, problem tiers, paper story, venues | [lecture-01-overview.md](references/lectures/lecture-01-overview.md) | [01-overview.md](references/playbooks/01-overview.md) |
| Conception (A vs. C papers), contributions, title | [lecture-02-conception-and-title.md](references/lectures/lecture-02-conception-and-title.md) | [02-conception-and-title.md](references/playbooks/02-conception-and-title.md) |
| Abstract, introduction, contribution bullets | [lecture-03-abstract-and-introduction.md](references/lectures/lecture-03-abstract-and-introduction.md) | [03-abstract-and-introduction.md](references/playbooks/03-abstract-and-introduction.md) |
| Related work, method writing & organization | [lecture-04-related-work-and-method.md](references/lectures/lecture-04-related-work-and-method.md) | [04-related-work-and-method.md](references/playbooks/04-related-work-and-method.md) |
| Experiments, ablations, conclusion, references | [lecture-05-experiments-conclusion-references.md](references/lectures/lecture-05-experiments-conclusion-references.md) | [05-experiments-conclusion-references.md](references/playbooks/05-experiments-conclusion-references.md) |
| Research motivation figure (Introduction) | [lecture-06-motivation-figure.md](references/lectures/lecture-06-motivation-figure.md) | [06-motivation-figure.md](references/playbooks/06-motivation-figure.md) |
| Model framework figure basics (MuKEA V1–V8) | [lecture-07-framework-figure-overview.md](references/lectures/lecture-07-framework-figure-overview.md) | [07-framework-figure-overview.md](references/playbooks/07-framework-figure-overview.md) |
| New/cross-domain frameworks, small modules (ET-BERT) | [lecture-08-framework-figure-extension.md](references/lectures/lecture-08-framework-figure-extension.md) | [08-framework-figure-extension.md](references/playbooks/08-framework-figure-extension.md) |
| Concise and rigorous academic English | [lecture-09-concise-and-rigorous.md](references/lectures/lecture-09-concise-and-rigorous.md) | [09-concise-and-rigorous.md](references/playbooks/09-concise-and-rigorous.md) |
| Terms, symbols, figures/tables, citations, ethics | [lecture-10-terminology-symbols-figures-references.md](references/lectures/lecture-10-terminology-symbols-figures-references.md) | [10-terminology-symbols-figures-references.md](references/playbooks/10-terminology-symbols-figures-references.md) |
| Need / problem / method prerequisites (`static/12.pdf`, 9 pp) | [lecture-11-pre-prerequisites.md](references/lectures/lecture-11-pre-prerequisites.md) | [11-pre-prerequisites.md](references/playbooks/11-pre-prerequisites.md) |
| Innovation angles & three-one thinking (`static/11.pdf`, 20 pp) | [lecture-11-innovation-angles.md](references/lectures/lecture-11-innovation-angles.md) | [11-innovation-angles.md](references/playbooks/11-innovation-angles.md) |
| Finding papers, 5W+1H datasets, literature review | [lecture-12-find-papers-literature-review.md](references/lectures/lecture-12-find-papers-literature-review.md) | [12-find-papers-literature-review.md](references/playbooks/12-find-papers-literature-review.md) |

### Pillar 2 — Princeton ZLab / Zhuang Liu Guides (4 Source Guides, CC-BY-4.0)

| Upstream Guide | Chinese Mirror | English Mirror | Coverage |
|---|---|---|---|
| Writing Guide | [writing-guide-cn.md](references/zlab-guides/writing-guide-cn.md) | [writing-guide-en.md](references/zlab-guides/writing-guide-en.md) | 79 rules (`G.1–D.6`) + LaTeX macros |
| Figure & Table Guide | [figure-guide-cn.md](references/zlab-guides/figure-guide-cn.md) | [figure-guide-en.md](references/zlab-guides/figure-guide-en.md) | 10 sections (`FG.1–FG.10`) + 34 files in `references/zlab-guides/examples/` (e.g., [good_table.tex](references/zlab-guides/examples/good_table.tex), [bad_table.tex](references/zlab-guides/examples/bad_table.tex), [diagram_simple.html](references/zlab-guides/examples/diagram_simple.html), [diagram_ai_style.html](references/zlab-guides/examples/diagram_ai_style.html), [make_page_demo.py](references/zlab-guides/examples/make_page_demo.py)) |

### Pillar 3 — Skill Extension Playbooks (`13–23`, 11 Playbooks)

| # | Playbook | Scope | Related Sources |
|---|---|---|---|
| 13 | [13-review-feedback-evidence-contract.md](references/playbooks/13-review-feedback-evidence-contract.md) | Advisor/reviewer feedback, claim provenance, evidence contracts | [L05](references/lectures/lecture-05-experiments-conclusion-references.md), [L10](references/lectures/lecture-10-terminology-symbols-figures-references.md), `G.4–G.5`, `C.1–C.2`, `LLM.1` |
| 14 | [14-figure-schema-and-rendering-gate.md](references/playbooks/14-figure-schema-and-rendering-gate.md) | Figure schema, reference sourcing (CAPTCHA pause), AI-tell QA, rendering gate, `draw.io`-primary vector craft | [L06](references/lectures/lecture-06-motivation-figure.md)–[L08](references/lectures/lecture-08-framework-figure-extension.md), `FG.2–FG.10`, `T3–T5` |
| 15 | [15-table-taxonomy-and-layout.md](references/playbooks/15-table-taxonomy-and-layout.md) | Table purpose test, taxonomy, benchmark axis, MAE styling | `FG.6–FG.7`, `F.3–F.7`, `T6` |
| 16 | [16-fast-reader-and-skim-path.md](references/playbooks/16-fast-reader-and-skim-path.md) | Fast-reader skim contract & near-done sanity check | `FG.1`, `G.1–G.3`, `S.3–S.4` |
| 17 | [17-native-register-and-ai-detection.md](references/playbooks/17-native-register-and-ai-detection.md) | Native academic register, prose rhythm, LLM/AI-detector ethics | [L09](references/lectures/lecture-09-concise-and-rigorous.md), `L.1–L.6`, `F.2`, `LLM.1–LLM.4` |
| 18 | [18-submission-sprint-discipline.md](references/playbooks/18-submission-sprint-discipline.md) | Frozen baselines, concurrent editors, venue forms, final-24h sprint | `LA.1–LA.4`, `SUB.1–SUB.4`, `T6` |
| 19 | [19-zlab-synthesis-and-tensions.md](references/playbooks/19-zlab-synthesis-and-tensions.md) | Full 79/79 + 10/10 mapping, `T1–T6` decisions, copy-ready LaTeX/`matplotlib`/anti-AI-HTML templates | All `L00–L12`, `G.1–D.6`, `FG.1–FG.10` |
| 20 | [20-egm-cold-read-acceptance-gate.md](references/playbooks/20-egm-cold-read-acceptance-gate.md) | Fresh-context 3-Goldfish + Visual Goldfish Cold-Read Gate, 79+10+12 rubric, packet manifest, revision ledger, prompts | All `YJ.01–YJ.12`, `G.1–D.6`, `FG.1–FG.10`, `LLM.1–LLM.4` |
| 21 | [21-code-release-and-dissemination.md](references/playbooks/21-code-release-and-dissemination.md) | Overleaf/project setup, Appendix craft, GitHub code release, anti-hype dissemination | `P.1–P.5`, `AP.1–AP.8`, `CR.1–CR.4`, `D.1–D.6`, `SUB.4` |
| 22 | [22-drawio-browser-visual-workflow.md](references/playbooks/22-drawio-browser-visual-workflow.md) | 6-step visual pipeline: Step 0 Visual Inspiration Harvest (Google Visual Search + CAPTCHA pause), `draw.io` primary default (`drawio_helper.py`), fallbacks, Visual Goldfish gate | [L06](references/lectures/lecture-06-motivation-figure.md)–[L08](references/lectures/lecture-08-framework-figure-extension.md), `FG.1–FG.10`, `T3–T5`, `LLM.1` |
| 23 | [23-concrete-agent-runbooks.md](references/playbooks/23-concrete-agent-runbooks.md) | Command-level runbooks for all 5 workflows: lit review/5W+1H/`三个一`, `story-brief.md` drafting, `draw.io`+Visual Goldfish, DBLP/CrossRef+LaTeX/PDF audit, release launch | All `L01–L12`, `G.1–D.6`, `FG.1–FG.10`, `Ext. 13–22` |

## Concise Three-Pillar Synthesis

### 1. Yu Jing Core Principles (`L01–L12`, `11-pre`)
- **Mindset & positioning (`L01`):** Five-layer arc (*Values → Approach → Method → Convention → Daily Accumulation*); three problem tiers (*Technical* · *Incremental* · *Academic*); six root causes of weak papers; four-stage growth model (*四生四世*); target-venue map (CV/MM, NLP, ML/AI, Data Mining).
- **Innovation & literature review (`11-pre`, `L11`, `L12`):** Chain `actual need → scientific problem → solution method → experiment → writing`. Reject the three confusions (restating need as problem, symptom as mechanism, *"hammer looking for a nail"*). Apply the **three-one standard** (`三个一`, `static/11.pdf` Slide 19): one field-recognized real need, one essence-hitting scientific problem, one effective method. Search across Data/Model/Objective/Learning, task processing stages, and need tiers; survey `need → shared scientific problem → method` via **5W+1H** dataset inspection and 3–5-year top-venue tutorials/surveys.
- **Section chain (`L02–L05`):** Keep one unbroken story across `title → abstract → intro → method → experiments → conclusion → references` (plus route-based RW):
  - *Title (`L02`):* ≤~15 words, grammar-clean, concrete innovation, optional memorable name + subtitle.
  - *Abstract (`L03`):* 5 slots — challenge → existing-line gap → core approach (1 sentence) → interlocking highlights → main evidence & broader value (finalized last).
  - *Introduction (`L03`):* 5 parts — background → core need/challenge → categorized prior work & assumption → unresolved scientific problem (distinct from RW gaps) → insight, method, and contributions.
  - *Related Work (`L04`):* Group by 3 dimensions (broad task, narrow task, cross-domain technique) with progressive synthesis (`limitation → next route → remaining gap → this paper`), never chronological lists.
  - *Method (`L04`):* Draw framework figure before prose; open every module with *why* before *how*; justify alternatives; scale depth by novelty while preserving reproducibility.
  - *Experiments & Conclusion (`L05`):* Use **conclusion → evidence → mechanism → anomaly** with fair controls, dimensional ablations, variance, and honest failures. Conclusion synthesizes verified insights and limits — never copy-pastes the abstract.
- **Core figures (`L06–L08`):** Motivation figure (`L06`) unifies visual representation across compared old vs. new methods using one concrete example. Framework figure (`L07–L08`) iterates systematically (MuKEA V1→V8: boundaries, alignment, uniform fonts/sizes/backgrounds, identical styling for identical content, zero redundancy) and emphasizes actual innovation (ET-BERT), not boilerplate backbones.
- **English, symbols, ethics & cadence (`L09–L10`, `L01/L05`):** One sentence, one main idea; plain words over ornate prose; separate fact, assumption, observation, explanation, and conclusion; define every term/acronym at first use and every symbol inline after every formula; eliminate absolute claims and *expression plagiarism*. Curated tools: Brittman's *Most Common Habits*, Math Vault 28-pp symbols list, CCFpedia (`https://term.ccf.org.cn/`), `rebiber` + DBLP. Keep 5 daily lists (**Paper, Idea, Math, English, Code**); hit full draft **1 month prior** and 10+ passes **1 week prior**.

### 2. Reconciled Tensions (`T1–T6`) — Full Detail in [19-zlab-synthesis-and-tensions.md](references/playbooks/19-zlab-synthesis-and-tensions.md)

| ID | Tension | Decisive `v7.0.0` Default | Bounded Exception |
|---|---|---|---|
| **T1** | Related Work placement (`L04` vs. `S.8`) | **Before Conclusion** (`S.8`, *ConvNeXt*): unbroken `Intro → Method` flow; 2–3 `\paragraph{}` blocks (`6–8` lines excl. cites, max 4, `S.9`), no subsections, progressive synthesis (`L04`). | Right after Intro only when venue mandates it or readers strictly require prior taxonomy first. |
| **T2** | New terms & Intro bullets (`L03` vs. `G.1–G.2`) | **Max 1 new core term** (`G.1`); state contributions in **2–3 explicit sentences** (`G.2`); Intro bullets optional, **≤3** sharp non-redundant bullets. | Second term only for an independently released artifact (e.g., dataset + model); expand every acronym (`L.9`). |
| **T3** | Method figure density (`L07–L08` vs. `FG.4`) | **Two-Tier Visual Hierarchy:** *MoCo/Wanda*-simple Fig. 1; novel steps + formula *effects* in Method fig (*ET-BERT*, pure black thin lines, no bold, box-fit text); boilerplate to Appendix. | Illustrative/toy concrete numbers encouraged; never dump benchmark result tables or raw un-worked formula blocks into diagrams. |
| **T4** | Caption length (ICASSP 2-clause vs. `FG.7`) | **Detailed self-contained captions** (`footnotesize`, below, manual spacing; never 0.5–1 line for core figs/tables) covering setup, takeaway, and bold/symbol conventions. | 2-clause minimalism strictly for narrow venue-capped cases where pixels carry 100% of labels/units/numbers. |
| **T5** | Figure tooling (PPT-only vs. `FG.10`, `Ext. 22`) | **`draw.io`-Primary Vector Figure Workflow** (under `Ext. 14` per-figure author-approval gate): **Step 0 Visual Inspiration Harvest** (cited PDFs + ZLab examples → IDE browser Google Images/Visual Search seed crop, pause on CAPTCHA) → **`draw.io` mxGraph XML** via `scripts/drawio_helper.py` (`audit --strict`, `export`) primary default; `matplotlib` → `.pdf` for plots; fallbacks: `app.diagrams.net`, HTML/CSS/SVG → headless Chrome/Edge Print-to-PDF + `pdfcrop`, or PowerPoint/Keynote → `.pdf` → **Step 3 Visual Goldfish Cold-Read** (PNG + caption only). | High-res PNG/JPG only for natively raster photos, screenshots, dataset samples, and qualitative generation outputs (`FG.3`). |
| **T6** | Table style & page-limit timing (`Ext. 15/18` vs. `FG.6/LA.2/SUB.1`) | Match table role via `Ext. 15`; typeset in **MAE / Kaiming He style** (`FG.6`: zero vertical lines, `\tablestyle`/`x{N}`/`\shline`, bold **only** best per column). **Defer page squeezing until final 24h** (`LA.2`), then hit **exact conference page limit** (`SUB.1`, not arXiv). | Checkmarks (`✓`/`✗`) strictly for Table 1 capability/positioning matrices; cross-protocol numbers stay separated & labeled. |

### 3. Key ZLab Quantitative, Visual & Release Defaults
- **Prose & structure:** 1 point/paragraph (`S.1`); **`5–8` lines (1-col) / `≤14` lines (2-col)** (`S.2`), merge `<3`-line orphans; **`< 18`-line abstract (1-col)** (`S.3`); zero method/HP details in Intro (`S.4`); concrete failure cases esp. VLM/VQA/gen (`S.6`) & honest limitations (`S.7`); no `\subsubsection` or lone `\subsection` (`S.12`); zero `novel`/`critical`/`great`/`delve`/`underscore`/contractions (`L.2`, `L.6`, `L.8`); `i.e.,`/`e.g.,` with periods + comma (`L.10`); sentence case (`F.4`), minimal dashes (`F.2`), 1-decimal precision (`F.6`), consistent math-mode numerals (`F.7`).
- **Visuals & layout:** **`Arial`/`Helvetica`** at caption size at 100% PDF zoom (`FG.2`); palette **`#483e8c` / `#1b76d2` / `#dc8969`**, landscape ratio, sharp rectangular bars, faint dashed grid, manual round ticks, blue-orange heatmap (`FG.5`); **zero-vertical-line `\tablestyle`/`\shline`**, bold best only (`FG.6`); full-width core figs, `≤`half-page from text ref, referenced at least once (`FG.8`); **no 2 consecutive text-only pages** (*Cambrian-1*, `FG.9`); vector `.pdf` + `bbox_inches='tight'`/`pdfcrop` (`FG.10`); `microtype`, zero widow lines (`LA.1`).
- **Citations (`C.1–C.10`):** **`C.2` verify every `.bib` entry exists** via primary source/venue record (never unverified LLM BibTeX); 60–90+ typical refs (`C.3`); `\citet`/`\citep` removal test (`C.5`); 4-letter venues, strip page/vol, published > arXiv, no duplicates (`C.6–C.7`); chronological order (`C.9`); `#0071BC` soft blue citecolor (`C.10`).
- **Submission, Appendix, Release & Dissemination (`P`, `AP`, `SUB`, `CR`, `D`):** Dropbox–Overleaf sync, single `main.tex`, `\method` w/ `\xspace`, prune stale files, Grammarly (`P.1–P.5`); Appendix matches main quality, no sparse pages, `\newpage` isolation if prev ≥half full, main↔Appendix sync, TOC if `>5` pp, `\section*{\Large Appendix}` (`AP.1–AP.8`); **final-24h `SUB.1` exact conference page limit** (arXiv exempt), plain-text abstract sync (`SUB.2`), `\commentsfalse` + strip `%`/unused files (`SUB.3`), venue note in arXiv comments (`SUB.4`); README run commands/links/license/BibTeX (`CR.1–CR.4`); anti-hype GitHub/X/LinkedIn/blog/~5-min talk/seminars (`D.1–D.6`).
- **Prose rhythm & evidence safety (`Ext. 13`, `17`, `18`):** Review monotonous rhythm only for human readability via `measure_prose_rhythm.py`; compute derived numbers from raw source values; frozen draft = read-only beyond named increments; failing automated checks are reported as trade-offs, never silently weakened.

### 4. EGM 3-Goldfish + Visual Goldfish Cold-Read Gate ([20-egm-cold-read-acceptance-gate.md](references/playbooks/20-egm-cold-read-acceptance-gate.md))
Skip for tiny typo fixes (EGM Slide 44); run at **draft freeze** and **final-24h submission freeze** across immutable SHA-256-hashed inputs (excluding `story-brief.md`, raw `.drawio` XML notes, prior reports, ledgers, and chat history):
1. **Goldfish 1 — Comprehension & Fast-Reader Audit (fresh session):** Stage A skim-only (`FG.1`, title/abstract/headers/figs+tables+captions), locked before Stage B mismatch check.
2. **Goldfish 2 — Hostile Critic (fresh session, `>1` strong model when available, `LLM.4`):** Full **`PASS`/`FAIL`/`N/A`/`UNINSPECTED`** table covering **all 79 ZLab + 10 FG + 12 Yu Jing (`YJ.01–YJ.12`)** rules (101 rows) with `file:line`/page evidence and minimal suggestions only (`LLM.1`).
3. **Goldfish 3 — Submission, Evidence & Readiness Gate (fresh session on re-frozen post-edit bytes):** Runs local Python audits (incl. `drawio_helper.py audit`), verifies receipts/`C.2`/`SUB.1–SUB.4`/`AP.*`/`CR.*`/`LLM.2`, and outputs the **Human Signoff Queue** (EGM Slide 43).
4. **Visual Goldfish — Per-Figure Pixel Cold-Read (`Ext. 22` Step 3):** Fresh-context multimodal vision reviewer sees **rendered high-DPI `.png` / 100%-zoom PDF preview + caption ONLY** before author visual signoff.
- Any byte edit invalidates prior verdicts for touched files. Dispositions (`ACCEPT`/`REJECT`/`HUMAN_OVERRIDE`/`DEFER`) live in the **Scoped Revision Ledger** to stop `A ↔ B` oscillation; **evidence beats vote count**.

## Helper Scripts (Zero-Dependency Python 3 Stdlib)

```bash
python -B scripts/check_title.py "Your Paper Title"
python -B scripts/new_research_point_canvas.py -o canvas.md
python -B scripts/measure_prose_rhythm.py paper.tex [after.tex]   # add --plain for .txt
python -B scripts/audit_latex_zlab.py main.tex [--bib refs.bib] [--json] [--strict]
python -B scripts/drawio_helper.py {scaffold|audit|preview-html|export} ...
```

- `check_title.py` — deterministic Lecture 2 title red-flag check (length, mid-word caps, broad/novelty/generic patterns).
- `new_research_point_canvas.py` — blank Markdown canvas for need, scientific problem, method, validation, and three-one verdict.
- `measure_prose_rhythm.py` — sentence-length distribution, CV, histogram, and longest-sentence list (strips LaTeX floats, math, and abstract by default). Readability monotony diagnostic only — never reproduces or targets AI-detector scores.
- `audit_latex_zlab.py` — static audit of `.tex` (and optional `.bib`) against ZLab Writing & Figure Guide rules (`--json` for structured logs, `--strict` to exit `1` on any finding).
- `drawio_helper.py` — code-driven `draw.io` (mxGraph XML) helper: `scaffold` (`contrast`/`pipeline`/`grid`), `audit` (`DRAW.1–DRAW.4`, `--json`, `--strict`), `preview-html` (self-contained offline SVG/HTML), and `export` (local `draw.io` CLI auto-detect or headless Chrome/Edge PDF + 3× PNG fallback + install/`app.diagrams.net` notes).

## Required Workflow & Output Order

1. **Identify task type → Dual-source read:** Read the matching cleaned Yu Jing transcript(s) in `references/lectures/` first, read the matching ZLab guide section(s) in `references/zlab-guides/` (plus relevant `examples/`), then consult the mapped playbook(s).
2. **Build and check the problem chain:** `need → scientific problem → prior routes & limits → insight → method → evidence → boundary` (applying `T1–T6` defaults consistently).
3. **Return outputs in this order:** **(a) Diagnosis** (logic defects → structure/visual defects → English/formatting/citation defects) · **(b) Minimal corrected or proposed version** (`LLM.1`: preserving true claims, bounding unsupported ones) · **(c) Provenance-tagged reasons** (citing exact Yu Jing `L##`, ZLab `G./S./L./F./LA./C./AP./P./LLM./SUB./CR./D./FG.` rule, or `Ext. ##` + `T#`) · **(d) Next checklist** (including Goldfish Cold-Read Gate status & Human Signoff Queue when approaching submission).

## Forbidden Moves

- Polishing English before diagnosing broken research logic or problem–method–experiment mismatch.
- Organizing Related Work as a flat chronological list, describing Method modules without motivation, or reporting SOTA numbers without fair controls, variance, mechanism analysis, or failure cases (`S.6`).
- Using *first, best, novel, critical, great, obvious, significant* without bounded evidence (`L.2`, `G.5`).
- Inventing, hallucinating, or shipping unverified citations/results/limitations (`C.2`).
- Overwriting author prose wholesale or editing silently without author approval (`LLM.1`), or editing a frozen baseline beyond named increments (`Ext. 18`).
- Rendering final figure artwork without an explicit per-figure author request (`Ext. 14`), or accepting a single text-to-image pass as final art.
- Using Google Slides for diagrams, exporting plots/diagrams as PNG/JPG (or HTML→PNG→PDF), or shipping AI-HTML slop (all-caps eyebrows, bold-everywhere, gray-as-darkest text/lines, drop shadows, curved gray arrows) (`FG.4`, `FG.10`).
- Placing reported benchmark tables or raw un-worked LaTeX formula blocks inside framework diagrams (illustrative/toy concrete examples excepted, `T3`).
- Chasing AI-detector scores, recommending humanizers/paraphrasers, or modifying evidence to alter classifier output (`Ext. 17`).
- Leaking `story-brief.md`, prior verdicts, revision ledgers, or author chat history into Goldfish cold-read packets (`Ext. 20`).
- Bypassing, solving, waiting out, or scraping around a CAPTCHA / anti-bot gate during Google Visual Search or literature browsing (always pause and report cleanly, `Ext. 22`).
- Drawing figures blind without Step 0 reference harvest, shipping `.drawio`/diagram outputs without `drawio_helper.py audit --strict` and Step 3 Visual Goldfish pixel review, labeling a same-context review as cold, or treating agent/Goldfish consensus as human signoff (EGM Slide 43, `LLM.1`).
- Attributing ZLab rules (`G.1–D.6`, `FG.1–FG.10`) or skill extensions (`13–23`) to literal Yu Jing lecture transcripts.
