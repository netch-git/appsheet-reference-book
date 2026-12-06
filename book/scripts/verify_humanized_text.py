#!/usr/bin/env python3
"""Quantitative and lexical linter enforcing SKILL.md (MASTER PROTOCOL v4.0)."""

from __future__ import annotations

import math
import re
import sys
from pathlib import Path
from typing import NamedTuple


class Violation(NamedTuple):
    line: int
    rule: str
    detail: str


FORBIDDEN_SUBSTRINGS: list[tuple[str, str]] = [
    ("Rule 1-1", "掘り下げ"),
    ("Rule 1-1", "浮き彫りに"),
    ("Rule 1-1", "裏付け"),
    ("Rule 1-1", "育む"),
    ("Rule 1-1", "育み"),
    ("Rule 1-1", "育ん"),
    ("Rule 1-1", "醸成"),
    ("Rule 1-1", "最大限に引き出"),
    ("Rule 1-1", "活用"),
    ("Rule 1-1", "乗り切"),
    ("Rule 1-1", "航海する"),
    ("Rule 1-1", "寄り添"),
    ("Rule 1-1", "整合する"),
    ("Rule 1-1", "としての役割を果た"),
    ("Rule 1-1", "誇る"),
    ("Rule 1-1", "誇り"),
    ("Rule 1-1", "を可能に"),
    ("Rule 1-1", "をもたらす"),
    ("Rule 1-1", "をもたらし"),
    ("Rule 1-1", "に寄与"),
    ("Rule 1-1", "に貢献"),
    ("Rule 1-1", "重要な役割を果た"),
    ("Rule 1-1", "劇的に"),
    ("Rule 1-1", "飛躍的に"),
    ("Rule 1-1", "圧倒的に"),
    ("Rule 1-1", "大幅に"),
    ("Rule 1-1", "大幅な"),
    ("Rule 1-1", "驚くほど"),
    ("Rule 1-1", "目覚ましく"),
    ("Rule 1-1", "極めて重要"),
    ("Rule 1-1", "不可欠"),
    ("Rule 1-1", "要となる"),
    ("Rule 1-1", "多面的"),
    ("Rule 1-1", "包括的"),
    ("Rule 1-1", "多岐にわた"),
    ("Rule 1-1", "画期的"),
    ("Rule 1-1", "革新的"),
    ("Rule 1-1", "シームレス"),
    ("Rule 1-1", "特筆すべき"),
    ("Rule 1-1", "言わずもがな"),
    ("Rule 1-1", "称賛に値"),
    ("Rule 1-1", "道標"),
    ("Rule 1-1", "羅針盤"),
    ("Rule 1-1", "起爆剤"),
    ("Rule 1-1", "触媒"),
    ("Rule 1-1", "礎"),
    ("Rule 1-1", "織りなす"),
    ("Rule 1-1", "織りなし"),
    ("Rule 1-1", "タペストリー"),
    ("Rule 1-1", "光と影"),
    ("Rule 1-1", "表裏一体"),
    ("Rule 1-1", "諸刃の剣"),
    ("Rule 1-1", "展望"),
    ("Rule 1-1", "地平"),
    ("Rule 1-1", "エコシステム"),
    ("Rule 1-1", "シナジー"),
    ("Rule 1-1", "相乗効果"),
    ("Rule 1-2", "結論から言うと"),
    ("Rule 1-2", "結論から言えば"),
    ("Rule 1-2", "ポイントだけ先に言うと"),
    ("Rule 1-2", "視点は鋭い"),
    ("Rule 1-2", "まさに本質的"),
    ("Rule 1-2", "、さらに、"),
    ("Rule 1-2", "、特に、"),
    ("Rule 1-2", "、なお、"),
    ("Rule 1-2", "一概には言えません"),
    ("Rule 1-2", "一概には言えない"),
    ("Rule 1-2", "が期待されます"),
    ("Rule 1-2", "が期待できる"),
    ("Rule 1-2", "の鍵となるでしょう"),
    ("Rule 1-2", "明るい未来"),
    ("Rule 1-2", "が注目されている"),
    ("Layer 3", "私たちは"),
    ("Layer 3", "我々は"),
    ("Layer 3", "彼らは"),
    ("Rule 1-3", "は、"),
    ("Rule 1-3", "ことが可能"),
    ("Rule 1-3", "ことができ"),
    ("Rule 1-3", "いくつかの"),
]

FORBIDDEN_REGEXES: list[tuple[str, str, re.Pattern[str]]] = [
    ("Rule 1-1", "比喩の証", re.compile(r"(?<![認検保論立実公免証])証(?:だ|である|と|に|が|を|。)")),
    ("Rule 1-1", "比喩の鍵", re.compile(r"(?:の鍵|鍵と|鍵を|鍵に|鍵が|鍵は)")),
    ("Rule 1-1", "領域表現", re.compile(r"の領域[にでをは]")),
    ("Rule 1-2", "擬似対立構文", re.compile(r"単なる[^。]{1,30}ではな[いく]")),
    (
        "Layer 3",
        "エッジ禁止フレーズ",
        re.compile(r"(?:^|[。！？])(?:近年[、は]|このように、|以上のことから、|これにより、|本稿では|本稿は|本システムは)"),
    ),
]

BOLD_COLON_BULLET_RE = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+\*\*[^*]+\*\*\s*[:：]")
INITIAL_CONJ_RE = re.compile(
    r"^(?:さらに|また|一方で|具体的には|したがって|つまり|なお|ただし|しかし|そして|そのため|それゆえ|ゆえに|ちなみに|要するに|結果として|加えて|それに対して|対照的に)[、\s]?"
)

INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
URL_RE = re.compile(r"https?://\S+")
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
TABLE_SEP_RE = re.compile(r"^\s*\|?(?:\s*:?-+:?\s*\|)+\s*:?-*:?\s*\|?\s*$")
LIST_ITEM_RE = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+")
HEADING_RE = re.compile(r"^\s*#{1,6}\s+")
HR_RE = re.compile(r"^\s*(?:---+|===+|\*\*\*+)\s*$")
CALLOUT_LABEL_RE = re.compile(r"^\*\*\[[^\]]+\]\*\*\s*")


def strip_comments_preserving_lines(text: str) -> str:
    """Replace HTML comments with the same number of newlines to preserve line indices."""
    def _repl(match: re.Match[str]) -> str:
        return "\n" * match.group(0).count("\n")

    return HTML_COMMENT_RE.sub(_repl, text)


def split_sentences(paragraph: str) -> list[str]:
    """Split Japanese paragraph into sentences on 。！？ outside quotes and parentheses."""
    sentences: list[str] = []
    buf: list[str] = []
    quote_depth = 0
    paren_depth = 0

    for ch in paragraph:
        buf.append(ch)
        if ch in "「『":
            quote_depth += 1
        elif ch in "」』":
            quote_depth = max(0, quote_depth - 1)
        elif ch in "（(":
            paren_depth += 1
        elif ch in "）)":
            paren_depth = max(0, paren_depth - 1)
        elif ch in "。！？" and quote_depth == 0 and paren_depth == 0:
            s = "".join(buf).strip()
            if len(s) >= 2:
                sentences.append(s)
            buf.clear()

    tail = "".join(buf).strip()
    if len(tail) >= 2:
        sentences.append(tail)
    return sentences


def strip_markdown_emphasis_for_length(text: str) -> str:
    """Keep inner code/link text for realistic character count while stripping formatting syntax."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("`", "")
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    return text.strip()


def classify_ending(sentence: str) -> tuple[str, str]:
    """Return (modality_bucket, exact_2char_suffix)."""
    s = sentence.strip()
    suffix2 = s[-2:] if len(s) >= 2 else s
    if s.endswith(("である。", "だ。")):
        return ("dearu_da", suffix2)
    if s.endswith(("です。", "ます。", "ません。", "でした。", "ました。")):
        return ("desu_masu", suffix2)
    if s.endswith("た。"):
        return ("ta", suffix2)
    if s.endswith("？"):
        return ("question", suffix2)
    if s.endswith("！"):
        return ("exclam", suffix2)
    if len(s) >= 2 and s.endswith("。") and s[-2] in "るうくぐすつぬぶむ":
        return ("verb_ru", suffix2)
    return ("taigen", suffix2)


def audit_file(path: Path) -> tuple[bool, list[Violation], dict[str, float | int]]:
    raw_text = path.read_text(encoding="utf-8")
    cleaned_text = strip_comments_preserving_lines(raw_text)
    lines = cleaned_text.splitlines()

    violations: list[Violation] = []
    prose_paragraphs: list[tuple[int, str]] = []

    in_fence = False
    cur_para_lines: list[str] = []
    cur_para_start = 0

    def flush_para() -> None:
        nonlocal cur_para_lines, cur_para_start
        if cur_para_lines:
            joined = "".join(cur_para_lines).strip()
            if joined:
                prose_paragraphs.append((cur_para_start, joined))
            cur_para_lines = []
            cur_para_start = 0

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()

        if stripped.startswith("```"):
            flush_para()
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        if not stripped:
            flush_para()
            continue

        if HR_RE.match(line):
            flush_para()
            continue

        # Scope A: raw non-code bullet check
        if BOLD_COLON_BULLET_RE.match(line):
            violations.append(Violation(idx, "Rule 1-2", f"太字コロン箇条書き: {stripped[:60]}"))

        # Scope A: lexical & syntax checks (skip markdown headings & table separator rows)
        is_heading = bool(HEADING_RE.match(line))
        is_table_sep = bool(TABLE_SEP_RE.match(line))
        if not is_heading and not is_table_sep:
            lex_target = INLINE_CODE_RE.sub("", line)
            lex_target = URL_RE.sub("", lex_target)
            for rule, phrase in FORBIDDEN_SUBSTRINGS:
                if phrase in lex_target:
                    violations.append(
                        Violation(idx, rule, f"禁止表現 '{phrase}' -> {stripped[:70]}")
                    )
            for rule, label, regex in FORBIDDEN_REGEXES:
                if regex.search(lex_target):
                    violations.append(
                        Violation(idx, rule, f"{label} -> {stripped[:70]}")
                    )

        # Scope B segmentation: exclude headings, tables, list items
        if is_heading or is_table_sep or stripped.startswith("|") or LIST_ITEM_RE.match(line):
            flush_para()
            continue

        content_line = line
        if stripped.startswith(">"):
            content_line = re.sub(r"^\s*>\s?", "", line)
            content_line = CALLOUT_LABEL_RE.sub("", content_line)
            if not content_line.strip():
                flush_para()
                continue

        if not cur_para_lines:
            cur_para_start = idx
        cur_para_lines.append(content_line.strip())

    flush_para()

    # Quantitative Scope B analysis
    all_lengths: list[int] = []
    conj_count = 0
    max_40_60_run = 0
    max_dearu_run = 0
    max_desu_run = 0
    max_suffix_run = 0

    for start_line, para in prose_paragraphs:
        norm_para = strip_markdown_emphasis_for_length(para)
        sentences = split_sentences(norm_para)

        run_40_60 = 0
        run_dearu = 0
        run_desu = 0
        run_suffix = 0
        prev_suffix = ""

        for s in sentences:
            slen = len(s)
            all_lengths.append(slen)

            if INITIAL_CONJ_RE.match(s):
                conj_count += 1

            if 40 <= slen <= 60:
                run_40_60 += 1
                max_40_60_run = max(max_40_60_run, run_40_60)
                if run_40_60 == 3:
                    violations.append(
                        Violation(start_line, "Method 2-1", f"40-60文字文が3文連続: {s[:50]}")
                    )
            else:
                run_40_60 = 0

            bucket, suffix2 = classify_ending(s)
            if bucket == "dearu_da":
                run_dearu += 1
                max_dearu_run = max(max_dearu_run, run_dearu)
                if run_dearu == 3:
                    violations.append(
                        Violation(start_line, "Method 2-1", f"「である/だ」3連打: {s[:50]}")
                    )
            else:
                run_dearu = 0

            if bucket == "desu_masu":
                run_desu += 1
                max_desu_run = max(max_desu_run, run_desu)
                if run_desu == 3:
                    violations.append(
                        Violation(start_line, "Method 2-1", f"「です/ます」3連打: {s[:50]}")
                    )
            else:
                run_desu = 0

            if suffix2 and suffix2 == prev_suffix:
                run_suffix += 1
                max_suffix_run = max(max_suffix_run, run_suffix)
                if run_suffix == 3:
                    violations.append(
                        Violation(
                            start_line,
                            "Method 2-1",
                            f"同一語尾 '{suffix2}' 3連打: {s[:50]}",
                        )
                    )
            else:
                run_suffix = 1
                prev_suffix = suffix2

    sent_count = len(all_lengths)
    mean_len = sum(all_lengths) / sent_count if sent_count else 0.0
    variance = (
        sum((x - mean_len) ** 2 for x in all_lengths) / sent_count if sent_count else 0.0
    )
    stdev = math.sqrt(variance)
    cv = (stdev / mean_len) if mean_len > 0 else 0.0
    conj_rate = (conj_count / sent_count) if sent_count else 0.0

    if sent_count > 0 and cv < 0.45:
        violations.append(Violation(0, "Method 2-1", f"文長CV不足: {cv:.3f} < 0.450"))
    if sent_count > 0 and conj_rate > 0.10:
        violations.append(
            Violation(0, "Method 2-1", f"文頭接続詞率超過: {conj_rate * 100:.1f}% > 10.0%")
        )

    stats: dict[str, float | int] = {
        "sentences": sent_count,
        "mean_len": mean_len,
        "stdev": stdev,
        "cv": cv,
        "conj_rate_pct": conj_rate * 100.0,
        "max_40_60_run": max_40_60_run,
        "max_dearu_run": max_dearu_run,
        "max_suffix_run": max_suffix_run,
    }
    return len(violations) == 0, violations, stats


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: verify_humanized_text.py <file.md> [<file2.md> ...]", file=sys.stderr)
        return 2

    all_passed = True
    for raw_path in argv[1:]:
        path = Path(raw_path)
        if not path.is_file():
            print(f"[FAIL] {path}: File not found", file=sys.stderr)
            all_passed = False
            continue

        passed, violations, stats = audit_file(path)
        status = "PASS" if passed else "FAIL"
        print(
            f"[{status}] {path} | "
            f"sentences={stats['sentences']}, "
            f"mean={stats['mean_len']:.1f}, "
            f"CV={stats['cv']:.3f}, "
            f"conj={stats['conj_rate_pct']:.1f}%, "
            f"max40-60={stats['max_40_60_run']}, "
            f"maxDearu={stats['max_dearu_run']}, "
            f"maxSuffix={stats['max_suffix_run']}, "
            f"violations={len(violations)}"
        )
        for v in violations:
            loc = f"L{v.line}" if v.line > 0 else "GLOBAL"
            print(f"  - [{v.rule}] {loc}: {v.detail}")
        if not passed:
            all_passed = False

    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
