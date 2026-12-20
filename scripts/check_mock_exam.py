#!/usr/bin/env python3
r"""Check that a mock-test question paper and its solutions booklet describe the same test.

The paper uses assets/latex/mock-exam.tex (``\question{N}{marks}{title}``, ``\subq{a}{marks}``,
``\totalmarks{N}``, ``\papersection{..}``); the solutions use assets/latex/sheet-solutions.tex
(``\qhead{Question N  title}{M marks}`` -- "Problem N", "Q N" and "第N" also work -- a ``qbox`` with the
question text, optional ``\qpart{a}{title}``). The check fails when:

1. questions are not numbered 1..n consecutively in either file, or the two files have different n;
2. a question's marks differ between ``\question`` and ``\qhead``;
3. every ``\subq`` of a question has marks but they do not add up to the question's marks
   (parts give marks to all parts or to none);
4. ``\totalmarks`` is missing or differs from the sum of the question marks;
5. the solutions' ``\qpart`` letters are not exactly the ``\subq`` letters of that question in the paper
   (a split question may also be solved as a whole, with no ``\qpart`` at all);
6. the paper contains answer material: ``\fstep``, ``\vals``, ``\calc``, ``\rub``, ``\trap``, ``\how``,
   ``\kd``, a ``board`` or ``eng`` box, or a label followed by a colon such as 答案：/ 解：/ 答：/
   Answer: / Ans: / Solution: (any case; a label followed only by a blank line such as
   ``Answer: \underline{\hspace{3cm}}`` is a fill-in blank and is allowed); 参考答案 needs no colon;
7. the numbers in a question differ: the multiset of numeric literals in the paper's question body
   must equal that in the solutions' qbox. Marks, part letters, answer-space sizes, layout lengths
   (arguments of ``\vspace``, ``\parbox``, ``\begin{minipage}``, ``\begin{multicols}``, ``\\[4pt]``, a glued
   ``2cm`` or ``0.5\linewidth``), ``\papersection`` headings and a leading question label such as
   ``\textbf{3.}`` are ignored, as are spacing and the difference between ``\frac12`` and ``\frac{1}{2}``.
   This catches a number changed in one file but not the other. Keep a source tag such as
   ``[Sample Test p.2, Q3]`` out of the qbox (put it in the ``\qhead`` title): its numbers would count.
   Cover settings (``\coursecode{MATH 1806}``, ``\examdate{..}``, ``\examid{..}``, ``\instructions{..}`` and the
   other macros of the school cover style) are not question text either, wherever they stand.

Unmarked papers: when no ``\question`` has marks, the paper has no ``\totalmarks`` and no ``\qhead`` carries a
number in its marks argument (e.g. ``{分值未给出}``), rules 2-4 are skipped and the PASS line says so. This is
for a user's sample test that gives no marks; a paper with marks on some questions only still fails.

It cannot check that the answers are right, that the method is the intended one, that words other than
numbers match (minus signs are not compared either), that a multiple-choice question has exactly one
correct option, or that the time and answer space are realistic. Those still need a person or an
independent re-computation.
"""
import argparse
from collections import Counter
import re
import sys
from pathlib import Path

LEAK_MACROS = ("fstep", "vals", "calc", "rub", "trap", "how", "kd")
LEAK_ENVS = ("board", "eng")
# an answer label: any case at the start of a line / \item / \par (optionally bold), or capitalised
# mid-line; "Find all real solutions: ..." in a copied question is not a label
LEAK_WORDS = re.compile(
    r"(?im)(?:^|(?<=\\\\)|(?<=\\item)|(?<=\\par))[ \t]*(?:\\(?:textbf|emph|textit)\{|\{\\bfseries\s*)?"
    r"(?P<w>answers?|ans|solutions?)\}?\s*[:：]"
    r"|(?-i:\b(?P<c>Answers?|Ans|Solutions?|ANSWERS?|SOLUTIONS?))\}?\s*[:：]"
    r"|(?P<z>答案|解答|(?<![\u4e00-\u9fff])[解答])\}?\s*[:：]")
LEAK_ALWAYS = re.compile(r"参考答案")
# what may follow an answer label in a fill-in-the-blank stem
BLANK = re.compile(r"(?:\s|\}|\$)*(?:\\(?:underline|rule|hspace|dotfill|hrulefill|answerspace|answerlines|makebox|_)"
                   r"(?![A-Za-z])|_)")
NUMBER = re.compile(r"\d+(?:\.\d+)?|(?<![A-Za-z])\.\d+")
# a length glued to its unit (2cm, 0.5\linewidth); "1 in 6", "30 cm" in prose stay numbers
UNIT = re.compile(r"(?:\d+(?:\.\d+)?|\.\d+)(?:(?:pt|em|ex|cm|mm|bp|pc|sp)(?![A-Za-z])"
                  r"|\\(?:line|text|column|paper)?(?:width|height)(?![A-Za-z])|\\baselineskip(?![A-Za-z]))")
# commands whose arguments are layout, not question content: name -> number of brace arguments
LAYOUT_CALLS = {"subq": 2, "answerspace": 1, "answerlines": 1, "vspace": 1, "hspace": 1, "needspace": 1,
                "Needspace": 1, "includegraphics": 1, "label": 1, "ref": 1, "eqref": 1, "cite": 1, "color": 1,
                "rule": 2, "setlength": 2, "enlargethispage": 1, "pagebreak": 0, "newpage": 0, "parbox": 1,
                "raisebox": 1, "makebox": 0, "framebox": 0, "papersection": 1}
# cover settings of mock-exam.tex (simple and school cover styles): their numbers are not question numbers
LAYOUT_CALLS.update({name: 1 for name in (
    "coursename", "setname", "examtime", "allowedaids", "providedvalues", "coverstyle", "institution", "examkind",
    "examterm", "coursecode", "coursetitle", "covertitle", "exammode", "examdate", "examid", "examsections",
    "instructors", "practicenote", "instructions", "candidatename", "candidateid", "pointsperrow")})
LAYOUT_CALLS.update({"schoolhead": 3, "schoolfoot": 3, "pointstablelabels": 4})
# environments whose first brace argument is layout
LAYOUT_ENVS = ("minipage", "multicols", "multicols*", "tabular", "tabular*", "tabularx", "array", "wrapfigure")


def strip_comments(text):
    """Drop % comments; a % after an odd number of backslashes is a literal percent sign."""
    return re.sub(r"(?<!\\)((?:\\\\)*)%.*", r"\1", text)


def is_empty_blank(text, pos):
    """True when an answer label at `pos` is followed only by an empty fill-in blank such as
    \\underline{\\hspace{3cm}}; \\underline{$x=\\pm2$} is an answer, not a blank."""
    match = BLANK.match(text, pos)
    if not match:
        return False
    rest = text[match.end():].lstrip()
    if not rest.startswith("{"):
        return True
    depth, end = 0, None
    for i, ch in enumerate(rest):
        depth += ch == "{"
        depth -= ch == "}"
        if depth == 0:
            end = i
            break
    content = rest[1:end] if end else rest[1:]
    content = re.sub(r"\\[A-Za-z]+\*?(?:\{[^{}]*\})?", "", content)
    return not re.search(r"[A-Za-z0-9\u4e00-\u9fff]", content)


def leak_words(text):
    found = {m.group() for m in LEAK_ALWAYS.finditer(text)}
    for match in LEAK_WORDS.finditer(text):
        if not is_empty_blank(text, match.end()):
            word = match.group("w") or match.group("c") or match.group("z")
            found.add(word + ":")
    return sorted(found)


def body(text):
    start = text.find(r"\begin{document}")
    end = text.find(r"\end{document}")
    return text[start if start >= 0 else 0:end if end >= 0 else len(text)]


def group(text, pos):
    """Return (content, end) of the brace group starting at pos (text[pos] == '{')."""
    depth, start = 0, pos
    while pos < len(text):
        if text[pos] == "\\":
            pos += 2
            continue
        depth += {"{": 1, "}": -1}.get(text[pos], 0)
        pos += 1
        if depth == 0:
            return text[start + 1:pos - 1], pos
    raise ValueError(f"unbalanced braces after: {text[start:start + 40]!r}")


def calls(text, name, nargs):
    """Yield (start, end, [args]) for every \\name[opt][opt]{..}{..} with balanced braces."""
    for match in re.finditer(r"\\" + re.escape(name) + r"(?![A-Za-z@])\*?", text):
        pos, args = match.end(), []
        opt = re.match(r"(?:\s*\[[^\]]*\])*", text[pos:])  # any number of optional arguments
        if opt:
            pos += opt.end()
        for _ in range(nargs):
            gap = re.match(r"\s*", text[pos:]).end()
            if pos + gap >= len(text) or text[pos + gap] != "{":
                break
            arg, pos = group(text, pos + gap)
            args.append(arg)
        if len(args) == nargs:
            yield match.start(), pos, args


def drop_calls(text, name, nargs):
    out, last = [], 0
    for start, end, _ in calls(text, name, nargs):
        if start >= last:
            out.append(text[last:start] + " ")
            last = end
    return "".join(out) + text[last:]


def mark_value(raw):
    match = NUMBER.search(raw or "")
    return float(match.group()) if match else None


def fmt(value):
    return f"{value:g}"


def numbers(text, qnum):
    """Multiset of numeric literals in a question's text, ignoring layout and the question label."""
    text = re.sub(r"\\textbf\{\s*(?:Q(?:uestion)?\s*)?" + str(qnum) + r"\s*[.)]?\s*\}", " ", text, count=1)
    text = re.sub(r"\\\\(\*?\[[^\]]*\])?", " ", text)
    for env in LAYOUT_ENVS:
        text = drop_calls(text.replace(r"\begin{" + env + "}", "\\layoutenv" + " "), "layoutenv", 1)
    text = re.sub(r"\\(?:begin|end)\s*\{[^}]*\}(?:\s*\[[^\]]*\])?", " ", text)
    for name, nargs in LAYOUT_CALLS.items():
        text = drop_calls(text, name, nargs)
    text = UNIT.sub(" ", text)
    text = re.sub(r"\\[dt]?frac\s*(\d)\s*(\d)", r" \1 \2 ", text)
    text = re.sub(r"\\[A-Za-z@]+\*?", " ", text)
    found = []
    for literal in NUMBER.findall(text):
        if "." in literal:
            literal = literal.rstrip("0").rstrip(".") or "0"
            literal = ("0" + literal) if literal.startswith(".") else literal
        if "." not in literal:
            literal = str(int(literal))
        found.append(literal)
    return Counter(found)


def regions(text, starts):
    """Split text at the given start offsets: list of (start, end)."""
    bounds = [s for s in starts] + [len(text)]
    return [(bounds[i], bounds[i + 1]) for i in range(len(starts))]


def parse_paper(tex):
    """Return dict with questions [{num, marks, title, parts: [(letter, marks)], text}], total, leaks."""
    full = strip_comments(tex)
    main = body(full)
    # an empty \totalmarks{} (the template's default) means "not given"
    totals = [args[0].strip() for _, _, args in calls(full, "totalmarks", 1) if args[0].strip()]
    found = list(calls(main, "question", 3))
    questions = []
    for (start, end, args), (_, stop) in zip(found, regions(main, [f[0] for f in found])):
        text = main[end:stop]
        parts = [(a[0].strip(), a[1].strip()) for _, _, a in calls(text, "subq", 2)]
        questions.append({"num": args[0].strip(), "marks": args[1].strip(), "title": args[2].strip(),
                          "parts": parts, "text": text})
    first = found[0][0] if found else len(main)
    stray = [a[0].strip() for _, _, a in calls(main[:first], "subq", 2)]
    leaks = []
    for name in LEAK_MACROS:
        if re.search(r"\\" + name + r"(?![A-Za-z@])", main):
            leaks.append("\\" + name)
    for env in LEAK_ENVS:
        if re.search(r"\\begin\{" + env + r"\}", main):
            leaks.append(f"{env} box")
    leaks.extend(leak_words(main))
    return {"questions": questions, "totals": totals, "leaks": leaks, "stray_parts": stray}


def parse_solutions(tex):
    """Return list of {num, label, marks, parts, qbox} for every \\qhead."""
    main = body(strip_comments(tex))
    found = list(calls(main, "qhead", 2))
    out = []
    for (start, end, args), (_, stop) in zip(found, regions(main, [f[0] for f in found])):
        text = main[end:stop]
        num = re.match(r"\s*(?:\\[A-Za-z]+\*?\s*\{?\s*)*(?:Question|Problem|Q|第)\s*(\d+)", args[0])
        box = re.search(r"\\begin\{qbox\}(.*?)\\end\{qbox\}", text, re.S)
        out.append({"num": num.group(1) if num else None, "label": args[0].strip(), "marks": args[1].strip(),
                    "parts": [a[0].strip() for _, _, a in calls(text, "qpart", 2)],
                    "qbox": box.group(1) if box else None})
    return out


def numbering(items, what):
    errors = []
    nums = [item["num"] for item in items]
    if not items:
        return [f"{what}: no questions found"]
    expected = [str(i) for i in range(1, len(items) + 1)]
    if nums != expected:
        errors.append(f"{what}: questions are numbered {', '.join(str(n) for n in nums)}; "
                      f"expected 1..{len(items)} in order")
    return errors


def inspect(paper_tex, solutions_tex):
    """Return (errors, summary) for a paper/solutions pair."""
    paper, sols = parse_paper(paper_tex), parse_solutions(solutions_tex)
    questions, errors = paper["questions"], []
    errors += numbering(questions, "paper (\\question)")
    errors += numbering(sols, "solutions (\\qhead)")
    if questions and sols and len(questions) != len(sols):
        errors.append(f"paper has {len(questions)} questions but the solutions have {len(sols)}")
    if paper["stray_parts"]:
        errors.append(f"paper: \\subq before the first \\question ({', '.join(paper['stray_parts'])})")

    unmarked = (questions and not paper["totals"] and all(not q["marks"] for q in questions)
                and all(mark_value(s["marks"]) is None for s in sols))
    total = 0.0
    for q in questions:
        n, marks = q["num"], mark_value(q["marks"])
        if unmarked:
            if any(m for _, m in q["parts"]):
                errors.append(f"Question {n}: \\subq parts have marks but the question has none")
            continue
        if marks is None:
            errors.append(f"Question {n}: \\question marks {q['marks']!r} is not a number")
            continue
        total += marks
        letters = [letter for letter, _ in q["parts"]]
        repeated = sorted({letter for letter in letters if letters.count(letter) > 1})
        if repeated:
            errors.append(f"Question {n}: part letters repeated in the paper: {', '.join(repeated)}")
        given = [mark_value(m) for _, m in q["parts"] if m]
        if given and len(given) != len(q["parts"]):
            errors.append(f"Question {n}: some \\subq parts have marks and some do not; give all or none")
        elif given and abs(sum(given) - marks) > 1e-9:
            errors.append(f"Question {n}: parts add up to {fmt(sum(given))} marks but the question is worth "
                          f"{fmt(marks)}")

    if unmarked:
        pass
    elif not paper["totals"]:
        errors.append("paper: no \\totalmarks{N}")
    elif len(set(paper["totals"])) > 1:
        errors.append(f"paper: \\totalmarks given more than once ({', '.join(paper['totals'])})")
    else:
        declared = mark_value(paper["totals"][0])
        if declared is None or abs(declared - total) > 1e-9:
            errors.append(f"paper: \\totalmarks{{{paper['totals'][0]}}} but the questions add up to {fmt(total)}")

    if paper["leaks"]:
        errors.append("paper contains answer material: " + ", ".join(paper["leaks"]))

    by_num = {s["num"]: s for s in sols}
    for q in questions:
        n, sol = q["num"], by_num.get(q["num"])
        if sol is None:
            errors.append(f"Question {n}: no \\qhead{{Question {n} ...}} in the solutions")
            continue
        qm, sm = mark_value(q["marks"]), mark_value(sol["marks"])
        if unmarked:
            pass
        elif sm is None:
            errors.append(f"Question {n}: solutions marks {sol['marks']!r} carry no number")
        elif qm is not None and abs(qm - sm) > 1e-9:
            errors.append(f"Question {n}: paper says {fmt(qm)} marks, solutions say {fmt(sm)}")
        letters = {letter for letter, _ in q["parts"]}
        extra = [p for p in dict.fromkeys(sol["parts"]) if p not in letters]
        missing = [p for p, _ in q["parts"] if sol["parts"] and p not in sol["parts"]]
        if extra:
            have = ", ".join(sorted(letters)) if letters else "none"
            errors.append(f"Question {n}: solutions use \\qpart {', '.join(extra)} but the paper's parts are {have}")
        if missing:
            errors.append(f"Question {n}: the paper has part {', '.join(missing)} but the solutions solve only "
                          f"{', '.join(dict.fromkeys(sol['parts']))} with \\qpart")
        if sol["qbox"] is None:
            errors.append(f"Question {n}: the solutions have no qbox with the question text")
            continue
        mine, theirs = numbers(q["text"], n), numbers(sol["qbox"], n)
        if mine != theirs:
            only_p = sorted((mine - theirs).elements(), key=float)
            only_s = sorted((theirs - mine).elements(), key=float)
            errors.append(f"Question {n}: numbers differ between the paper and the solutions' qbox; "
                          f"only in paper: {' '.join(only_p) or '-'}; only in solutions: {' '.join(only_s) or '-'}")
    for s in sols:
        if s["num"] is None:
            errors.append(f"solutions: \\qhead{{{s['label']}}} has no 'Question N' number")
    return errors, {"questions": len(questions), "marks": total, "unmarked": bool(unmarked)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paper", type=Path, help="question paper .tex (assets/latex/mock-exam.tex style)")
    parser.add_argument("solutions", type=Path, help="solutions .tex (assets/latex/sheet-solutions.tex style)")
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")
    args = parser.parse_args(argv)
    try:
        errors, summary = inspect(args.paper.read_text(encoding="utf-8-sig"),
                                  args.solutions.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as error:
        parser.exit(2, f"ERROR: {error}\n")
    if errors:
        print("\n".join("FAIL: " + e for e in errors))
        return 1
    if summary["unmarked"]:
        print(f"PASS: {summary['questions']} questions, no marks given (marks not checked); paper and solutions "
              "agree on numbering, parts and the numbers in each question, and the paper has no answers "
              "(the answers themselves still need review)")
        return 0
    print(f"PASS: {summary['questions']} questions, {fmt(summary['marks'])} marks; paper and solutions agree on "
          "numbering, marks, parts and the numbers in each question, and the paper has no answers "
          "(the answers themselves still need review)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
