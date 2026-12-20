# Project Setup, Appendix Craft, Code Release & Dissemination

> Operational companion for the ZLab rules outside main-body prose: **`P.1`–`P.5`** (project setup), **`AP.1`–`AP.8`** (Appendix), **`CR.1`–`CR.4`** (code release), and **`D.1`–`D.6`** (dissemination), grounded in [`../zlab-guides/writing-guide-cn.md`](../zlab-guides/writing-guide-cn.md) ([EN](../zlab-guides/writing-guide-en.md), CC-BY-4.0, Zhuang Liu Lab @ Princeton University) and cross-checked with [`18-submission-sprint-discipline.md`](./18-submission-sprint-discipline.md) and [`15-table-taxonomy-and-layout.md`](./15-table-taxonomy-and-layout.md).

---

## 1. Project Setup & Overleaf Hygiene (`P.1`–`P.5`)

Clean project plumbing saves days during the final 48 hours and makes whole-project audits (`LLM.3`) reliable.

- **`P.1` — Sync Overleaf with Dropbox (desktop app):** Connect Overleaf via [Overleaf–Dropbox synchronization](https://www.overleaf.com/learn/how-to/Dropbox_Synchronization) and keep the Dropbox desktop client running. Locally generated vector PDFs (`FG.10`) appear in Overleaf automatically without manual re-upload, and you keep a local backup if Overleaf goes down.
  - *Concurrent-editor guard (`Ext. 18` R5–R6):* Before editing locally or letting an agent inspect `main.tex`, check modification timestamps and diff against your last known state. Never let two agents write `main.tex` concurrently.
- **`P.2` — Keep a single `main.tex` file:** Do not split into `abstract.tex`, `intro.tex`, `method.tex`, or separate table files — keep even long/complex tables inline inside `main.tex`. One file enables instant cross-paper search, refactoring, and deterministic checking with [`../../scripts/audit_latex_zlab.py`](../../scripts/audit_latex_zlab.py).
- **`P.3` — Macroize method names with `\xspace`:** Define `\usepackage{xspace}` and `\newcommand{\method}{MethodName\xspace}` (plus a short-name macro if used) so rebranding takes one edit with automatic trailing whitespace.
  - *Portal sync caveat (`SUB.2`):* Expand and strip `\method{}` when pasting plain-text abstracts into OpenReview or arXiv.
- **`P.4` — Prune stale files from Overleaf:** Remove obsolete images, unused `.tex`/`.bib` files, and old snapshots (`paper_v2.tex`, `submission_icml.tex`, `rebuttal.tex`) after backing them up locally outside the synced project. Dead files confuse collaborators and leak into public arXiv source tarballs (`SUB.3`).
- **`P.5` — Activate Grammarly in Overleaf:** Install the Grammarly browser extension and confirm it flags grammar/typos inside Overleaf's editor. Still perform a final dedicated pass over **captions** after last-minute edits (`L.3`), since last-hour figure updates routinely introduce typos.

---

## 2. Appendix Craft & Layout Isolation (`AP.1`–`AP.8`)

Reviewers and curious readers judge the Appendix as part of your scholarly craft. Remember `Ext. 15`'s priority rule first: **never hide core ablations, hyperparameters, or qualitative sanity checks in the Appendix** just to relieve main-text pressure; move detailed per-dataset breakdowns, exhaustive proofs, and secondary construction logs there instead.

| Rule | Actionable Standard | Common Failure to Fix |
| --- | --- | --- |
| `AP.1` | Apply **identical** writing, figure, table, font, caption, and formatting rules as the main body (`G.1`–`F.7`, `FG.1`–`FG.10`). | Sloppy screenshots, serif plots, vertical-line tables, or bullet dumps in Appendix. |
| `AP.2` | Eliminate sparse pages holding one small figure/table plus huge blank whitespace. Resize, pair related items (`FG.8`), or add substantive explanation. | One tiny ablation table stranded alone at the top of an otherwise empty page. |
| `AP.3` | Place `\newpage` at Appendix section boundaries to stop float changes from cascading into later sections — **skip** it if the previous page would end >50% blank. | Moving Fig. A2 shifts Tables B1–D4 across six pages, or half-empty trailing pages. |
| `AP.4` | Cross-sync main text ↔ Appendix: every `"see Appendix B"` target must exist; every renamed method, metric, or updated number in main text must update in Appendix. | Main text says `83.1%` / `\method` while Appendix still reports `82.4%` / old name. |
| `AP.5` | Give **every** Appendix section/subsection explanatory prose — never a bare table or plot with zero text. | `\section{Additional Results}` followed immediately by three unlabeled tables. |
| `AP.6` | Write cohesive paragraphs rather than strings of 1–3 line fragments (shorter than main body is fine, fragments are not). | Ten disconnected one-sentence bullets describing hyperparameters. |
| `AP.7` | If Appendix exceeds **5 pages**, place a table of contents at the front using `\minitoc` or a manual `\hyperref` link list to each Appendix section. | A 14-page Appendix with no navigation map. |
| `AP.8` | Open with `\section*{\Large Appendix}` and call it **"Appendix"**, not `"supplementary materials"`. | Mixing `"Supp."`, `"Supplementary Material"`, and `"Appendix"` across refs. |

### Minimal Manual Appendix ToC Template (`AP.7` + `AP.8`)

```latex
\newpage
\appendix
\section*{\Large Appendix}
\label{sec:appendix}

This appendix provides additional experimental details, extended ablations,
failure cases, and qualitative visualizations supporting the main paper.

\noindent\textbf{Contents}
\begin{itemize}
  \item \hyperref[app:impl]{A. Implementation and hyperparameter details}
  \item \hyperref[app:ablation]{B. Extended ablations and cross-protocol references}
  \item \hyperref[app:failures]{C. Failure cases and qualitative examples}
\end{itemize}
\vspace{2mm}
```

> Double-check that `\ref` targets match every `app:*` label (`AP.4`) and link colors use the soft `C.10` scheme. Pair Appendix qualitative pages with failure cases (`S.6`) — especially for VLM, VQA, and generation work — and verify every box crossing a page break stays closed on all four sides (`FG.4`).

---

## 3. Code & Model Release (`CR.1`–`CR.4`)

Clean repositories multiply citations and reproducibility. **Double-blind check:** during anonymous submission, strip identifying usernames, institutions, and acknowledgements from any linked repo (or use an anonymous artifact archive); add full author/institution/venue credits on public arXiv/camera-ready release.

### Copy-Ready Repository `README.md` Skeleton (`CR.1`–`CR.3`)

````markdown
# Paper Title (Short Method Name)

Official implementation of **Paper Title** (*Venue YYYY* / *arXiv:XXXX.XXXXX*).

**Authors:** Author One¹, Author Two¹, Author Three²  
**Institutions:** ¹Affiliation A, ²Affiliation B  
**Links:** [Paper (arXiv)](https://arxiv.org/abs/XXXX.XXXXX) · [Project Page](https://example.org/project) · [Video](https://youtu.be/XXXXXXXX)

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Evaluate pretrained checkpoint (CR.1: exact primary run command)
python eval.py --config configs/main.yaml --ckpt checkpoints/model.pt

# 3. Reproduce training
python train.py --config configs/main.yaml
```

## Pretrained Models & Data

| Model | Dataset | Metric | Checkpoint |
| --- | --- | --- | --- |
| MethodName-Base | Benchmark-X | 83.1 | [Download](https://huggingface.co/...) |

## Citation

```bibtex
@inproceedings{author2026method,
  title={Paper Title},
  author={One, Author and Two, Author and Three, Author},
  booktitle={CVPR},
  year={2026}
}
```

## Acknowledgements

We thank ... [list funding, collaborators, and upstream open-source bases].

## License

Released under the [MIT License](LICENSE).
````

### Release Checklist

- [ ] **`CR.1`** Top of `README.md` shows copy-pasteable commands for the most important evaluation/training/demo workflows.
- [ ] **`CR.2`** Title, institutions, authors, arXiv link, license file, acknowledgements, and clean BibTeX (`C.6`: 4-letter venue, no page/volume fields) all present; conference details added post-acceptance.
- [ ] **`CR.3`** Paper PDF links (`\href{...}{...}` with `\UrlBreaks`) are clickable and resolve with HTTP 200; `README.md` Markdown renders cleanly (tables, code fences, image paths).
- [ ] **`CR.4`** Run a coding-agent pass over the repository to improve directory layout, file naming, repo naming, and `README.md` clarity — then verify every command, path, and secret/credential exclusion personally before pushing.

---

## 4. Anti-Hype Dissemination (`D.1`–`D.6`)

Increasingly, readers encounter your work outside the PDF first. The goal of dissemination is **reader service (`G.1`)**: help the people who need this work find and understand it clearly. **Zero hype (`G.5`):** never exaggerate gains, hide failure cases, or chase viral phrasing that misrepresents the paper.

| Channel | Concrete Execution Standard | Key Asset |
| --- | --- | --- |
| **`D.1` GitHub Code & Models** | Ship code + checkpoints alongside the arXiv release (`CR.1`–`CR.4`). A paper with working commands on day 1 earns immediate community trust. | Public repo + weights + `README.md` |
| **`D.2` X / Twitter Thread** | Draft cleanly in [Typefully](https://typefully.com/). Lead tweet carries **one visual hook**: key Fig. 1 (`FG.4`), short real demo GIF/video, or crisp page-1 screenshot. Follow the `G.3` arc in 4–6 plain tweets: conflict → key insight → core result (scoped honestly) → link to paper/code/blog. | Fig. 1 / demo + concise thread |
| **`D.3` LinkedIn & Other Social** | Adapt into 1 clear, factual post (slightly longer prose than X, fewer hashtags) focusing on why the problem matters and what code/data readers can use right away. | Key figure + links |
| **`D.4` Project Website or Blog** | Build a project site, a blog post, or both. **If doing only one, pick a blog post** — it conveys the technical intuition *plus* the story and research journey behind the work. | Clean HTML/Markdown post + interactive examples/figs |
| **`D.5` Presentation Video (~5 min)** | Record a narrated **~5-minute** slide walkthrough in PowerPoint and upload to YouTube (broadly useful for almost every paper). Optionally add a short clip showing a real working demo if your task fits. | Narrated slides PDF/MP4 + optional demo |
| **`D.6` Talks & Seminars** | Accept invited talks and **proactively** pitch university seminars, lab reading groups, and community workshops to present the work. | Reusable 15–20 min deck derived from `D.5` |

### Launch-Day Sequencing (`SUB.4` + `D.1`–`D.6`)

| Milestone | Actions |
| --- | --- |
| **T-48h before arXiv** | Run final [`20-egm-cold-read-acceptance-gate.md`](./20-egm-cold-read-acceptance-gate.md) Goldfish 3 check; verify `SUB.2` plain-text abstract and `SUB.3` clean LaTeX tarball; finalize `CR.1`–`CR.4` repo staging & draft `D.2`/`D.3` posts. |
| **arXiv Public Day** | Push GitHub code/weights (`D.1`), publish blog/project site (`D.4`), post X thread (`D.2`) + LinkedIn (`D.3`), verify clickable links (`CR.3`). |
| **T+1 Week** | Upload ~5-min PowerPoint → YouTube talk (`D.5`); pitch 3–5 reading groups/seminars (`D.6`). |
| **Post-Acceptance** | Update arXiv comments field with venue (`SUB.4`), update GitHub `README.md` venue/BibTeX (`CR.2`), note accepted status cleanly on project site/blog (`D.4`). |
