#!/usr/bin/env python3
"""Check that worked solutions quote the formula sheet verbatim and point to the right place on it.

Every solution step is written as ``\\fstep{<location>}{<formula copied from the sheet>}``
(see references/formula-sheet-solutions.md). This script checks, for every step:

1. each math segment ``$...$`` of the quoted formula occurs on the sheet, after
   normalising spacing, braces, ``\\dfrac``/``\\tfrac``, highlight/colour/``\\text`` wrappers and
   ``\\underbrace``/``\\overbrace`` labels; text outside ``$...$`` that carries a decimal, an
   ``= 2``-style assignment, an implication or a lookup word must be on the sheet too, and a bare
   number such as ``$1.960$`` is always rejected, so a table lookup like
   ``1-\\alpha=0.95\\Rightarrow c=1.960`` cannot hide in the formula box (it belongs in ``\\vals``);
2. the location names a real sheet heading (``\\hd``, ``\\textbf``, ``\\blk`` or ``\\sd`` by default);
   a by-question-type block (``\\blk{T1. ...}``) may be named by its code alone and without a column;
3. with ``--sheet-pdf``, the "Side N / 第 k 栏" (or "Side N / column k", "第 N 面") label matches
   the page and column where that heading is actually printed.

Solutions that cite two sheets write ``\\fstep{location on sheet 1}{formula}{location on sheet 2}``
(say a by-topic and a by-question-type version). Pass the second sheet with
``--also-sheet sheet2.tex sheet2.pdf``: the first location is checked only against the main sheet,
the third argument only against the second, and the formula must be verbatim on both. With
``--also-sheet`` every step must give the second location (or say it is not on that sheet,
e.g. ``{题型版没有}``).

It cannot judge whether the right formula was chosen or the arithmetic is correct.
"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

WRAPPERS = r"\\(?:HL|B|R|hl|blue|red|text|textrm|mathrm)(?![A-Za-z])"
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
    text = re.sub(r"\\(?:mid|vert)(?![A-Za-z])", "|", text)
    for pattern in (WRAPPERS, SIZERS, SPACES):
        text = re.sub(pattern, "", text)
    return re.sub(r"[\s{}$&]", "", text)


def plain(text):
    """Readable text of a heading: drop math and macros, keep words."""
    text = re.sub(r"\$[^$]*\$", " ", text)
    text = re.sub(r"\\[A-Za-z]+\*?", " ", text)
    return re.sub(r"[\\{}]", " ", text)


def key(text):
    text = unicodedata.normalize("NFKC", plain(text))  # PDF ligatures: "\ufb01" -> "fi", "\ufb00" -> "ff"
    return re.sub(r"[^0-9A-Za-z\u4e00-\u9fff]", "", text).lower()


def macro_calls(text, name, nargs, optional=0):
    """Yield (line, [args]) for every \\name{..}{..} with balanced braces. Up to ``optional`` further
    brace groups are appended when present; like LaTeX's optional ``g`` argument, one may follow after
    spaces and a single line break, but not after a blank line."""
    for match in re.finditer(r"\\" + re.escape(name) + r"(?![A-Za-z])", text):
        pos, args = match.end(), []
        for i in range(nargs + optional):
            gap = re.match(r"\s*" if i < nargs else r"[ \t]*(?:\n[ \t]*)?", text[pos:])
            skip = pos + gap.end()
            if skip >= len(text) or text[skip] != "{":
                break
            arg, pos = group(text, skip)
            args.append(arg)
        if len(args) >= nargs:
            yield text.count("\n", 0, match.start()) + 1, args


def body(text):
    start = text.find(r"\begin{document}")
    return text[start:] if start >= 0 else text


# Inside one $...$, a top-level ",\ ", ";" or \quad joins separate sheet formulas: each piece is checked
# on its own, so two formulas that one sheet prints on one line and the other on two lines both match.
PIECE_JOIN = re.compile(r",\s*\\[ ,;:]|(?<!\\);|\\q?quad(?![A-Za-z])")


def split_top(math):
    depth, cuts = 0, []
    depths = []
    for ch in math:
        depths.append(depth)
        depth += {"{": 1, "}": -1}.get(ch, 0)
    for m in PIECE_JOIN.finditer(math):
        if depths[m.start()] == 0:
            cuts.append(m)
    pieces, last = [], 0
    for m in cuts:
        pieces.append(math[last:m.start()])
        last = m.end()
    pieces.append(math[last:])
    return [p for p in pieces if p.strip()]


def segments(formula):
    found = re.findall(r"\$([^$]+)\$", formula)
    return [piece for seg in (found or [formula]) for piece in split_top(seg)]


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


# A block code such as D1, S2, T10 at the start of a by-question-type block title or a location.
CODE = re.compile(r"\s*([A-Za-z]{1,2}\d{1,2})(?![A-Za-z0-9])")


def block_code(text):
    match = CODE.match(unicodedata.normalize("NFKC", text))
    return match.group(1).upper() if match else None


def find_headings(tail, headings, blocks=()):
    """Sheet headings a location may name: the block (``\\blk``) whose code the label starts with;
    else the longest heading whose words appear in the label; else every heading that starts with
    the label's leading words (a short label can be ambiguous)."""
    code = block_code(tail.lstrip(" /"))
    if code:
        coded = [h for h in blocks if block_code(plain(h)) == code]
        if coded:
            return coded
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

# "Side N / 第 k 栏" or "Side N / column k"; "第 N 面" is the same as "Side N". The column may be left out
# only for a by-question-type block (e.g. "第 2 面 / T1. Stratified: CI").
REF = re.compile(r"(?:Side\s*(\d+)|第\s*(\d+)\s*面)"
                 r"(?:\s*/\s*(?:第\s*([\d\s–\-—,、]+?)\s*栏|col(?:umn)?\.?\s*([\d\s–\-—,]+)))?")
# A second-sheet location that says the formula is not on that sheet.
NOT_ON = re.compile(r"没有|不在|not on|^\s*[—–-]\s*$", re.I)
HEADING_MACROS = "hd,textbf,blk,sd"


def parse_columns(spec):
    numbers = [int(n) for n in re.findall(r"\d+", spec)]
    if len(numbers) == 2 and re.search(r"[–\-—]", spec):
        return set(range(numbers[0], numbers[1] + 1))
    return set(numbers)


def load_sheet(name, tex, pdf, heading_macro, columns):
    sheet = body(tex)
    macros = [m.strip() for m in heading_macro.split(",") if m.strip()]
    found = {m: [args[0] for _, args in macro_calls(sheet, m, 1)] for m in macros}
    headings = list(dict.fromkeys(h for m in macros for h in found[m]))
    if not headings:
        raise ValueError(f"no {heading_macro} headings found in {name}")
    try:
        places = heading_positions(pdf, headings, columns) if pdf else {}
    except Exception as error:  # an unreadable or non-PDF file
        raise ValueError(f"cannot read {pdf}: {error}") from error
    return {"name": name, "norm": norm(sheet), "headings": headings, "places": places,
            "blocks": [h for h in found.get("blk", []) if block_code(plain(h))]}


def check_location(location, sheet, where, errors, several):
    """Check every Side/面 reference of one location against one sheet; True if any resolved."""
    on = f" of {sheet['name']}" if several else ""
    refs = list(REF.finditer(location))
    if not refs:
        errors.append(f"{where}: location {location.strip()!r} lacks 'Side N / 第 k 栏' "
                      "(or 'Side N / column k', '第 N 面' for a block).")
        return False
    resolved = False
    for i, ref in enumerate(refs):
        tail = location[ref.end(): refs[i + 1].start() if i + 1 < len(refs) else len(location)]
        candidates = find_headings(tail, sheet["headings"], sheet["blocks"])
        if not candidates:
            hint = (" (an untitled part below a rule is named by the block above it, e.g. 'X2 下方横线后')"
                    if re.search(r"横线|rule", tail) else "")
            errors.append(f"{where}: location {tail.strip()!r} names no sheet heading{on}.{hint}")
            continue
        side = int(ref.group(1) or ref.group(2))
        spec = ref.group(3) or ref.group(4)
        cols = parse_columns(spec) if spec else None
        if cols is None:  # only a by-question-type block may leave the column out
            candidates = [h for h in candidates if h in sheet["blocks"]]
            if not candidates:
                errors.append(f"{where}: location {(ref.group(0) + tail).strip()!r} gives no column ('第 k 栏'); "
                              "only a by-question-type block such as 'T1.' may leave it out.")
                continue
        resolved = True
        located = [(h, sheet["places"][h]) for h in candidates if h in sheet["places"]]
        if located and not any(page == side and (cols is None or column in cols) for _, (page, column) in located):
            heading, (page, column) = located[0]
            errors.append(f"{where}: {plain(heading).split(':')[0].strip()!r} is printed on Side {page}, "
                          f"column {column}{on}, not Side {side}" + (f" / column {sorted(cols)}." if cols else "."))
    return resolved


def check_formula(formula, sheet, where, errors, several):
    on = f" ({sheet['name']})" if several else ""
    for seg in segments(formula):
        n = norm(seg)
        if re.fullmatch(r"[\d.,]+", n):  # a bare table entry, even one printed on the sheet
            errors.append(f"{where}: formula box holds a bare number: ${seg.strip()}${LOOKUP_HINT}")
        elif len(n) >= 2 and n not in sheet["norm"]:
            hint = LOOKUP_HINT if VALUE.search(seg) else ""
            errors.append(f"{where}: formula not on the sheet verbatim{on}: ${seg.strip()}${hint}")
    stray = [p.strip() for p in re.split(JOINERS, formula)
             if p and VALUE.search(p) and norm(p) not in sheet["norm"]]
    if stray:
        errors.append(f"{where}: text in the formula box is not on the sheet{on}: {' … '.join(stray)}{LOOKUP_HINT}")


def inspect(sheet_tex, solutions, macro="fstep", heading_macro=HEADING_MACROS, sheet_pdf=None, columns=4,
            more_sheets=()):
    """Check every step. ``more_sheets`` is a list of (name, tex, pdf-or-None) for solutions that also
    cite a second sheet in the step macro's optional third argument."""
    primary = load_sheet("sheet", sheet_tex, sheet_pdf, heading_macro, columns)
    extra = [load_sheet(name, tex, pdf, heading_macro, columns) for name, tex, pdf in more_sheets]
    several = bool(extra)
    errors, steps, unchecked = [], 0, 0
    for name, text in solutions:
        text = re.sub(r"(?<!\\)%.*", "", text)  # drop comments, keep line numbers
        for line, args in macro_calls(text, macro, 2, optional=1):
            steps += 1
            where, found = f"{name}:{line}", []
            check_location(args[0], primary, where, found, several)
            check_formula(args[1], primary, where, found, several)
            if len(args) > 2 and not extra:
                unchecked += 1
            elif len(args) > 2 and not (NOT_ON.search(args[2]) and not REF.search(args[2])):
                # the second location may name any of the extra sheets; the formula must be on one it names
                named = []
                for sheet in extra:
                    trial = []
                    if check_location(args[2], sheet, where, trial, several):
                        named.append((sheet, trial))
                if not named:
                    check_location(args[2], extra[0], where, found, several)
                else:
                    sheet, trial = min(named, key=lambda pair: len(pair[1]))
                    found.extend(trial)
                    check_formula(args[1], sheet, where, found, several)
            elif len(args) == 2 and extra:
                found.append(f"{where}: no location on {' / '.join(s['name'] for s in extra)}: add it as the "
                             "third argument (or write that it is not on that sheet, e.g. {题型版没有}).")
            errors.extend(dict.fromkeys(found))
    return errors, {"steps": steps, "unchecked_second": unchecked,
                    "headings": len(primary["headings"]) + sum(len(s["headings"]) for s in extra),
                    "located": len(primary["places"]) + sum(len(s["places"]) for s in extra)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("sheet", type=Path, help="formula sheet .tex")
    parser.add_argument("solutions", type=Path, nargs="+", help="solution .tex files using the step macro")
    parser.add_argument("--sheet-pdf", type=Path, help="compiled sheet, to check Side/column labels")
    parser.add_argument("--also-sheet", type=Path, nargs="+", action="append", default=[], metavar=("TEX", "PDF"),
                        help="the second sheet cited in the step macro's third argument (its .tex, optionally its "
                             ".pdf); put it after the positional arguments")
    parser.add_argument("--columns", type=int, default=4, help="columns per side (default 4)")
    parser.add_argument("--macro", default="fstep", help="step macro taking {location}{formula} (default fstep)")
    parser.add_argument("--heading-macro", default=HEADING_MACROS,
                        help=f"comma-separated sheet heading macros (default {HEADING_MACROS})")
    for stream in (sys.stdout, sys.stderr):  # Chinese labels and help text must not crash a narrow console
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")
    args = parser.parse_args(argv)
    for extra in args.also_sheet:
        if len(extra) > 2 or extra[0].suffix.lower() != ".tex" or (len(extra) == 2 and extra[1].suffix.lower() != ".pdf"):
            parser.error("--also-sheet takes a .tex and optionally its .pdf, after the positional arguments")
    try:
        read = lambda p: p.read_text(encoding="utf-8-sig")
        more = [(extra[0].name, read(extra[0]), extra[1] if len(extra) > 1 else None) for extra in args.also_sheet]
        errors, totals = inspect(read(args.sheet), [(p.name, read(p)) for p in args.solutions],
                                 args.macro, args.heading_macro, args.sheet_pdf, args.columns, more)
    except (OSError, ValueError) as error:
        parser.exit(2, f"ERROR: {error}\n")
    if totals["steps"] == 0:
        print(f"FAIL: no \\{args.macro}{{location}}{{formula}} steps found")
        return 1
    note = (f"\nNOTE: {totals['unchecked_second']} second-sheet locations were not checked; "
            "pass that sheet with --also-sheet." if totals["unchecked_second"] else "")
    if errors:
        print("FAIL\n" + "\n".join("- " + e for e in errors) + note)
        return 1
    pdfs = args.sheet_pdf or any(len(extra) > 1 for extra in args.also_sheet)
    located = f"; {totals['located']}/{totals['headings']} headings located in the PDF" if pdfs else ""
    print(f"PASS: {totals['steps']} steps quote the sheet verbatim and name real headings{located} "
          f"(choice of formula and arithmetic still need review){note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
