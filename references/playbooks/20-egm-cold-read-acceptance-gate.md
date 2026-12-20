# EGM Cold-Read Acceptance Gate for Academic Papers

> **Operational Adaptation:** Adapts **Elephant–Goldfish Model (EGM) v2.1.0** (Brian Suchy & Dave Rensin; human-signoff rule Slide 43; right-sizing rule Slide 44) from software design review to academic manuscript authoring and pre-submission QA, powered by **all 79 ZLab writing rules (`G.1`–`D.6`)**, **all 10 figure/table sections (`FG.1`–`FG.10`)**, and **Yu Jing's `L01`–`L12` closure criteria**. Cross-reference: [`19-zlab-synthesis-and-tensions.md`](./19-zlab-synthesis-and-tensions.md), [`16-fast-reader-and-skim-path.md`](./16-fast-reader-and-skim-path.md), [`17-native-register-and-ai-detection.md`](./17-native-register-and-ai-detection.md), [`18-submission-sprint-discipline.md`](./18-submission-sprint-discipline.md).

More reviewers and unanimous verdicts do **not** prove correctness. Judgment remains the author's job (`LLM.1`, EGM Slide 43). Cold-read audits surface blind spots hidden by author familiarity; **agent review is never human signoff**.

---

## 1. Right-Sizing & Roles (Isolation Contract)

Skip the full 3-Goldfish gate for tiny typo fixes or single-line LaTeX tweaks (EGM Slide 44). Run the full gate at **two milestones**: (a) complete draft freeze (before final 24h compression, `LA.2`), and (b) submission-ready frozen PDF + source package (`SUB.1`–`SUB.3`).

| Role | Context Isolation | Owns / Reads | Forbidden Actions & Inputs | Output |
| --- | --- | --- | --- | --- |
| **Elephant** (Main Writing Agent) | Persistent across drafting rounds. | Maintains `story-brief.md` (claims, decisions, open questions — analogous to EGM `concepts.md`), edits drafts **only** with author approval (`LLM.1`), reconciles Goldfish findings on evidence, maintains `revision-ledger.json`. | **Never** puts `story-brief.md`, private rationale, chat history, or prior verdicts inside any Goldfish packet. Never auto-rewrites prose silently (`LLM.1`). | Frozen review packet + minimal suggested diffs + reconciled ledger. |
| **Goldfish 1** — Comprehension & Fast-Reader Cold Audit | **Fresh isolated session** (zero history, e.g. `fork_turns="none"` or new chat). | **Stage A (skim-only):** title, abstract, figures+captions, tables+captions, section headers. **Stage B (after locking Stage A answers):** full PDF/source sanity check only to record mismatches. | Must **not** receive `story-brief.md`, body prose during Stage A, prior verdicts, or author hints. Cannot ask Elephant for missing intent. | Blind restatement + `FG.1`, `G.1`, `G.2`, `G.3`, `S.4`, `YJ.02–03`, `YJ.06` verdict. |
| **Goldfish 2** — Hostile Critic (Full Rubric Gate) | **Fresh isolated session** (different strong model when available, `LLM.4`). | Exact frozen `main.tex`, `.bib`, compiled `paper.pdf` (plus rendered figure `.png` previews / PDF page images for Visual Goldfish pixel checks), optional `README.md`/repo if `CR.*` in scope. | Must **not** receive `story-brief.md`, raw `.drawio` authoring notes, Goldfish 1 prose notes (except where explicitly running sequential reconciliation), or prior verdicts. Must **not** edit files directly (`LLM.1`). | Complete **Pass / Fail / N/A / UNINSPECTED** table across **79 ZLab + 10 FG + L01–L12** rules (101 rows) + Visual Goldfish pixel checks with exact `file:line` / page citations. |
| **Goldfish 3** — Submission, Evidence & Readiness Gate | **Fresh isolated session** run **after** edits re-freeze bytes. | Newly frozen `main.tex`, `.bib`, `paper.pdf`, experiment receipts/logs (`Ext. 13`, `Ext. 18`), `drawio_helper.py audit` receipts, OpenReview/arXiv abstract text, venue CFP rules, Python audit outputs. | Must **not** receive `story-brief.md` or reuse pre-edit reports from changed bytes. Must **not** claim citation authenticity without checking real external metadata/primary source. | Deterministic tool outputs (incl. `DRAW.1–DRAW.4`) + `C.2`/`SUB.*`/`Ext. 18` pass/fail + **Human Signoff Queue**. |

> **Honest isolation disclosure:** If the host tool cannot spawn a truly isolated no-history session, label the run as **"same-context review (not cold)"** — never pretend an inherited thread is cold. If a reviewer cannot inspect binary PDF pages visually (text-only mode), mark visual rules (`FG.2`, `FG.4`, `FG.5`, `FG.8`, `FG.9`, `LA.1`, `LA.4`, `AP.2`) as `UNINSPECTED` rather than `PASS`.

### Execution Order & Fresh-Pass Invalidation

- **Default order:** Sequential — `Goldfish 1` → reconcile → `Goldfish 2` → author-approved minimal edits (`LLM.1`) → re-freeze bytes → `Goldfish 3`.
- **Optional parallel adaptation:** Running `Goldfish 1` and `Goldfish 2` simultaneously on one immutable frozen draft is allowed only if explicitly labeled as parallel and reconciled *after* Comprehension answers are locked.
- **Multi-model & multi-run check (`LLM.4`):** Run `Goldfish 2` with **at least two strong models or independent fresh sessions** before major deadlines; fresh runs routinely catch distinct defects.
- **Strict byte-invalidation:** Changing **any byte** of `main.tex`, `.bib`, a figure PDF, or the compiled `paper.pdf` invalidates all prior verdicts covering the touched artifact. Re-freeze and re-run affected checks; archive old reports in `history/`, never in active verdict slots.

---

## 2. Cold-Read Packet Manifest (Exclude `story-brief.md`!)

Freeze inputs before launching any Goldfish session. Record SHA-256 hashes so every verdict binds to exact bytes:

```json
{
  "packet_id": "sub-freeze-v1",
  "created_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "milestone": "draft-freeze | final-24h-submission",
  "venue_and_page_limit": "e.g., CVPR 2027 (8 pages main text excl. refs)",
  "included_frozen_files": [
    {"path": "main.tex", "sha256": "<64-hex>"},
    {"path": "refs.bib", "sha256": "<64-hex>"},
    {"path": "build/paper.pdf", "sha256": "<64-hex>"},
    {"path": "openreview_abstract.txt", "sha256": "<64-hex>"}
  ],
  "optional_evidence_for_goldfish_3": [
    {"path": "results/metrics_receipt.json", "sha256": "<64-hex>"},
    {"path": "repo/README.md", "sha256": "<64-hex>"}
  ],
  "explicitly_excluded": [
    "story-brief.md",
    "prior-goldfish-reports/*",
    "revision-ledger.json",
    "author-chat-transcript",
    "*.drawio (excluded from Visual Goldfish pixel pass; audited separately by Goldfish 3)"
  ],
  "reviewer_visual_access": "pdf-pages-rendered | text-only (marks visual rules UNINSPECTED)"
}
```

---

## 3. Severity, Disposition & Anti-Oscillation Rubric

| Severity | Definition | Gate Effect |
| --- | --- | --- |
| `BLOCKER` | Scientific/evidence invalidity, hallucinated or wrong citation (`C.2`), overclaim contradicting data (`G.5`), unreadable/contradictory core figure or table (`FG.1`), missing required venue disclosure/limit (`LLM.2`, `SUB.1`), leftover author comments/TODOs (`SUB.3`), or cross-protocol mixing (`Ext. 15`). | **Stops readiness.** Must be fixed on evidence (never waived via ledger wording) and re-verified on newly frozen bytes. |
| `MAJOR` | Structural, clarity, formatting, or visual flaw that degrades fast-reader comprehension or violates a bold/core ZLab or Yu Jing rule (e.g., vertical lines `FG.6`, AI-HTML diagram `FG.10`, sparse appendix page `AP.2`, missing limitations `S.7`, broken `L04` synthesis). | Fix before submission unless human records an explicit evidence-based justification (`Alternatives Considered`). |
| `MINOR` | Low-risk polish issue (single word choice `L.1`, one stray precision digit `F.6`, mild rhythm tweak `L.4`, non-blocking spacing tweak `LA.4`). | Batch into one controlled edit pass or defer if frozen baseline (`Ext. 18` R1) protects a deliberate page trade-off. |

- **Evidence over vote count:** If 1 reviewer finds a concrete bug (`main.tex:214` cites the wrong paper, `C.2`) and 2 reviewers miss it, the finding is **UPHELD**. Never average opinions.
- **No direct edits (`LLM.1`):** Goldfish reviewers return findings and minimal suggested rewrites only. The author selects which suggestions enter the manuscript.
- **Never weaken the ruler (`Ext. 18` R4):** Do not delete or downgrade a checklist rule just to make a draft pass.

### Scoped Revision Ledger (Prevents `A ↔ B` Oscillation)

Keep separate entries for **manuscript/visual** findings and **submission/release** findings. Whenever two runs disagree (`A` vs `B`), lock the human-chosen option in `alternatives_rejected` so future fresh sessions do not reopen a settled trade-off:

| `id` | `source_pass` | `rule_id` | `severity` | `location` | `evidence` | `disposition` (`ACCEPT`/`REJECT`/`HUMAN_OVERRIDE`/`DEFER`) | `alternatives_rejected` | `human_signoff` | `recheck_hash` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `R-001` | `G2-modelA` | `T1 / S.8` | `MAJOR` | `main.tex:142` | Related Work sits after Intro, interrupting motivation flow | `HUMAN_OVERRIDE` | Move to before Conclusion (venue template expects Sec. 2 RW for reader prerequisite) | `Author, YYYY-MM-DD` | `<sha256>` |

---

## 4. Complete Cold-Read Acceptance Checklist (79/79 ZLab + 10/10 FG + Yu Jing `L01`–`L12`)

Every Goldfish 2 pass must populate **`PASS`**, **`FAIL`**, **`N/A`**, or **`UNINSPECTED`** (only if binary visuals/external web unavailable) for every row below. Zero skipped IDs.

### 4.1 ZLab Writing Guide — General Principles (`G.1`–`G.5`, 5 rules)

| ID | Acceptance Criterion (Pass Threshold) | Check Scope | Status |
| --- | --- | --- | --- |
| `G.1` | Reader-first clarity throughout; **max one new core term** introduced unless strictly justified (T2). | Whole paper | `[ ]` |
| `G.2` | Core contributions stated explicitly in 2–3 clear sentences in Abstract & Intro, echoed elsewhere; optional bullets `<= 3` (T2). | Abstract, Intro, Conclusion | `[ ]` |
| `G.3` | Real conflict/tension established in motivation before presenting the solution (ConvNeXt/DyT/Rethinking Pruning pattern). | Abstract, Intro, Fig. 1 | `[ ]` |
| `G.4` | Majority of experiments directly prove core claims across datasets/settings and key baselines, not side curiosities. | Experiments | `[ ]` |
| `G.5` | Zero overclaiming; claims properly scoped/qualified to match actual experimental evidence (`Ext. 13`). | Abstract, Intro, Exp., Conc. | `[ ]` |

### 4.2 ZLab Writing Guide — Structure (`S.1`–`S.12`, 12 rules)

| ID | Acceptance Criterion (Pass Threshold) | Check Scope | Status |
| --- | --- | --- | --- |
| `S.1` | Every paragraph has one clear point summarizable effortlessly in one short sentence; split multi-point blocks. | Whole paper | `[ ]` |
| `S.2` | Most paragraphs are 5–8 lines (single-col) or `<= 14` lines (two-col, excl. cites); `< 3`-line orphans merged. | Whole paper | `[ ]` |
| `S.3` | Abstract `< 18` lines in single-column equivalent (tighter is better). | Abstract | `[ ]` |
| `S.4` | Zero method-level specifics (data versions, tool names, hyperparameters, forward-referenced concepts) inside Introduction. | Introduction | `[ ]` |
| `S.5` | Core contribution section(s) receive proportional length and technical detail (unless simplicity is the claim). | Method / Core section | `[ ]` |
| `S.6` | Concrete failure cases shown (mandatory for VLM, VQA, generation work; main text or Appendix). | Exp. / Appendix | `[ ]` |
| `S.7` | Work limitations explicitly and honestly discussed. | Limitations / Conc. | `[ ]` |
| `S.8` | Related Work placed **before Conclusion** by default (`T1`); after Intro only with explicit prerequisite/venue reason. | Paper outline | `[ ]` |
| `S.9` | Related Work concise: 2–3 solid paragraphs (6–8 lines excl. cites), max 4; uses `\paragraph{}`, not `\subsection`. | Related Work | `[ ]` |
| `S.10` | Conclusion transcends Abstract with implications, interpretation, or outlook (consider `"Conclusion and Discussion"`). | Conclusion | `[ ]` |
| `S.11` | Method/analysis section titles are short, specific, or question-driven (e.g., DyT/ConvNeXt) where helpful. | Section headings | `[ ]` |
| `S.12` | Zero `\subsubsection`; zero sections containing only a single lone `\subsection`. | `.tex` structure | `[ ]` |

### 4.3 ZLab Writing Guide — Language (`L.1`–`L.10`, 10 rules)

| ID | Acceptance Criterion (Pass Threshold) | Check Scope | Status |
| --- | --- | --- | --- |
| `L.1` | Cut filler words/phrases without losing meaning (`in order to` -> `to`, `is a method that does` -> `does`). | Prose & captions | `[ ]` |
| `L.2` | Zero self-congratulatory labels (`novel`, `critical`, `great`); prefer factual words (`new`, `comprehensive`) if earned. | Prose & title | `[ ]` |
| `L.3` | Zero grammar, spelling, or typo errors — **explicitly including all captions** after last-minute edits. | Prose & captions | `[ ]` |
| `L.4` | Mixed short and long sentences; no overuse of `which`, `that`, `and`, or trailing `-ing` participles (`highlighting`, `demonstrating`). | Whole paper | `[ ]` |
| `L.5` | No uncited `"commonly assumed"` / `"widely believed"` / `"well known"` claims. | Whole paper | `[ ]` |
| `L.6` | Zero AI-cliché vocabulary (`delve`, `underscore`, `tapestry`, `pivotal`, etc.); plain specific wording used. | Whole paper | `[ ]` |
| `L.7` | Consistent simple present tense inside each section (past tense optional only in Related Work). | Per section | `[ ]` |
| `L.8` | Zero contractions (`isn't`, `don't`, `won't`, `can't`, `it's`, etc.). | Whole paper | `[ ]` |
| `L.9` | Every abbreviation expanded at first appearance (unless citing a specific prior method). | Whole paper | `[ ]` |
| `L.10` | `"i.e.,"` (that is) and `"e.g.,"` (for example) used accurately, with both periods and trailing comma. | Whole paper | `[ ]` |

### 4.4 ZLab Writing Guide — Formatting (`F.1`–`F.7`, 7 rules)

| ID | Acceptance Criterion (Pass Threshold) | Check Scope | Status |
| --- | --- | --- | --- |
| `F.1` | Global consistency: italic vs. upright `e.g.`, single dash style, consistent spellings/hyphens (`GPT-6` vs `GPT 6`, `pre-training` vs `pretraining`). | Whole paper | `[ ]` |
| `F.2` | At most a couple of dashes (`---` / `--`) in prose outside numeric ranges; AI-generated dashes removed. | Whole paper | `[ ]` |
| `F.3` | Bold reserved strictly for real emphasis (never whole sentences or multiple phrases per paragraph). | Prose & tables | `[ ]` |
| `F.4` | Sentence case everywhere except sentence starts, titles, and proper nouns (lowercase after `:`, `—`, list numbers, table headers, figure labels). | Whole paper + figs/tables | `[ ]` |
| `F.5` | MAE-style `\paragraph{}` spacing (`\vspace{1.25mm}\noindent\textbf{#1}`) with first word only capitalized. | `.tex` + PDF | `[ ]` |
| `F.6` | Appropriate numeric precision (typically 1 decimal place like `81.2%`, never unnecessary `81.23%`). | Prose & tables | `[ ]` |
| `F.7` | Consistent math-mode (`$82.8$`) vs. plain (`82.8`) numerals (table style and body style each internally uniform). | `.tex` | `[ ]` |

### 4.5 ZLab Writing Guide — Layout (`LA.1`–`LA.4`, 4 rules)

| ID | Acceptance Criterion (Pass Threshold) | Check Scope | Status |
| --- | --- | --- | --- |
| `LA.1` | Zero widow lines (1–3 words on final line) and zero widow paragraphs (lone final line spilling to next column/page); `microtype` enabled. | Compiled PDF | `[ ]` |
| `LA.2` | Drafting uncrowded; page-limit squeezing deferred strictly until the final 24 hours (`T6`). | Process / Draft | `[ ]` |
| `LA.3` | Each figure/table placed at its most readable spot (typically right below corresponding experiment-setting text). | Compiled PDF | `[ ]` |
| `LA.4` | Clean spacing around paragraphs, page bottoms, figures, and captions (no awkward huge gaps or crushed text; venue rules intact). | Compiled PDF | `[ ]` |

### 4.6 ZLab Writing Guide — Citations (`C.1`–`C.10`, 10 rules)

| ID | Acceptance Criterion (Pass Threshold) | Check Scope | Status |
| --- | --- | --- | --- |
| `C.1` | Every citation is accurate, directly relevant, and the *most* relevant prior work. | Prose + `.bib` | `[ ]` |
| `C.2` | Every reference verified as a real paper with exact title, authors, year, and intended method name (no unverified LLM BibTeX). | `.bib` + external check | `[ ]` |
| `C.3` | Thorough coverage (benchmark reference: typically 60+ refs; mainstream ML/CV topics often 90+). | `.bib` count | `[ ]` |
| `C.4` | Healthy, even citation density (not bloated in one paragraph and empty in another). | Whole paper | `[ ]` |
| `C.5` | Correct `\citep` vs. `\citet` verified by the grammatical removal test. | `.tex` | `[ ]` |
| `C.6` | Clean `.bib`: 4-letter venue abbrevs (`CVPR`, `ICML`), strip page/volume fields, `@inproceedings` vs `@article`, published version over arXiv, Google Scholar base format. | `.bib` | `[ ]` |
| `C.7` | Zero duplicate `.bib` entries. | `.bib` | `[ ]` |
| `C.8` | Whitespace (or `~`) present between every citation and adjacent text. | `.tex` | `[ ]` |
| `C.9` | Multiple citations ordered chronologically (`A et al. 2023; B et al. 2025`). | `.tex` / PDF | `[ ]` |
| `C.10` | Soft citation link color (e.g., MAE blue `#0071BC`), never harsh red/pink/light green for citations. | Preamble / PDF | `[ ]` |

### 4.7 ZLab Writing Guide — Appendix (`AP.1`–`AP.8`, 8 rules)

| ID | Acceptance Criterion (Pass Threshold) | Check Scope | Status |
| --- | --- | --- | --- |
| `AP.1` | Appendix meets identical writing, figure, table, and layout quality standards as main body. | Appendix | `[ ]` |
| `AP.2` | Zero sparse pages containing one tiny figure/table surrounded by blank whitespace. | Appendix PDF | `[ ]` |
| `AP.3` | `\newpage` used strategically at section boundaries to isolate float cascades (unless leaving previous page >50% empty). | Appendix `.tex`/PDF | `[ ]` |
| `AP.4` | Main↔Appendix cross-sync verified: all referenced sections exist; renamed methods and updated numbers match both sides. | Whole paper | `[ ]` |
| `AP.5` | Every Appendix section/subsection includes explanatory prose (never a bare table or figure). | Appendix | `[ ]` |
| `AP.6` | Appendix paragraphs merged into cohesive paragraphs (not all 1–3 line fragments). | Appendix | `[ ]` |
| `AP.7` | Table of contents (`\minitoc` or manual `\hyperref` list) provided if Appendix exceeds 5 pages. | Appendix | `[ ]` |
| `AP.8` | Starts with `\section*{\Large Appendix}` and is titled `"Appendix"` (not `"supplementary materials"`). | Appendix | `[ ]` |

### 4.8 ZLab Writing Guide — Project Setup (`P.1`–`P.5`, 5 rules)

| ID | Acceptance Criterion (Pass Threshold) | Check Scope | Status |
| --- | --- | --- | --- |
| `P.1` | Overleaf synced with Dropbox desktop app (auto-sync local figures + backup). | Project workflow | `[ ]` |
| `P.2` | Single `main.tex` file (even long tables kept inline) for easy full-paper search. | Repo/Overleaf tree | `[ ]` |
| `P.3` | Method name and short name defined via `\newcommand{\method}{...\xspace}` macros. | `main.tex` preamble | `[ ]` |
| `P.4` | Outdated files (`paper_v2.tex`, unused images/bibs, `rebuttal.tex`) pruned from Overleaf (backed up locally). | Repo/Overleaf tree | `[ ]` |
| `P.5` | Grammarly browser extension active and verified inside Overleaf. | Author tooling | `[ ]` |

### 4.9 ZLab Writing Guide — LLM Use (`LLM.1`–`LLM.4`, 4 rules)

| ID | Acceptance Criterion (Pass Threshold) | Check Scope | Status |
| --- | --- | --- | --- |
| `LLM.1` | LLMs/agents propose **minimal suggestions only** — never silently auto-overwrite author prose. | Workflow audit | `[ ]` |
| `LLM.2` | Venue LLM-use & disclosure policy checked and satisfied for the exact track/year. | Venue compliance | `[ ]` |
| `LLM.3` | Whole project (`.tex` + `.bib` + compiled PDF) audited together by coding agent against full rubric. | Goldfish 2/3 | `[ ]` |
| `LLM.4` | Audit executed with **>1 strong model/agent** across **multiple fresh sessions**. | Audit log | `[ ]` |

### 4.10 ZLab Writing Guide — Submission (`SUB.1`–`SUB.4`, 4 rules)

| ID | Acceptance Criterion (Pass Threshold) | Check Scope | Status |
| --- | --- | --- | --- |
| `SUB.1` | Conference main text fills page limit **exactly** (not 1 line over, not 1 line under; arXiv exempt, `T6`). | Compiled PDF | `[ ]` |
| `SUB.2` | OpenReview/arXiv abstract matches final PDF verbatim, with LaTeX commands (`\citet{}`, `\emph{}`, `\method{}`) stripped and math/links intact. | Portal text vs PDF | `[ ]` |
| `SUB.3` | All author comments hidden (`\commentsfalse`), all `%` comments/TODOs & unused files stripped from arXiv-public `.tex` source. | PDF + source bundle | `[ ]` |
| `SUB.4` | Post-acceptance: conference venue noted in arXiv comments field. | arXiv metadata | `[ ]` |

### 4.11 ZLab Writing Guide — Code Release (`CR.1`–`CR.4`, 4 rules)

| ID | Acceptance Criterion (Pass Threshold) | Check Scope | Status |
| --- | --- | --- | --- |
| `CR.1` | Main `README.md` includes exact run commands for the most important code paths. | Code repo | `[ ]` |
| `CR.2` | `README.md` includes title, institutions, authors, arXiv link, license, acknowledgements, BibTeX (+ venue post-acceptance). | Code repo | `[ ]` |
| `CR.3` | Links in paper PDF (repo/project page) are clickable; `README.md` uses clean valid Markdown. | PDF + `README.md` | `[ ]` |
| `CR.4` | Repo structure, file/repo names, and `README.md` reviewed/cleaned with coding agent + human check. | Code repo | `[ ]` |

### 4.12 ZLab Writing Guide — Dissemination (`D.1`–`D.6`, 6 rules)

| ID | Acceptance Criterion (Pass Threshold) | Check Scope | Status |
| --- | --- | --- | --- |
| `D.1` | GitHub code and model weights released cleanly (matches `CR.1`–`CR.4`). | Launch plan | `[ ]` |
| `D.2` | Anti-hype X/Twitter thread drafted (e.g., Typefully) opening with key figure, demo, or page-1 screenshot. | Launch plan | `[ ]` |
| `D.3` | LinkedIn / secondary scholarly post prepared (no exaggeration, `G.1`/`G.5`). | Launch plan | `[ ]` |
| `D.4` | Project website or blog post prepared (if only one, prefer blog sharing story behind the work). | Launch plan | `[ ]` |
| `D.5` | ~5-min narrated PowerPoint presentation video for YouTube (+ optional short real-demo clip). | Launch plan | `[ ]` |
| `D.6` | Invited talks accepted and seminars/reading groups proactively contacted. | Launch plan | `[ ]` |

### 4.13 ZLab Figure & Table Guide (`FG.1`–`FG.10`, 10 sections)

| ID | Acceptance Criterion (Pass Threshold) | Check Scope | Status |
| --- | --- | --- | --- |
| `FG.1` | Key figures & tables communicate core claims on scan alone (ideally without body text or even captions). | Cold skim (Goldfish 1) | `[ ]` |
| `FG.2` | Arial/Helvetica used across all figures; legend/tick/axis/label sizes close to caption size at **100% PDF zoom**. | Visual PDF inspection | `[ ]` |
| `FG.3` | Concrete examples/data samples included; vision-generation shows generation samples; PyTorch/pseudocode for core algorithm. | Figures / Method | `[ ]` |
| `FG.4` | Two-tier simplicity (`T3`): MoCo/Wanda Fig. 1, novel-step Method fig, pure black lines/arrows/borders, no bold, tight spacing, box-fit text, thin borders, bg blocks or dark-bg/white-text, closed multi-page boxes. | Visual PDF inspection | `[ ]` |
| `FG.5` | Matplotlib plots use `#483e8c`/`#1b76d2`/`#dc8969`, landscape ratio, sharp rectangular bars, faint dashed grid, manual round ticks, blue-orange heatmap (never red-green). | Visual PDF / plot code | `[ ]` |
| `FG.6` | MAE/Kaiming He tables: zero vertical lines, generous row height, equal-width numeric cols (`x{N}`), centered headers, bold **only** best per col, `\tablestyle`/`\shline`. | `.tex` + PDF | `[ ]` |
| `FG.7` | Detailed self-contained captions for core figs/tables (never 0.5–1 line; `T4`), `\captionsetup{font=footnotesize}`, below by default, manual figure–caption–text spacing. | `.tex` + PDF | `[ ]` |
| `FG.8` | Full-width core figs (one concept/row); `<= half page` from text ref (Experiments+); every fig/table referenced at least once; 2-up minor figs; `wrapfigure` fallback; centered gap; vertical align. | Compiled PDF | `[ ]` |
| `FG.9` | Variety across plots/bars/heatmaps/diagrams/samples/tables; interleaved figs & tables; avoid 2 consecutive text-only pages (Cambrian-1 rhythm). | Compiled PDF | `[ ]` |
| `FG.10` | Vector `.pdf` for all plots/diagrams; cropped (`bbox_inches='tight'`/`pdfcrop`); HTML/CSS or Python via Chrome Print-to-PDF (anti-AI-HTML gate, 3–4 variants); no Google Slides; no single-pass text-to-image final art; Dropbox–Overleaf sync. | Asset files + workflow | `[ ]` |

### 4.14 Yu Jing Course Core Closure (`YJ.01`–`YJ.12`, Mapping `L01`–`L12`)

| ID | Course Criterion | Pass Threshold | Status |
| --- | --- | --- | --- |
| `YJ.01` | Problem–method–evidence closure (`L01`) | Every claimed problem gets a matching module and validating experiment — zero orphan claims/modules. | `[ ]` |
| `YJ.02` | Title precision & specificity (`L02`) | Concise (`<= 15` words heuristic), concrete scope, no hype/redundancy (`scripts/check_title.py`). | `[ ]` |
| `YJ.03` | Abstract/Intro funnel (`L03`) | Background → pain point → gap → insight → method → quantitative evidence → contributions; tight logical chain. | `[ ]` |
| `YJ.04` | Progressive RW & Method readability (`L04`) | Related Work grouped non-chronologically by paradigm leading to our gap (`T1`); Method starts with overview + notation consistency. | `[ ]` |
| `YJ.05` | Multi-angle experiments & honest conclusion (`L05`) | SOTA + dimensional ablations + sensitivity/efficiency + qualitative analysis; clear takeaway; no unsupported extrapolation. | `[ ]` |
| `YJ.06` | Motivation figure clarity (`L06`) | Shows problem pain / contrast vs. existing paradigm visually at first glance (complementary to prose). | `[ ]` |
| `YJ.07` | Framework figure skeleton (`L07`) | Clear input→output, module boundaries, consistent terminology matching Method prose identically. | `[ ]` |
| `YJ.08` | Formula effects & real data (`L08`) | Complex equations stay in prose; figure illustrates *what the formula does* on a real/intuitive example (`T3`). | `[ ]` |
| `YJ.09` | Concise, rigorous English (`L09`) | Zero ambiguity, precise quantifiers/hedging, natural sentence flow (`scripts/measure_prose_rhythm.py` for monotony only). | `[ ]` |
| `YJ.10` | Term/symbol/figure/ref discipline (`L10`) | One term per concept, zero symbol collisions, numbered equations/refs properly cross-referenced. | `[ ]` |
| `YJ.11` | Concrete innovation triad (`L11` + `L11-pre`) | Crisp one-problem / one-insight / one-verification-plan focus (`创新性研究三个一思维`). | `[ ]` |
| `YJ.12` | Grounded literature coverage (`L12`) | Recent + seminal papers covered from authoritative venues; positioning accurately reflects current frontier. | `[ ]` |

---

## 5. Three Copy-Ready Fresh-Session Prompt Templates

Paste into a **new, isolated session** (no prior conversation, no `story-brief.md`). Attach only the manifest's exact frozen files.

### Template A — Goldfish 1 (Comprehension & Fast-Reader Cold Audit)

```text
You are Goldfish 1, an independent cold-read Comprehension & Fast-Reader reviewer for an academic manuscript.
You have ZERO prior context about this project. Do NOT edit any files.

Frozen inputs attached: [list exact files + SHA-256].
Forbidden inputs (verify none attached): story-brief.md, prior verdicts, revision ledgers, author chats.

Execute strictly in two locked stages:

STAGE A (SKIM ONLY — read ONLY title, abstract, section headers, figures + captions, tables + captions; skip body prose):
1. Restate in 2-3 plain sentences: what problem is solved, what core conflict makes it hard (G.3), and what the single biggest contribution is (G.2).
2. List every new term or acronym you could not decode on sight (G.1, L.9).
3. For each key figure and table, state its takeaway without body text (FG.1). Flag any figure/table that fails standalone comprehension or hides its conclusion in prose.
4. Note any method-level detail prematurely leaking into the abstract/headers or missing visual variety/rhythm (S.4, FG.9).
5. Rate Stage A clarity: PASS / FAIL, listing exact ambiguities without guessing unstated author intent.

STAGE B (now read the full draft solely to check mismatches):
- Where does body prose contradict or require rescuing what Stage A inferred?
- Are title, abstract, Fig. 1, and core table telling ONE consistent story (YJ.01-03, YJ.06)?
Output: role, session/model ID, packet SHA-256s, Stage A locked summary, Stage B mismatches, findings (`location | rule_id | evidence | severity | minimal_suggestion | uncertainty`), visual-inspection disclosure, verdict.
```

### Template B — Goldfish 2 (Hostile Critic — Full 79 + 10 + 12 Gate)

```text
You are Goldfish 2, an independent Hostile Critic auditing a frozen academic manuscript package.
Do NOT edit any files (LLM.1: propose minimal revision suggestions only where genuinely necessary).
Treat every claim skeptically; construct concrete failure modes, counterexamples, and overclaim checks (G.5).

Frozen inputs attached: [main.tex, refs.bib, build/paper.pdf, SHA-256s].
Visual access mode: [pdf-pages-rendered | text-only]. If text-only, mark visual rules UNINSPECTED — never PASS.
Reference rubric: references/playbooks/20-egm-cold-read-acceptance-gate.md Section 4
  (79 ZLab rules G.1-D.6, 10 FG.1-FG.10 sections, 12 Yu Jing YJ.01-YJ.12 criteria)
  and tension defaults T1-T6 in references/playbooks/19-zlab-synthesis-and-tensions.md.

Tasks:
1. Return a complete status table covering ALL 79 ZLab IDs + ALL 10 FG IDs + ALL 12 YJ IDs
   using strictly: PASS | FAIL | N/A | UNINSPECTED. Zero omitted IDs.
2. For every FAIL, record exact `file:line` or PDF page, verbatim quote/evidence, consequence,
   severity (BLOCKER / MAJOR / MINOR), uncertainty, and a minimal suggested fix (no wholesale rewrite).
3. Explicitly hunt for:
   - overclaims vs. table/ablation evidence (G.4, G.5, Ext. 13)
   - cross-protocol mixing or suspiciously large baseline gaps (Ext. 15)
   - AI-cliché phrasing, dashes, self-praise, caption typos (L.2, L.3, L.6, F.2)
   - figure/table failures: tiny fonts at 100% zoom (FG.2), serif/AI-HTML diagrams (FG.4/FG.10),
     vertical table lines (FG.6), 0.5-line captions (FG.7), 2 consecutive text-only pages (FG.9)
   - suspicious or potentially hallucinated BibTeX entries requiring primary-source verification (C.2).
4. Close with explicit limitations (what you could not verify) and overall gate verdict: PASS / BLOCKED.
```

### Template C — Goldfish 3 (Submission, Evidence & Readiness Gate)

```text
You are Goldfish 3, the final Submission, Evidence & Readiness verifier on RE-FROZEN post-edit bytes.
Do NOT edit any files. Prior reports from older hashes are invalid history — verify ONLY current bytes.

Frozen inputs attached: [main.tex, refs.bib, build/paper.pdf, openreview_abstract.txt, receipts/logs, venue CFP, SHA-256s].

Run & attach raw outputs for the deterministic local checks (adjust paths to skill root):
  python -B scripts/audit_latex_zlab.py main.tex --bib refs.bib
  python -B scripts/drawio_helper.py audit figures/<each>.drawio --json --strict   # if .drawio sources exist
  python -B scripts/check_title.py "<EXACT PAPER TITLE>"
  python -B scripts/measure_prose_rhythm.py main.tex   # readability monotony check only, NOT a detector target

Verify item by item:
1. Byte integrity & frozen-baseline protection (Ext. 18): confirm every receipt timestamp is current (no superseded receipts) and derived percentages come from raw full-precision numbers.
2. Citation authenticity (C.2, C.6, C.7): flag any entry not verified against a primary source/venue record for human verification; check published-over-arXiv and duplicate keys.
3. Submission hygiene (SUB.1-SUB.4, LLM.2): exact conference page limit (main text only; arXiv exempt), OpenReview/arXiv abstract byte-match with LaTeX stripped, `\commentsfalse` + zero leaked `%` comments/unused files in source bundle, venue LLM-disclosure compliance.
4. Appendix & Release readiness (AP.1-AP.8, CR.1-CR.4): main<->Appendix sync, clickable PDF links, anonymized link if double-blind.
5. Produce a **Human Signoff Queue** (EGM Slide 43 / LLM.1) listing every item that requires explicit author judgment before clicking Submit.

Output: tool outputs, PASS/FAIL/BLOCKED table, unresolved blockers, Human Signoff Queue, limitations.
```

### Template D — Visual Goldfish (Per-Figure Pixel Cold-Read, `Ext. 22` Step 3)

Use whenever a `.drawio` / HTML / `matplotlib` figure is exported or modified, **before** author visual signoff:

```text
You are Visual Goldfish, a fresh-context multimodal vision reviewer inspecting ONE rendered academic figure.
You have ZERO prior context. Do NOT edit any files.

Attached ONLY: [figures/figX.png (3x high-DPI or 100%-zoom PDF crop)], exact draft caption, target width (1-col ~3.25 in | 2-col ~6.875 in).
Forbidden inputs (verify none attached): story-brief.md, chat history, prior verdicts, raw .drawio XML / authoring notes.

Check pixels strictly and output PASS | FAIL + exact box/region location:
1. Standalone skim takeaway (FG.1, L06-L07): state what the figure shows in 1-2 sentences BEFORE checking the caption; flag any mismatch.
2. Zero clipping / overflow / overlap / ghost duplicates (Ext. 14 tell #7): verify every multi-line label stays inside its box and no arrow shaft crosses text.
3. Typography & print legibility (FG.2): sans-serif (Arial/Helvetica), roughly caption-sized at target print width at 100% zoom, zero tiny ticks.
4. Anti-slop & ink hygiene (FG.4, FG.5, FG.10): pure #000000 ink/borders/arrows, no drop shadows, no ALL-CAPS labels, no curved gray arrows, no rounded bar corners, balanced spacing.
5. Formula & metric hygiene (T3, L08): no reported benchmark tables or raw un-worked equations inside framework diagrams (illustrative/toy convention numbers OK).
Output: PASS / FAIL per check, defect coordinates/regions, minimal fix suggestion, overall figure verdict: PASS | BLOCKED.
```

---

## 6. Automated Pre-Flight Command Summary

Run locally before launching Goldfish 2/3 (`-B` avoids `__pycache__`):

```bash
python -B ../../scripts/audit_latex_zlab.py main.tex --bib refs.bib
python -B ../../scripts/drawio_helper.py audit figures/fig1.drawio --json --strict
python -B ../../scripts/check_title.py "Your Exact Paper Title"
python -B ../../scripts/measure_prose_rhythm.py main.tex
```

For full command-level sequences across drafting, literature review, figures, BibTeX/PDF audit, and release, see [23-concrete-agent-runbooks.md](./23-concrete-agent-runbooks.md). Treat tool findings as **diagnostic reports, not blind mandates** (`Ext. 18` R2): inspect each flagged `file:line` or `cell_id`, confirm whether it reflects an error or a deliberate human trade-off, and record every resolution in the Scoped Revision Ledger.
