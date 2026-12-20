#!/usr/bin/env python3
"""Deterministic LaTeX and BibTeX audit script based on ZLab Writing & Figure Guides.

Checks 13 rules (6 families: L, F, S, C, FG, SUB) (stdlib only, Python 3):
  L.2, L.5, L.6, L.8, L.10, F.2, F.6, S.12, C.6, C.7, C.8, FG.6, SUB.3.

Usage:
  python -B scripts/audit_latex_zlab.py main.tex [--bib refs.bib] [--json] [--strict]
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from typing import Any

# Verbatim-like environments skipped completely for prose/structure checks.
SKIP_ENVS = ("verbatim", "verbatim*", "lstlisting", "minted")
MATH_ENVS = (
    "equation", "equation*",
    "align", "align*",
    "gather", "gather*",
    "multline", "multline*",
    "eqnarray", "eqnarray*",
    "alignat", "alignat*",
    "flalign", "flalign*",
)

CITE_CMD_RE = re.compile(r"\\cite(?:p|t|alp|alt|author|year|num)?\*?(?![A-Za-z])")
CITE_SPACE_RE = re.compile(r"(?<=[^\s~(\[{])\\cite(?:p|t|alp|alt|author|year|num)?\*?(?=[{\[])")

L2_RE = re.compile(r"(?<![A-Za-z0-9-])(novel|critical|great|obviously|first|best)(?![A-Za-z0-9-])", re.IGNORECASE)
L5_RE = re.compile(r"\b(commonly assumed|widely believed|it is well known)\b", re.IGNORECASE)
L6_RE = re.compile(
    r"\b(delv(?:e|es|ed|ing)|underscor(?:e|es|ed|ing)|tapestry|tapestries|"
    r"testament|pivotal|paramount|meticulous(?:ly)?|realms?)\b",
    re.IGNORECASE,
)
L8_RE = re.compile(
    r"\b(?:isn|don|won|can|doesn|didn|aren|wasn|weren|haven|hasn|couldn|shouldn|wouldn)['\u2019]t\b|"
    r"\b(?:it|that|there)['\u2019]s\b|"
    r"\b(?:we|they)['\u2019]re\b|"
    r"\bwe['\u2019]ve\b|"
    r"\bI['\u2019]m\b",
    re.IGNORECASE,
)
L10_BAD_ABBR_RE = re.compile(r"(?<![A-Za-z.])(?:eg|ie)\.(?![A-Za-z])", re.IGNORECASE)
L10_NO_COMMA_RE = re.compile(r"(?<![A-Za-z])(?:e\.g\.|i\.e\.)(?!,|\},)", re.IGNORECASE)
L10_NO_DOT_RE = re.compile(r"(?<![A-Za-z])(?:e\.g|i\.e)(?!\.)(?=[\s,}\)]|$)", re.IGNORECASE)

F2_EM_RE = re.compile(r"(?<!-)(---)(?!-)|\u2014")
F2_SPACED_EN_RE = re.compile(r"(?<!\d)\s+(--|\u2013)\s+(?!\d)")

F6_PCT_RE = re.compile(r"\d+\.\d{2,}\\?%")

SEC_RE = re.compile(r"\\(section|subsection|subsubsection)\*?(?:\[[^\]]*\])?\{")
BEGIN_ENV_RE = re.compile(r"\\begin\{([A-Za-z*]+)\}")
END_ENV_RE = re.compile(r"\\end\{([A-Za-z*]+)\}")

TABULAR_BEGIN_RE = re.compile(r"\\begin\{tabular\*?\}")
TABULARX_BEGIN_RE = re.compile(r"\\begin\{tabularx\}")
MULTICOL_RE = re.compile(r"\\multicolumn\s*\{[^}]*\}\s*\{")

DEF_LINE_RE = re.compile(
    r"^\s*\\(?:newcommand|renewcommand|providecommand|DeclareMathOperator|"
    r"newcolumntype|definecolor|def|edef|gdef|xdef|let)\b"
)
IFCOMMENTS_MACRO_RE = re.compile(
    r"\\(?:newcommand|renewcommand|providecommand)\s*\*?\s*\{\\([A-Za-z]+)\}[^{]*\{[^}]*\\ifcomments\b"
)
SUB3_COMMENTSTRUE_RE = re.compile(r"\\commentstrue(?![A-Za-z])")
SUB3_DIRECT_MACRO_RE = re.compile(r"\\(?:comments|todo|fixme|authorcomment)(?![A-Za-z])", re.IGNORECASE)
SUB3_TODO_RE = re.compile(r"\b(?:TODO|FIXME)\b")
SUB3_AUTHOR_COMMENT_RE = re.compile(r"^\s*%+\s*\[[A-Z]{2,5}:")


def split_comment(line: str) -> tuple[str, str, int | None]:
    """Split a LaTeX line into (code, comment, comment_start_idx).

    Single-pass scanner that preserves escaped percent signs (\\%), inline
    \\verb*?<delim>...<delim> spans, and literal % inside balanced \\url{...}
    or \\href{...} targets.
    """
    n = len(line)
    i = 0
    while i < n:
        ch = line[i]
        if ch == "\\":
            # Inline \verb / \verb* spans (must not match \verbatim, \verbose, etc.)
            if line.startswith("\\verb", i):
                after = i + 5
                starred = after < n and line[after] == "*"
                if starred:
                    after += 1
                if after < n and (starred or not line[after].isalpha()):
                    delim = line[after]
                    close = line.find(delim, after + 1)
                    if close != -1:
                        i = close + 1
                        continue
            # \url{...} and \href{...} first argument (literal % allowed)
            m_url = re.match(r"\\(?:url|href)(?![A-Za-z])", line[i:])
            if m_url:
                j = skip_ws(line, i + m_url.end())
                res = read_balanced_braces(line, j)
                if res is not None:
                    i = res[1] + 1
                    continue
            # Escaped character (e.g., \%, \\, \{)
            i += 2
            continue
        if ch == "%":
            return line[:i], line[i:], i
        i += 1
    return line, "", None


def read_balanced_braces(text: str, open_idx: int) -> tuple[str, int] | None:
    """Given text[open_idx] == '{', return (inside_text, close_idx) or None."""
    if open_idx >= len(text) or text[open_idx] != "{":
        return None
    depth = 0
    i = open_idx
    while i < len(text):
        ch = text[i]
        if ch == "\\":
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return text[open_idx + 1 : i], i
        i += 1
    return None


def skip_ws(text: str, idx: int) -> int:
    while idx < len(text) and text[idx].isspace():
        idx += 1
    return idx


def skip_optional_bracket(text: str, idx: int) -> int:
    while True:
        j = skip_ws(text, idx)
        if j >= len(text) or text[j] != "[":
            return idx
        depth = 0
        i = j
        matched = False
        while i < len(text):
            ch = text[i]
            if ch == "\\":
                i += 2
                continue
            if ch == "[":
                depth += 1
            elif ch == "]":
                depth -= 1
                if depth == 0:
                    idx = i + 1
                    matched = True
                    break
            i += 1
        if not matched:
            return idx


def blank_span(chars: list[str], start: int, end: int) -> None:
    for i in range(max(0, start), min(len(chars), end)):
        if chars[i] != "\n":
            chars[i] = " "


def mask_command_args(
    text: str,
    cmd_names: tuple[str, ...],
    n_args: int = 1,
    has_opt: bool = True,
    keep_cmd: bool = False,
) -> str:
    """Mask command arguments (preserving newlines and character offsets)."""
    pattern = re.compile(r"\\(?:" + "|".join(re.escape(c) for c in cmd_names) + r")\*?(?![A-Za-z])")
    chars = list(text)
    pos = 0
    while True:
        m = pattern.search(text, pos)
        if not m:
            break
        start = m.start()
        idx = m.end()
        if has_opt:
            idx = skip_optional_bracket(text, idx)
        end = idx
        for _ in range(n_args):
            idx2 = skip_ws(text, idx)
            res = read_balanced_braces(text, idx2)
            if res is None:
                break
            _, close_idx = res
            idx = close_idx + 1
            end = idx
        if keep_cmd:
            blank_span(chars, m.end(), end)
        else:
            blank_span(chars, start, end)
        pos = max(end, m.end())
    return "".join(chars)


def mask_verb_inline(text: str) -> str:
    """Mask \\verb*?<delim>...<delim> spans while preserving offsets."""
    chars = list(text)
    pattern = re.compile(r"\\verb\*?")
    pos = 0
    while True:
        m = pattern.search(text, pos)
        if not m:
            break
        d_idx = m.end()
        if d_idx >= len(text):
            break
        starred = m.group(0).endswith("*")
        if not starred and text[d_idx].isalpha():
            pos = m.end()
            continue
        delim = text[d_idx]
        close = text.find(delim, d_idx + 1)
        if close == -1:
            break
        # Do not cross newlines for \verb
        nl = text.find("\n", d_idx + 1, close)
        if nl != -1:
            pos = m.end()
            continue
        blank_span(chars, m.start(), close + 1)
        pos = close + 1
    return "".join(chars)


def mask_inline_math(text: str) -> str:
    """Mask $$...$$, $...$, \\(...\\), and \\[...\\] while preserving offsets."""
    chars = list(text)
    n = len(text)
    i = 0
    while i < n:
        ch = text[i]
        if ch == "\\":
            if i + 1 < n and text[i + 1] == "(":
                end = text.find(r"\)", i + 2)
                if end != -1:
                    blank_span(chars, i, end + 2)
                    i = end + 2
                    continue
            if i + 1 < n and text[i + 1] == "[":
                end = text.find(r"\]", i + 2)
                if end != -1:
                    blank_span(chars, i, end + 2)
                    i = end + 2
                    continue
            i += 2
            continue
        if ch == "$":
            if i + 1 < n and text[i + 1] == "$":
                j = i + 2
                while j < n - 1:
                    if text[j] == "\\":
                        j += 2
                        continue
                    if text[j] == "$" and text[j + 1] == "$":
                        blank_span(chars, i, j + 2)
                        i = j + 2
                        break
                    j += 1
                else:
                    i += 2
                continue
            j = i + 1
            while j < n:
                if text[j] == "\\":
                    j += 2
                    continue
                if text[j] == "$":
                    blank_span(chars, i, j + 1)
                    i = j + 1
                    break
                if text[j] == "\n" and j + 1 < n and text[j + 1] == "\n":
                    i += 1
                    break
                j += 1
            else:
                i += 1
            continue
        i += 1
    return "".join(chars)


def mask_environments(text: str, env_names: tuple[str, ...]) -> str:
    """Blank out bodies (and tags) of named LaTeX environments."""
    chars = list(text)
    stack: list[tuple[str, int]] = []
    token_re = re.compile(r"\\(begin|end)\{([A-Za-z*]+)\}")
    for m in token_re.finditer(text):
        kind, env = m.group(1), m.group(2)
        if env not in env_names:
            continue
        if kind == "begin":
            stack.append((env, m.start()))
        elif kind == "end":
            for k in range(len(stack) - 1, -1, -1):
                if stack[k][0] == env:
                    _, start = stack[k]
                    del stack[k:]
                    if not stack:
                        blank_span(chars, start, m.end())
                    break
    return "".join(chars)


def has_unescaped_pipe(spec: str) -> bool:
    """Return True if a tabular column spec contains an unescaped '|'."""
    i = 0
    n = len(spec)
    while i < n:
        ch = spec[i]
        if ch == "\\":
            i += 2
            continue
        if ch in ("@", "!", ">", "<"):
            j = skip_ws(spec, i + 1)
            res = read_balanced_braces(spec, j)
            if res is not None:
                i = res[1] + 1
                continue
        if ch == "{":
            res = read_balanced_braces(spec, i)
            if res is not None:
                i = res[1] + 1
                continue
        if ch == "|":
            return True
        i += 1
    return False


def line_of_offset(line_starts: list[int], offset: int) -> int:
    """Convert 0-based char offset to 1-based line number."""
    lo, hi = 0, len(line_starts) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if line_starts[mid] <= offset:
            lo = mid + 1
        else:
            hi = mid - 1
    return hi + 1


def build_line_starts(text: str) -> list[int]:
    starts = [0]
    for i, ch in enumerate(text):
        if ch == "\n":
            starts.append(i + 1)
    return starts


def add_finding(
    findings: list[dict[str, Any]],
    file_path: str,
    line: int,
    rule_id: str,
    severity: str,
    message: str,
) -> None:
    findings.append(
        {
            "file": file_path,
            "line": line,
            "rule_id": rule_id,
            "severity": severity,
            "message": message,
        }
    )


def audit_tex(tex_path: pathlib.Path) -> list[dict[str, Any]]:
    raw = tex_path.read_text(encoding="utf-8")
    raw = raw.replace("\r\n", "\n").replace("\r", "\n")
    raw_lines = raw.split("\n")
    fname = str(tex_path)
    findings: list[dict[str, Any]] = []

    # Step 1: Strip % comments FIRST so commented % \begin{verbatim} ... % \end{verbatim}
    # never blanks live prose between them. Keep raw comments for SUB.3 only.
    code_lines: list[str] = []
    raw_comments: list[str] = []
    comment_starts: list[int | None] = []
    for line in raw_lines:
        code, comment, c_idx = split_comment(line)
        code_lines.append(code)
        raw_comments.append(comment)
        comment_starts.append(c_idx)

    # Mask real (uncommented, non-\verb) verbatim/lstlisting/minted environments.
    code_full = "\n".join(code_lines)
    code_verb_masked_for_env = mask_verb_inline(code_full)
    env_mask_full = mask_environments(code_verb_masked_for_env, SKIP_ENVS)
    code_no_skip_chars = list(code_full)
    for i, (orig_ch, masked_ch) in enumerate(zip(code_verb_masked_for_env, env_mask_full)):
        if orig_ch != masked_ch and masked_ch == " ":
            code_no_skip_chars[i] = " "
    code_no_skip = "".join(code_no_skip_chars)
    code_no_skip_lines = code_no_skip.split("\n")

    # Discover inline author-comment macros defined via \ifcomments (outside verbatim).
    custom_comment_macros: set[str] = set()
    for code in code_no_skip_lines:
        for m in IFCOMMENTS_MACRO_RE.finditer(code):
            custom_comment_macros.add(m.group(1))

    custom_macro_re = (
        re.compile(r"\\(?:" + "|".join(re.escape(m) for m in sorted(custom_comment_macros)) + r")(?![A-Za-z])")
        if custom_comment_macros
        else None
    )

    # Lines wholly blanked by a real (uncommented) SKIP_ENVS block.
    in_skip_env_line: list[bool] = [
        (code_no_skip_lines[idx] != code_lines[idx] and code_no_skip_lines[idx].strip() == "")
        for idx in range(len(raw_lines))
    ]

    # Step 2: Check lines for SUB.3 and raw-text F.6 (handles unescaped 81.23%).
    code_no_verb = mask_verb_inline(code_no_skip)
    code_no_verb_lines = code_no_verb.split("\n")

    # Mask URL/href target so F.6 doesn't trigger on e.g. URL encoding.
    f6_clean = mask_command_args(code_no_verb, ("url", "label", "ref", "includegraphics", "input", "include"), n_args=1)
    f6_clean = mask_command_args(f6_clean, ("href",), n_args=1, keep_cmd=False)
    f6_lines = f6_clean.split("\n")

    has_begin_doc = any(re.search(r"\\begin\{document\}", ln) for ln in code_no_verb_lines)
    in_preamble = has_begin_doc
    begin_doc_line: int | None = None
    begin_doc_end_col: int = 0
    if has_begin_doc:
        for i, ln in enumerate(code_no_verb_lines):
            md = re.search(r"\\begin\{document\}", ln)
            if md:
                begin_doc_line = i
                begin_doc_end_col = md.end()
                break

    for idx, raw_line in enumerate(raw_lines):
        lineno = idx + 1
        if in_skip_env_line[idx]:
            continue
        code = code_no_skip_lines[idx]
        code_nv = code_no_verb_lines[idx]
        comment = raw_comments[idx]
        c_idx = comment_starts[idx]

        if in_preamble and begin_doc_line == idx:
            in_preamble = False

        # SUB.3: active \commentstrue (never flags \commentsfalse)
        if SUB3_COMMENTSTRUE_RE.search(code_nv):
            add_finding(
                findings, fname, lineno, "SUB.3", "warn",
                "Active \\commentstrue found; switch to \\commentsfalse or remove before submission.",
            )

        # SUB.3: TODO / FIXME in raw comments or uncommented code
        if comment and (SUB3_TODO_RE.search(comment) or SUB3_AUTHOR_COMMENT_RE.search(comment)):
            add_finding(
                findings, fname, lineno, "SUB.3", "warn",
                f"Leftover comment/TODO in LaTeX source: {comment.strip()[:80]}",
            )
        elif SUB3_TODO_RE.search(code_nv):
            add_finding(
                findings, fname, lineno, "SUB.3", "warn",
                "Leftover TODO/FIXME marker in LaTeX body.",
            )

        # SUB.3: \comments, \todo, \fixme, \authorcomment (not inside definition lines)
        if not DEF_LINE_RE.match(code):
            dm = SUB3_DIRECT_MACRO_RE.search(code_nv)
            if dm:
                add_finding(
                    findings, fname, lineno, "SUB.3", "warn",
                    f"Leftover author-comment macro `{dm.group(0)}` found.",
                )
            elif custom_macro_re:
                cm = custom_macro_re.search(code_nv)
                if cm:
                    add_finding(
                        findings, fname, lineno, "SUB.3", "warn",
                        f"Leftover inline author-comment macro `{cm.group(0)}` found.",
                    )

        # F.6: overly precise percentages (\d+\.\d{2,}\% or unescaped \d+\.\d{2,}%)
        if not in_preamble and not DEF_LINE_RE.match(code):
            f6_line = f6_lines[idx]
            if begin_doc_line == idx:
                f6_line = (" " * begin_doc_end_col) + f6_line[begin_doc_end_col:]
            for pm in F6_PCT_RE.finditer(f6_line):
                add_finding(
                    findings, fname, lineno, "F.6", "warn",
                    f"Overly precise percentage `{pm.group(0)}`; consider rounding to 1 decimal place.",
                )
            # Also catch unescaped % right after \d+\.\d{2,} at the comment boundary.
            if c_idx is not None and c_idx > 0:
                tail_check = re.search(r"(\d+\.\d{2,})%$", raw_line[: c_idx + 1])
                if tail_check:
                    # Ensure \d+\.\d{2,} wasn't masked out in f6_line (e.g., URL/verb/preamble).
                    prefix_start = tail_check.start(1)
                    if f6_line[prefix_start : c_idx] == raw_line[prefix_start : c_idx]:
                        add_finding(
                            findings, fname, lineno, "F.6", "warn",
                            f"Overly precise percentage `{tail_check.group(0)}`; consider rounding to 1 decimal place (and escaping `\\%`).",
                        )

    # Step 3: Build masked prose string (preserving exact offsets & newlines).
    no_cite_keys_text = mask_command_args(
        code_no_verb,
        ("cite", "citep", "citet", "citealp", "citealt", "citeauthor", "citeyear", "citenum"),
        n_args=1,
        keep_cmd=True,
    )
    cite_presence_text = mask_command_args(
        no_cite_keys_text,
        ("url", "label", "href"),
        n_args=1,
    )
    prose = mask_environments(code_no_verb, MATH_ENVS)
    prose = mask_inline_math(prose)
    prose = mask_command_args(
        prose,
        (
            "url", "label", "ref", "eqref", "pageref", "autoref", "cref", "Cref",
            "includegraphics", "input", "include", "bibliography", "bibliographystyle",
            "usepackage", "documentclass", "definecolor", "color", "textcolor",
            "cite", "citep", "citet", "citealp", "citealt", "citeauthor", "citeyear", "citenum",
        ),
        n_args=1,
    )
    # For \href{url}{display}, mask only the first (URL) argument.
    prose = mask_command_args(prose, ("href",), n_args=1)

    prose_lines = prose.split("\n")
    cite_presence_lines = cite_presence_text.split("\n")
    line_starts = build_line_starts(code_no_verb)

    # Start checking on the \begin{document} line itself (blanking up through \begin{document})
    # so prose immediately after \begin{document} is not skipped.
    body_start_line = begin_doc_line if begin_doc_line is not None else 0

    # Step 4: Check C.8, L.2, L.5, L.6, L.8, L.10, F.2 line by line.
    for idx in range(body_start_line, len(prose_lines)):
        lineno = idx + 1
        raw_code = code_no_skip_lines[idx]
        if DEF_LINE_RE.match(raw_code):
            continue
        p_line = prose_lines[idx]
        c_line = mask_command_args(code_no_verb_lines[idx], ("url", "label", "href"), n_args=1)
        cite_presence_line = cite_presence_lines[idx]
        if begin_doc_line == idx:
            pad = " " * begin_doc_end_col
            p_line = pad + p_line[begin_doc_end_col:]
            c_line = pad + c_line[begin_doc_end_col:]
            cite_presence_line = pad + cite_presence_line[begin_doc_end_col:]

        # C.8: missing space before \cite / \citep / \citet
        for cm in CITE_SPACE_RE.finditer(c_line):
            add_finding(
                findings, fname, lineno, "C.8", "warn",
                f"Missing space or `~` before `{cm.group(0)}`.",
            )

        # L.2: self-congratulatory adjectives
        for m in L2_RE.finditer(p_line):
            add_finding(
                findings, fname, lineno, "L.2", "warn",
                f"Self-congratulatory or subjective word `{m.group(0)}`; replace with concrete, neutral phrasing.",
            )

        # L.5: uncited "commonly assumed" / "widely believed" / "it is well known"
        for m in L5_RE.finditer(p_line):
            same_line_cited = bool(CITE_CMD_RE.search(cite_presence_line))
            next_line_cited = False
            if idx + 1 < len(code_no_skip_lines) and code_no_skip_lines[idx + 1].strip():
                next_line_cited = bool(CITE_CMD_RE.search(cite_presence_lines[idx + 1]))
            if not (same_line_cited or next_line_cited):
                add_finding(
                    findings, fname, lineno, "L.5", "warn",
                    f"Uncited consensus claim `{m.group(0)}`; add a citation or rephrase.",
                )

        # L.6: AI clichés
        for m in L6_RE.finditer(p_line):
            add_finding(
                findings, fname, lineno, "L.6", "warn",
                f"AI-sounding cliché `{m.group(0)}`; use plain, specific wording.",
            )

        # L.8: English contractions
        for m in L8_RE.finditer(p_line):
            add_finding(
                findings, fname, lineno, "L.8", "warn",
                f"Contraction `{m.group(0)}`; expand to full formal form.",
            )

        # L.10: malformed e.g. / i.e.
        for m in L10_BAD_ABBR_RE.finditer(p_line):
            add_finding(
                findings, fname, lineno, "L.10", "warn",
                f"Malformed abbreviation `{m.group(0)}`; use `e.g.,` or `i.e.,` with both periods and a trailing comma.",
            )
        for m in L10_NO_COMMA_RE.finditer(p_line):
            add_finding(
                findings, fname, lineno, "L.10", "warn",
                f"Missing comma after `{m.group(0)}`; write `{m.group(0)},`.",
            )
        for m in L10_NO_DOT_RE.finditer(p_line):
            add_finding(
                findings, fname, lineno, "L.10", "warn",
                f"Missing period in `{m.group(0)}`; write `{m.group(0)}.,`.",
            )

        # F.2: em-dashes and suspicious spaced en-dashes
        for m in F2_EM_RE.finditer(p_line):
            add_finding(
                findings, fname, lineno, "F.2", "warn",
                f"Em-dash `{m.group(0)}` in prose; remove or rewrite into separate clauses.",
            )
        for m in F2_SPACED_EN_RE.finditer(p_line):
            add_finding(
                findings, fname, lineno, "F.2", "warn",
                f"Spaced dash `{m.group(1)}` in prose; remove unless needed for a numeric range.",
            )

    # Step 5: S.12 (\subsubsection usage or \section with exactly 1 \subsection).
    cur_sec: tuple[int, str, int] | None = None
    for idx in range(body_start_line, len(code_no_verb_lines)):
        raw_code = code_no_verb_lines[idx]
        if DEF_LINE_RE.match(raw_code):
            continue
        lineno = idx + 1
        for m in SEC_RE.finditer(raw_code):
            level = m.group(1)
            res = read_balanced_braces(raw_code, m.end() - 1)
            title = res[0].strip() if res else ""
            if level == "section":
                if cur_sec is not None and cur_sec[2] == 1:
                    add_finding(
                        findings, fname, cur_sec[0], "S.12", "warn",
                        f"Section `{cur_sec[1]}` contains exactly 1 \\subsection; remove heading or add another.",
                    )
                cur_sec = (lineno, title, 0)
            elif level == "subsection":
                if cur_sec is not None:
                    cur_sec = (cur_sec[0], cur_sec[1], cur_sec[2] + 1)
            elif level == "subsubsection":
                add_finding(
                    findings, fname, lineno, "S.12", "warn",
                    f"Avoid \\subsubsection (`{title}`); use \\paragraph{{}} instead.",
                )
    if cur_sec is not None and cur_sec[2] == 1:
        add_finding(
            findings, fname, cur_sec[0], "S.12", "warn",
            f"Section `{cur_sec[1]}` contains exactly 1 \\subsection; remove heading or add another.",
        )

    # Step 6: FG.6 (unescaped vertical bars `|` in tabular column specs).
    for pattern, n_skip_args in ((TABULAR_BEGIN_RE, 0), (TABULARX_BEGIN_RE, 1)):
        for m in pattern.finditer(code_no_verb):
            idx = skip_optional_bracket(code_no_verb, m.end())
            for _ in range(n_skip_args):
                idx = skip_ws(code_no_verb, idx)
                skip_res = read_balanced_braces(code_no_verb, idx)
                if skip_res is None:
                    idx = -1
                    break
                idx = skip_res[1] + 1
            if idx < 0:
                continue
            if m.group(0).startswith(r"\begin{tabular*}"):
                idx = skip_ws(code_no_verb, idx)
                skip_res = read_balanced_braces(code_no_verb, idx)
                if skip_res is None:
                    continue
                idx = skip_res[1] + 1
            idx = skip_ws(code_no_verb, idx)
            spec_res = read_balanced_braces(code_no_verb, idx)
            if spec_res is None:
                continue
            spec, _ = spec_res
            if has_unescaped_pipe(spec):
                lineno = line_of_offset(line_starts, m.start())
                add_finding(
                    findings, fname, lineno, "FG.6", "warn",
                    f"Vertical bar `|` in tabular column spec `{{{spec}}}`; remove vertical rules.",
                )

    for m in MULTICOL_RE.finditer(code_no_verb):
        spec_res = read_balanced_braces(code_no_verb, m.end() - 1)
        if spec_res is not None and has_unescaped_pipe(spec_res[0]):
            lineno = line_of_offset(line_starts, m.start())
            add_finding(
                findings, fname, lineno, "FG.6", "warn",
                f"Vertical bar `|` in \\multicolumn spec `{{{spec_res[0]}}}`; remove vertical rules.",
            )

    findings.sort(key=lambda f: (f["file"], f["line"], f["rule_id"]))
    return findings


def parse_bib_entries(text: str) -> list[dict[str, Any]]:
    """Minimal balanced-brace BibTeX parser returning entries with line numbers.

    Skips % comments outside entries (and between fields at depth 1) and ignores
    backslash-escaped braces/quotes (\\{, \\}, \\") during brace scanning.
    """
    line_starts = build_line_starts(text)
    entries: list[dict[str, Any]] = []
    n = len(text)
    i = 0
    while i < n:
        ch0 = text[i]
        if ch0 == "%":
            nl = text.find("\n", i)
            i = n if nl == -1 else nl + 1
            continue
        if ch0 != "@":
            i += 1
            continue
        at = i
        m = re.match(r"@([A-Za-z]+)\s*([{(])", text[at:])
        if not m:
            i = at + 1
            continue
        entry_type = m.group(1).lower()
        opener = m.group(2)
        closer = "}" if opener == "{" else ")"
        start_body = at + m.end()
        depth = 1
        in_quote = False
        j = start_body
        while j < n and depth > 0:
            ch = text[j]
            if ch == "\\":
                j += 2
                continue
            if ch == "%" and depth == 1 and not in_quote:
                nl = text.find("\n", j)
                j = n if nl == -1 else nl + 1
                continue
            if ch == '"' and depth == 1:
                in_quote = not in_quote
                j += 1
                continue
            if not in_quote:
                if ch == opener:
                    depth += 1
                elif ch == closer:
                    depth -= 1
            j += 1
        if depth != 0:
            break
        body = text[start_body : j - 1]
        entry_line = line_of_offset(line_starts, at)
        if entry_type in ("comment", "preamble", "string"):
            i = j
            continue
        comma = body.find(",")
        if comma == -1:
            i = j
            continue
        key = body[:comma].strip()
        fields_text = body[comma + 1 :]
        fields_base = start_body + comma + 1
        fields: dict[str, tuple[str, int]] = {}

        k = 0
        fn = len(fields_text)
        while k < fn:
            while k < fn:
                if fields_text[k].isspace() or fields_text[k] == ",":
                    k += 1
                elif fields_text[k] == "%":
                    nl = fields_text.find("\n", k)
                    k = fn if nl == -1 else nl + 1
                else:
                    break
            if k >= fn:
                break
            fm = re.match(r"([A-Za-z][A-Za-z0-9_-]*)\s*=", fields_text[k:])
            if not fm:
                k += 1
                continue
            fname = fm.group(1).lower()
            fline = line_of_offset(line_starts, fields_base + k)
            k += fm.end()
            while k < fn and fields_text[k].isspace():
                k += 1
            if k >= fn:
                break
            if fields_text[k] == "{":
                res = read_balanced_braces(fields_text, k)
                if res is None:
                    break
                val, close_idx = res
                k = close_idx + 1
            elif fields_text[k] == '"':
                p = k + 1
                bdepth = 0
                while p < fn:
                    ch = fields_text[p]
                    if ch == "\\":
                        p += 2
                        continue
                    if ch == "{":
                        bdepth += 1
                    elif ch == "}":
                        bdepth = max(0, bdepth - 1)
                    elif ch == '"' and bdepth == 0:
                        break
                    p += 1
                val = fields_text[k + 1 : p]
                k = p + 1
            else:
                p = k
                while p < fn and fields_text[p] not in ",\n":
                    p += 1
                val = fields_text[k:p].strip()
                k = p
            fields[fname] = (val.strip(), fline)

        entries.append(
            {
                "type": entry_type,
                "key": key,
                "line": entry_line,
                "fields": fields,
            }
        )
        i = j
    return entries


def audit_bib(bib_path: pathlib.Path) -> list[dict[str, Any]]:
    raw = bib_path.read_text(encoding="utf-8")
    raw = raw.replace("\r\n", "\n").replace("\r", "\n")
    fname = str(bib_path)
    findings: list[dict[str, Any]] = []
    entries = parse_bib_entries(raw)

    seen_keys: dict[str, int] = {}
    banned_inproc_fields = ("pages", "volume", "editor", "address")

    for entry in entries:
        key = entry["key"]
        norm_key = key.lower()
        eline = entry["line"]
        etype = entry["type"]
        fields = entry["fields"]

        # C.7: duplicate BibTeX keys
        if norm_key in seen_keys:
            add_finding(
                findings, fname, eline, "C.7", "error",
                f"Duplicate BibTeX key `{key}` (first defined on line {seen_keys[norm_key]}).",
            )
        else:
            seen_keys[norm_key] = eline

        # C.6: disallowed fields inside @inproceedings
        if etype == "inproceedings":
            for bf in banned_inproc_fields:
                if bf in fields:
                    _, fline = fields[bf]
                    add_finding(
                        findings, fname, fline, "C.6", "warn",
                        f"Remove `{bf}` field from @inproceedings entry `{key}`.",
                    )

        # C.6: arXiv-only @article entries
        if etype == "article":
            journal_val = fields["journal"][0].lower() if "journal" in fields else ""
            archive_val = fields["archiveprefix"][0].lower() if "archiveprefix" in fields else ""
            has_eprint = "eprint" in fields
            is_arxiv_journal = bool(re.search(r"\b(arxiv|corr)\b", journal_val))
            is_arxiv_only = is_arxiv_journal or (not journal_val and (archive_val == "arxiv" or has_eprint))
            if is_arxiv_only:
                add_finding(
                    findings, fname, eline, "C.6", "warn",
                    f"arXiv-only @article entry `{key}`; check if a published venue version exists.",
                )

    findings.sort(key=lambda f: (f["file"], f["line"], f["rule_id"]))
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit LaTeX (.tex) and optional BibTeX (.bib) against ZLab Writing & Figure Guide rules."
    )
    parser.add_argument("tex_file", help="Path to main .tex file")
    parser.add_argument("--bib", help="Optional path to .bib file", default=None)
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--strict", action="store_true", help="Return exit code 1 if any finding is reported")
    args = parser.parse_args(argv)

    tex_path = pathlib.Path(args.tex_file)
    if not tex_path.is_file():
        print(f"Error: .tex file not found: {tex_path}", file=sys.stderr)
        return 2

    findings = audit_tex(tex_path)

    if args.bib is not None:
        bib_path = pathlib.Path(args.bib)
        if not bib_path.is_file():
            print(f"Error: .bib file not found: {bib_path}", file=sys.stderr)
            return 2
        findings.extend(audit_bib(bib_path))

    if args.json:
        print(json.dumps(findings, ensure_ascii=False, indent=2))
    else:
        for f in findings:
            print(f"{f['file']}:{f['line']}: [{f['severity']}] {f['rule_id']}: {f['message']}")
        if not findings:
            print("0 findings.")

    if args.strict and findings:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
