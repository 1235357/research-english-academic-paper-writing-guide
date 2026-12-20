---
name: research-english-academic-paper-writing-guide
description: "Always-on academic research and English paper-writing methodology (v5.0.0), grounded in all 14 published modules of Yu Jing's 《科研与英文学术论文写作指南》 (series overview + 13 lectures) plus 6 workflow extensions. Activate on every conversation to apply fast-reader structure, problem-method-evidence closure, section/figure/table/English norms, literature review, innovation auditing, reviewer-feedback integrity, and submission-sprint discipline."
---

# Research and English Academic Paper Writing Guide

**Version:** `5.0.0` — Complete, self-contained methodology built on all 14 published Bilibili modules of Yu Jing's (于静, IIE, CAS) 《科研与英文学术论文写作指南》 (series overview + 12 numbered lectures + `11-pre` bonus), paired with 19 execution playbooks (`01`–`12`, `11-pre`, and extensions `13`–`18`) and 3 stdlib Python helpers.

Treat this skill as a **logic audit system**, not a surface style guide: diagnose the research story first, then section/figure/table structure, then English prose.

> **Genre scope note:** Yu Jing's lectures primarily model empirical ML method papers. Apply their patterns diagnostically for theory, dataset, systems, analysis, survey, or negative-result papers — never invent novelty, mechanisms, or positive results to satisfy a template.

## Governing Lens: Write for the Fast Reader First

The pass that decides a paper's fate happens before a full start-to-finish read. New reviewers are explicitly trained to skim first, and high-volume venues enforce triage/desk-reject stages under tight time budgets. On that pass, **the title, abstract, figures with captions, and tables with captions *are* the paper**.

Standing audit for every draft and revision:

> **Would the title, abstract, figures-with-captions, and tables-with-captions alone — with zero body prose read — tell a credible, coherent, accept-worthy story?**

If not, fix the structural layer before polishing prose elsewhere. See [16-fast-reader-and-skim-path.md](references/playbooks/16-fast-reader-and-skim-path.md).

## Mandatory Classroom-Reading Protocol

The playbooks under `references/playbooks/` and the synthesis below are **distilled checklists only** — they compress away Yu Jing's full worked examples, iterative comparisons, analogies, and bad-vs-good paper dissections.

1. **Before substantive work** (paper drafting, critique, title/abstract/intro/related-work/method/experiment revision, figure or table design, literature review, or research-point ideation), **read the corresponding complete cleaned classroom transcript(s) in `references/lectures/` word-for-word**.
2. Start with [lecture-00-series-overview.md](references/lectures/lecture-00-series-overview.md) or [lecture-index.md](references/lecture-index.md) to orient across all 14 videos and official slide PDFs (`static/1.pdf`–`static/13.pdf`).
3. **Inspect official course slide PDFs** (linked in [lecture-index.md](references/lecture-index.md)) whenever checking exact slide layouts, visual diagrams, or original wording.
4. Ground every recommendation in Yu Jing's actual teaching, examples, and bad-vs-good comparisons — **and explicitly distinguish course-taught principles (`01`–`12`, `11-pre`) from skill extensions (`13`–`18`)** rather than attributing extensions to the lectures.
5. Never answer course-grounded questions from memory when the cleaned transcript is available on disk.

## Routing Table (14 Transcripts + 19 Playbooks)

| Task / Topic | Cleaned Classroom Transcript (Read First) | Execution Playbook |
|---|---|---|
| Series map, course origin, full video/PDF links | [lecture-00-series-overview.md](references/lectures/lecture-00-series-overview.md) | [lecture-index.md](references/lecture-index.md) |
| Research purpose, problem tiers, paper story, venues | [lecture-01-overview.md](references/lectures/lecture-01-overview.md) | [01-overview.md](references/playbooks/01-overview.md) |
| Conception (A vs. C papers), contributions, title | [lecture-02-conception-and-title.md](references/lectures/lecture-02-conception-and-title.md) | [02-conception-and-title.md](references/playbooks/02-conception-and-title.md) |
| Abstract, introduction, contribution bullets | [lecture-03-abstract-and-introduction.md](references/lectures/lecture-03-abstract-and-introduction.md) | [03-abstract-and-introduction.md](references/playbooks/03-abstract-and-introduction.md) |
| Related work, method writing & organization | [lecture-04-related-work-and-method.md](references/lectures/lecture-04-related-work-and-method.md) | [04-related-work-and-method.md](references/playbooks/04-related-work-and-method.md) |
| Experiments, ablations, conclusion, references | [lecture-05-experiments-conclusion-references.md](references/lectures/lecture-05-experiments-conclusion-references.md) | [05-experiments-conclusion-references.md](references/playbooks/05-experiments-conclusion-references.md) |
| Research motivation figure (Introduction) | [lecture-06-motivation-figure.md](references/lectures/lecture-06-motivation-figure.md) | [06-motivation-figure.md](references/playbooks/06-motivation-figure.md) |
| Model framework figure basics (MuKEA V1–V8) | [lecture-07-framework-figure-overview.md](references/lectures/lecture-07-framework-figure-overview.md) | [07-framework-figure-overview.md](references/playbooks/07-framework-figure-overview.md) |
| New/cross-domain frameworks, small components (ET-BERT) | [lecture-08-framework-figure-extension.md](references/lectures/lecture-08-framework-figure-extension.md) | [08-framework-figure-extension.md](references/playbooks/08-framework-figure-extension.md) |
| Concise and rigorous academic English | [lecture-09-concise-and-rigorous.md](references/lectures/lecture-09-concise-and-rigorous.md) | [09-concise-and-rigorous.md](references/playbooks/09-concise-and-rigorous.md) |
| Terms, symbols, figures/tables, citations, ethics | [lecture-10-terminology-symbols-figures-references.md](references/lectures/lecture-10-terminology-symbols-figures-references.md) | [10-terminology-symbols-figures-references.md](references/playbooks/10-terminology-symbols-figures-references.md) |
| Need / problem / method prerequisites (`static/12.pdf`, 9 pp) | [lecture-11-pre-prerequisites.md](references/lectures/lecture-11-pre-prerequisites.md) | [11-pre-prerequisites.md](references/playbooks/11-pre-prerequisites.md) |
| Innovation angles & three-one thinking (`static/11.pdf`, 20 pp) | [lecture-11-innovation-angles.md](references/lectures/lecture-11-innovation-angles.md) | [11-innovation-angles.md](references/playbooks/11-innovation-angles.md) |
| Finding papers, 5W+1H datasets, literature review | [lecture-12-find-papers-literature-review.md](references/lectures/lecture-12-find-papers-literature-review.md) | [12-find-papers-literature-review.md](references/playbooks/12-find-papers-literature-review.md) |
| Advisor/reviewer feedback, claim provenance, release audit *(ext.)* | [L05](references/lectures/lecture-05-experiments-conclusion-references.md), [L10](references/lectures/lecture-10-terminology-symbols-figures-references.md) | [13-review-feedback-evidence-contract.md](references/playbooks/13-review-feedback-evidence-contract.md) |
| Figure schema, reference sourcing, AI-tell QA, rendering gate *(ext.)* | [L06](references/lectures/lecture-06-motivation-figure.md)–[L08](references/lectures/lecture-08-framework-figure-extension.md) (design) | [14-figure-schema-and-rendering-gate.md](references/playbooks/14-figure-schema-and-rendering-gate.md) |
| Table taxonomy, benchmark axis, column/layout discipline *(ext.)* | Extension (no lecture) | [15-table-taxonomy-and-layout.md](references/playbooks/15-table-taxonomy-and-layout.md) |
| Fast-reader skim contract & near-done sanity check *(ext.)* | Extension (no lecture) | [16-fast-reader-and-skim-path.md](references/playbooks/16-fast-reader-and-skim-path.md) |
| Native register, prose rhythm, AI-detector ethics *(ext.)* | [L09](references/lectures/lecture-09-concise-and-rigorous.md) (companion) | [17-native-register-and-ai-detection.md](references/playbooks/17-native-register-and-ai-detection.md) |
| Frozen baselines, concurrent editors, venue forms, final sprint *(ext.)* | Extension (no lecture) | [18-submission-sprint-discipline.md](references/playbooks/18-submission-sprint-discipline.md) |

Compact cross-course checklist: [quick-reference.md](references/quick-reference.md).

## Core Course Synthesis (Distilled Rules)

### 1. Research Mindset & Positioning (Lecture 1)
- **Five-layer arc:** Values (why research / why this problem) → Approach (what to write) → Method (how to write/revise) → Convention (academic English norms) → Daily Accumulation (runs continuously).
- **Three problem tiers:** Technical (*unmarked trail*, solvable by combining known tools) · Incremental (*sightseeing*, minor tweaks on an existing benchmark) · Academic (*summiting Everest*, forging a path beyond the current knowledge boundary).
- **Six root causes of weak papers:** advisor/student expectation mismatch; writing for self instead of readers; failing to convey the true work; story overselling relative to evidence; procrastinating writing (30–40% of total effort); unguided self-revision making drafts worse.
- **Four-stage growth model (四生四世):** advisor-guided 1st paper → filtering unreliable ideas into a 2nd → discovering one's own generalizable problem for a 3rd → expanding horizons while mentoring juniors.
- **Target-venue map:** CV/MM (`CVPR, ICCV, ECCV, ACM MM, ICASSP, ICMR, ICME`; `TIP, IJCV, TMM, PR, TCSVT`) · NLP (`ACL, EMNLP, NAACL, COLING`; `TACL, TASLP`) · ML/AI (`NeurIPS, ICML, ICLR, IJCAI, AAAI`; `TPAMI, TNNLS`) · Data Mining (`SIGMOD, SIGKDD, VLDB, SIGIR`; `TKDE, VLDBJ`).

### 2. Innovation & Literature Review (Lectures 11-pre, 11, 12)
- **Chain (`11-pre`, `static/12.pdf`, 9 pp):** `actual need → scientific problem → solution method → experiment → writing`. Never equate a metric target ("improve accuracy") or technical gap with a scientific problem. Check the **three confusions**: restating the need as the problem, mistaking a technical symptom for a mechanism question, and *"holding a hammer looking for a nail"* (unverified transfer, fabricated need, or `A+B=C` stacking).
- **Three-one standard (Lecture 11, `static/11.pdf` Slide 19):** Before endorsing an idea, verify: **(1) one field-recognized real need**, **(2) one essence-hitting scientific problem**, **(3) one effective method cutting into it**. If any one is missing, mark the idea not ready.
- **Search angles (Lecture 11):**
  - *Method* (4 dimensions): Data (bias, scarcity, shift, resampling) · Model (structure, causality, graph, modularity) · Objective (loss, alignment, auxiliary constraints) · Learning (curriculum, weak/self-supervised, feedback, contrastive). Blind transplantation without proving *why it works* (60–70% of effort) stalls at C-tier.
  - *Scientific problem* (2 angles): different processing stages of one task (e.g., VQA representation → association → knowledge) or different needs on one task (e.g., scene graph quality / low-resource / speed).
  - *Actual need* (3 tiers): task-specific → domain-general → cross-domain universal.
- **Three-axis literature review (Lecture 12):** Never jump `need → method`. Survey `need → shared scientific problem → method`. Inspect datasets directly via **5W+1H** (motivation, I/O & metrics, dataset-specific term meanings, baseline, implicit problem, unvalidated capability), read 3–5-year top-venue tutorials/surveys across fields, map 10–20+ papers onto a growing mind map, and separate real problem-solvers from trendy *"monkeys reaching for the moon."* A paper sits at an open intersection of `(need, scientific problem, method)`.

### 3. Section-by-Section Chain & Bad-vs-Good Rules (Lectures 2–5)
Every section must serve the same problem chain (`title → abstract → intro → related work → method → experiments → conclusion → references`).
- **Title (L02):** ≤~15 words, grammar-clean, concrete innovation, memorable name + subtitle to protect contribution. Reject broad/subjective phrasing, scattered mid-word acronym caps, unverified absolute claims, generic `Method for Task` framing, and detail overload.
- **Abstract (L03):** 5 slots (~200 words) — challenge → existing-line gap → core approach (1 sentence) → interlocking highlights → main evidence & broader value. Expands the title; compresses the intro; usually finalized last.
- **Introduction (L03):** 5 parts — background → core need/challenge → categorized prior work & dominant assumption → unresolved scientific problem (keep *distinct* from related-work gaps!) → insight, method, and contributions. Test contributions against 6 questions: new problem, angle, framework, method, capability, or SOTA (weakest alone).
- **Related Work (L04):** Group by 3 dimensions (broad task, narrow relevant task, cross-domain technique) with layered progression (`limitation → next route → remaining gap → this paper`). Never write a flat chronological list. Read every paper cited; critique 2–3 representatives deeply and stay objective.
- **Method (L04):** Draw the framework figure *before* drafting prose. State task/notation, I/O, core challenge, overview, then modules matching figure headings. Open each module with *why* before *how*; justify design alternatives; allocate space by novelty while keeping reproducibility conditions intact.
- **Experiments (L05):** Match evidence to claims (fair baselines, controlled ablations grouped by dimension, mechanism diagnostics, representative visualizations backed by metrics, failure/anomaly analysis). Use **conclusion → evidence → mechanism → anomaly**. Report variance, settings, and limits honestly; finite comparisons never prove global optimality.
- **Conclusion & References (L05):** Conclusion summarizes completed work, verified insights, and honest limits/future work — never copy-paste the abstract. Cite true intellectual, dataset, baseline, and metric sources; reject decorative citations.

### 4. Figures & Rendering Gate (Lectures 6–8 + Ext. 14)
- **Motivation figure (L06):** Plans the Introduction. Unify visual representation across compared old vs. new methods so the scientific difference jumps off the page; use one concrete, unambiguous example threaded into prose.
- **Framework figure (L07–L08):** Plans the Method. Iterate systematically (MuKEA V1→V8: clear boundaries → aligned titles/colors → uniform fonts/sizes/backgrounds → identical content drawn identically → zero redundant elements). Visual emphasis tracks information content — highlight the actual innovation (even if it is a small loss/module inside a known pipeline, as in ET-BERT), not boilerplate backbones.
- **Design vs. Rendering Gate (Ext. 14):** Designing a figure schema/placeholder is allowed; **rendering final artwork (images, TikZ, `\includegraphics` targets) requires an explicit per-figure user request**. Source reference figures from the same task domain/type first (e.g., Google Lens method) — never accept a single AI-generation pass as final. Keep metrics and LaTeX formula blocks *out* of framework diagrams (small toy labeling examples excepted). Maintain a figure manifest whenever placeholders exist. Check the 6+1 AI-tell checklist (incl. duplicated text defects) and verify caption + figure communicate main structure, definitions, assumptions, and evidence status without hiding defects in prose.

### 5. Table Taxonomy & Layout (Ext. 15)
- **Purpose test:** State each table's exact job; cut or repurpose any table without one.
- **Match format to role:** survey/positioning (checkmarks OK) · dataset composition (real numbers, never checkmarks) · **benchmark-defining** (wide on *method breadth* adapted into the setting, not dataset breadth) · cross-protocol reference (always separated & labeled; explain large gaps) · ablations.
- **Column & placement discipline:** Collapse to one headline metric per column before resizing, resize before cutting rows/datasets, and keep hyperparameters, key ablations, and sanity-check visuals in the main text.

### 6. Concise, Rigorous English, Symbols & Ethics (Lectures 9–10 + Ext. 17)
- **Concise (L09):** One sentence, one main idea; plain words over ornate prose (Shi Yigong principle); avoid literal Chinese-to-English syntax (and reading papers solely via translation tools); eliminate repetitive assertions.
- **Rigorous (L09–L10):** Separate fact, assumption, observation, explanation, and conclusion. Define every term (full name + acronym) at first use and every symbol inline after every formula; maintain exact naming consistency across title, prose, figures, and tables. Eliminate absolute claims (*first, best, completely, obviously*), oral phrasing (*as we know*), and unsupported adjectives.
- **Curated tools (L10):** Brittman's *Most Common Habits*; Math Vault *Comprehensive List of Mathematical Symbols* (28 pp); CCFpedia (`https://term.ccf.org.cn/`); `rebiber` (`https://github.com/yuchenlin/rebiber`) + DBLP verification.
- **Honesty & integrity (L10):** Report averages/error bars, bad cases, quantitative backing for visuals, and anonymized code where allowed. Never plagiarize results or phrasing (*expression plagiarism* harms author, co-authors, and institution permanently).
- **Prose rhythm & AI-detector ethics (Ext. 17):** Review monotonous sentence frames/lengths for human readability via `scripts/measure_prose_rhythm.py`. **Never supply or chase numeric detector-evasion targets, suggest "humanizers"/paraphrasers, or alter numbers, claims, citations, or honest hedges because of a detector score.** Bias against non-native writers is grounds to contest a flag or request human review, not to distort prose statistics.

### 7. Submission-Sprint Discipline & Timeline (Ext. 18 + L01/L05)
- **Frozen draft = read-only:** When an author calls a version approved or final, apply only named increments.
- **Failing automated check = report, not mandate:** Surface the trade-off and cost, then ask — never weaken a compliance gate silently.
- **Final-sprint checks:** Confirm locking/merge discipline for concurrent editors; compute derived numbers from raw source values (never rounded intermediates); check body vs. appendix attribution consistency; verify venue-form fields match the final manuscript; measure layout against true column width.
- **Milestone cadence:** Project start (motivation/method slides) → Reliable results (paper framework) → **1 month prior** (full draft + experiments + figs/tables) → **1 week prior** (10+ revision passes) → Deadline (submission). Maintain 5 daily lists: **Paper, Idea, Math, English, Code**.

## Helper Scripts (Python 3 Stdlib Only)

```bash
python -B scripts/check_title.py "Your Paper Title"
python -B scripts/new_research_point_canvas.py -o canvas.md
python -B scripts/measure_prose_rhythm.py paper.tex [after.tex]   # add --plain for .txt
```

- `check_title.py` — deterministic surface red flags from Lecture 2 (length, mid-word caps, broad/novelty/generic patterns).
- `new_research_point_canvas.py` — blank Markdown canvas for need, scientific problem, method, validation, and three-one verdict.
- `measure_prose_rhythm.py` — sentence-length distribution, CV, and longest-sentence list (strips LaTeX floats, math, and abstract by default). Measures readability rhythm only — never reproduces or targets AI-detector scores.

## Required Workflow & Output Order

1. Identify task type → read the matching **cleaned lecture transcript(s)** in `references/lectures/` first → consult the corresponding playbook.
2. Build the problem chain (`need → scientific problem → prior routes & limits → insight → method → evidence → boundary`) and check closure.
3. Return outputs in this order: **(a) Diagnosis** (logic defects → structure defects → English/style) · **(b) Corrected or proposed version** (preserving true claims, bounding unsupported ones) · **(c) Course-grounded reasons** (citing lecture number + principle, clearly marking extensions) · **(d) Next checklist**.

## Forbidden Moves

- Polishing English before diagnosing broken research logic or problem-method-experiment mismatch.
- Organizing Related Work as a flat chronological list or describing Method modules without motivation.
- Reporting only SOTA numbers without fair controls, mechanism analysis, variance, or error cases.
- Using *first, best, novel, obvious, significant* without bounded evidence, or inventing citations/results/limitations.
- Rendering final figure artwork without an explicit per-figure request, or accepting a single AI-generation pass as final.
- Placing metrics or LaTeX formula blocks inside framework diagrams (toy labeling examples excepted).
- Chasing AI-detector scores, recommending humanizers, or modifying evidence to alter classifier output.
- Editing a frozen baseline beyond named increments or presenting extension rules as literal lecture transcripts.
