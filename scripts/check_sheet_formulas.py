#!/usr/bin/env python3
"""Check that worked solutions quote the formula sheet verbatim and point to the right place on it.

Every solution step is written as ``\\fstep{<location>}{<formula copied from the sheet>}``
(see references/formula-sheet-solutions.md). This script checks, for every step:

1. each math segment ``$...$`` of the quoted formula occurs on the sheet, after
   normalising spacing, braces, ``\\dfrac``/``\\tfrac``, highlight/colour wrappers and
   ``\\underbrace``/``\\overbrace`` labels; text outside ``$...$`` that carries a decimal, an
   ``= 2``-style assignment, an implication or a lookup word must be on the sheet too, and a bare
   number such as ``$1.960$`` is always rejected, so a table lookup like
   ``1-\\alpha=0.95\\Rightarrow c=1.960`` cannot hide in the formula box (it belongs in ``\\vals``);
2. the location names a real sheet heading (``\\hd{...}`` by default);
3. with ``--sheet-pdf``, the "Side N / 第 k 栏" (or "Side N / column k") label matches the
   page and column where that heading is actually printed.

It cannot judge whether the right formula was chosen or the arithmetic is correct.
"""
import argparse
import re
import sys
from pathlib import Path

WRAPPERS = r"\\(?:HL|B|R|hl|blue|red)(?![A-Za-z])"
SIZERS = r"\\(?:displaystyle|textstyle|scriptstyle|left|right|[bB]igg?[lr]?|middle|limits|nolimits)(?![A-Za-z])"
SPACES = (r"\\[hv]space\*?\{[^}]*\}|\\(?:par|newline|linebreak|quad|qquad|enspace|thinspace|medspace|thickspace"
          r"|nobreak|allowbreak)(?![A-Za-z])|\\[,;:! ]|~")


def group(text, pos):
    """Return (content, end) of the brace group or single token starting at pos."""
    if pos >= len(text):
        return "", pos
    if text[pos] != "{":
        return text[pos], pos + 1
    depth, start = 0, pos
    while pos < len(text):
        if text[pos] == "\\":
            pos += 2
            continue
        depth += {"{": 1, "}": -1}.get(text[pos], 0)
        pos += 1
        if depth == 0:
            break
    return text[start + 1:pos - 1], pos


def drop_brace_labels(text):
    r"""\underbrace{X}_{label} and \overbrace{X}^{label} -> X: the label is an annotation, not the formula."""
    out, pos = [], 0
    for match in re.finditer(r"\\(?:under|over)brace(?![A-Za-z])\s*", text):
        if match.start() < pos:
            continue
        out.append(text[pos:match.start()])
        body, pos = group(text, match.end())
        rest = re.match(r"\s*[_^]\s*", text[pos:])
        if rest:
            _, pos = group(text, pos + rest.end())
        out.append(drop_brace_labels(body))
    return "".join(out) + text[pos:]


def norm(text):
    text = re.sub(r"(?<!\\)%.*", "", text)
    text = drop_brace_labels(text)
    text = re.sub(r"\\\\(\[[^\]]*\])?", "", text)
    text = re.sub(r"\\[dt]frac(?![A-Za-z])", r"\\frac", text)
    for pattern in (WRAPPERS, SIZERS, SPACES):
        text = re.sub(pattern, "", text)
    return re.sub(r"[\s{}$&]", "", text)


def plain(text):
    """Readable text of a heading: drop math and macros, keep words."""
    text = re.sub(r"\$[^$]*\$", " ", text)
    text = re.sub(r"\\[A-Za-z]+\*?", " ", text)
    return re.sub(r"[\\{}]", " ", text)


def key(text):
    return re.sub(r"[^0-9A-Za-z\u4e00-\u9fff]", "", plain(text)).lower()


def macro_calls(text, name, nargs):
    """Yield (line, [args]) for every \\name{..}{..} with balanced braces."""
    for match in re.finditer(r"\\" + re.escape(name) + r"(?![A-Za-z])", text):
        pos, args = match.end(), []
        for _ in range(nargs):
            while pos < len(text) and text[pos] in " \t\n":
                pos += 1
            if pos >= len(text) or text[pos] != "{":
                break
            depth, start = 0, pos
            while pos < len(text):
                if text[pos] == "\\":
                    pos += 2
                    continue
                depth += {"{": 1, "}": -1}.get(text[pos], 0)
                pos += 1
                if depth == 0:
                    break
            args.append(text[start + 1:pos - 1])
        if len(args) == nargs:
            yield text.count("\n", 0, match.start()) + 1, args


def body(text):
    start = text.find(r"\begin{document}")
    return text[start:] if start >= 0 else text


def segments(formula):
    found = re.findall(r"\$([^$]+)\$", formula)
    return found or [formula]


def head_key(heading):
    """Key of the words a heading starts with (before any math)."""
    return key(heading.split("$")[0])


def heading_positions(pdf, headings, columns):
    """Map heading -> (page, column) using the printed sheet; bold text is preferred."""
    from pypdf import PdfReader
    chunks = []
    for page_no, page in enumerate(PdfReader(str(pdf)).pages, 1):
        found = []

        def visit(text, cm, tm, font, size):
            if text.strip():
                name = str((font or {}).get("/BaseFont", ""))
                found.append([page_no, cm[4] + tm[4], key(text), bool(re.search(r"Bold|bx|Black|Heavy", name))])

        page.extract_text(visitor_text=visit)
        if found:
            width = float(page.mediabox.width)
            margin = min(c[1] for c in found)
            pitch = (width - 2 * margin) / columns
            for c in found:
                c[1] = min(columns, int((c[1] - margin + 3) / pitch) + 1)
            chunks.extend(found)
    places = {}
    for heading in headings:
        prefix = head_key(heading)[:24]
        if len(prefix) < 3:
            continue
        for bold_only in (True, False):
            hit = next((c for c in chunks if (c[3] or not bold_only) and c[2].startswith(prefix)), None)
            if hit:
                places[heading] = (hit[0], hit[1])
                break
    return places


def find_headings(tail, headings):
    """Sheet headings a location may name: the longest heading whose words appear in the label,
    else every heading that starts with the label's leading words (a short label can be ambiguous)."""
    tail_key = key(tail)
    exact = [h for h in headings if len(head_key(h)) >= 3 and head_key(h) in tail_key]
    if exact:
        return [max(exact, key=lambda h: len(head_key(h)))]
    words = key(re.split(r"[一-鿿（，；,;]", tail.lstrip(" /"), maxsplit=1)[0])
    if len(words) < 4:
        return []
    return [h for h in headings if head_key(h).startswith(words)]


# Signs of a value written into the formula box: a decimal, "= 2"-style assignment, a full-width digit,
# an implication or a lookup word.
VALUE = re.compile(r"\d?\.\d|(?:[=≈＝:：]|\\approx)\s*[0-9０-９]|[０-９]|\\Rightarrow|\\implies|⇒|查表|look\s*up",
                   re.I)
# Where text outside $...$ may be split: each piece between joiners must be on the sheet by itself.
JOINERS = (r"\$[^$]*\$|[;；,，]|\\\\|\\[hv]space\*?\{[^}]*\}"
           r"|\\(?:par|newline|linebreak|quad|qquad)(?![A-Za-z])")
LOOKUP_HINT = (" (if this is a looked-up or plugged-in value, put it in \\vals{...}: the formula box holds only"
               " what the sheet prints)")

REF = re.compile(r"Side\s*(\d+)\s*/\s*(?:第\s*([\d\s–\-—,、]+?)\s*栏|col(?:umn)?\.?\s*([\d\s–\-—,]+))")


def parse_columns(spec):
    numbers = [int(n) for n in re.findall(r"\d+", spec)]
    if len(numbers) == 2 and re.search(r"[–\-—]", spec):
        return set(range(numbers[0], numbers[1] + 1))
    return set(numbers)


def inspect(sheet_tex, solutions, macro="fstep", heading_macro="hd,textbf", sheet_pdf=None, columns=4):
    sheet = body(sheet_tex)
    sheet_norm = norm(sheet)
    headings = list(dict.fromkeys(args[0] for name in heading_macro.split(",")
                                  for _, args in macro_calls(sheet, name.strip(), 1)))
    if not headings:
        raise ValueError(f"no {heading_macro} headings found in the sheet")
    places = heading_positions(sheet_pdf, headings, columns) if sheet_pdf else {}
    errors, steps = [], 0
    for name, text in solutions:
        text = re.sub(r"(?<!\\)%.*", "", text)  # drop comments, keep line numbers
        for line, (location, formula) in macro_calls(text, macro, 2):
            steps += 1
            where = f"{name}:{line}"
            for seg in segments(formula):
                if re.fullmatch(r"[\d.,]+", norm(seg)):  # a bare table entry, even one printed on the sheet
                    errors.append(f"{where}: formula box holds a bare number: ${seg.strip()}${LOOKUP_HINT}")
                elif len(norm(seg)) >= 2 and norm(seg) not in sheet_norm:
                    hint = LOOKUP_HINT if VALUE.search(seg) else ""
                    errors.append(f"{where}: formula not on the sheet verbatim: ${seg.strip()}${hint}")
            stray = [p.strip() for p in re.split(JOINERS, formula)
                     if p and VALUE.search(p) and norm(p) not in sheet_norm]
            if stray:
                errors.append(f"{where}: text in the formula box is not on the sheet: {' … '.join(stray)}{LOOKUP_HINT}")
            refs = list(REF.finditer(location))
            if not refs:
                errors.append(f"{where}: location {location!r} lacks 'Side N / 第 k 栏' (or 'Side N / column k').")
                continue
            for i, ref in enumerate(refs):
                tail = location[ref.end(): refs[i + 1].start() if i + 1 < len(refs) else len(location)]
                candidates = find_headings(tail, headings)
                if not candidates:
                    errors.append(f"{where}: location {tail.strip()!r} names no sheet heading.")
                    continue
                side, cols = int(ref.group(1)), parse_columns(ref.group(2) or ref.group(3))
                located = [places[h] for h in candidates if h in places]
                if located and not any(page == side and column in cols for page, column in located):
                    page, column = located[0]
                    errors.append(f"{where}: {plain(candidates[0]).split(':')[0].strip()!r} is printed on "
                                  f"Side {page}, column {column}, not Side {side} / column {sorted(cols)}.")
    return errors, {"steps": steps, "headings": len(headings), "located": len(places)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("sheet", type=Path, help="formula sheet .tex")
    parser.add_argument("solutions", type=Path, nargs="+", help="solution .tex files using the step macro")
    parser.add_argument("--sheet-pdf", type=Path, help="compiled sheet, to check Side/column labels")
    parser.add_argument("--columns", type=int, default=4, help="columns per side (default 4)")
    parser.add_argument("--macro", default="fstep", help="step macro taking {location}{formula} (default fstep)")
    parser.add_argument("--heading-macro", default="hd,textbf",
                        help="comma-separated sheet heading macros (default hd,textbf)")
    for stream in (sys.stdout, sys.stderr):  # Chinese labels and help text must not crash a narrow console
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")
    args = parser.parse_args(argv)
    try:
        read = lambda p: p.read_text(encoding="utf-8-sig")
        errors, totals = inspect(read(args.sheet), [(p.name, read(p)) for p in args.solutions],
                                 args.macro, args.heading_macro, args.sheet_pdf, args.columns)
    except (OSError, ValueError) as error:
        parser.exit(2, f"ERROR: {error}\n")
    if totals["steps"] == 0:
        print(f"FAIL: no \\{args.macro}{{location}}{{formula}} steps found")
        return 1
    if errors:
        print("FAIL\n" + "\n".join("- " + e for e in errors))
        return 1
    located = f"; {totals['located']}/{totals['headings']} headings located in the PDF" if args.sheet_pdf else ""
    print(f"PASS: {totals['steps']} steps quote the sheet verbatim and name real headings{located} "
          "(choice of formula and arithmetic still need review)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
