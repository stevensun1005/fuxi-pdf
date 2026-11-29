#!/usr/bin/env python3
"""Check that every knowledge point on every slide is claimed by a lecture section.

Input: a JSON list of slides. Each slide has ``original_page``, ``slide_points``
([{id, kind, text}]) and ``walkthrough`` sections ``[heading, body, [point ids]]``
(or ``{"heading", "body", "points"}``). This checks claiming, length bounds and
that equations sit in board (formula) blocks rather than prose; it cannot judge
whether an explanation is correct or clear.
"""
import argparse
import json
import re
from pathlib import Path

# An equation in prose: a relation sign, or digits joined by an arithmetic operator.
EQUATION = re.compile(r"[=≈≠≤≥]|\d\s*[×÷*/^]\s*\(?\d")
INLINE_CODE = re.compile(r"`[^`]*`")
KINDS = {"title", "bullet", "definition", "formula", "figure", "table", "code",
         "example", "emphasis", "note", "meta"}


def section_parts(section):
    if isinstance(section, dict):
        return section.get("heading", ""), section.get("body", ""), section.get("points", [])
    if isinstance(section, (list, tuple)) and len(section) in (2, 3):
        heading, body, *rest = section
        return heading, body, rest[0] if rest else []
    raise ValueError("section must be [heading, body, points?] or an object")


def inspect(slides, min_chars=60, inventory=None, source=None, max_chars=300, max_free=200, allow_inline_math=False):
    if not isinstance(slides, list) or not slides:
        raise ValueError("Content must be a non-empty JSON list of slides.")
    errors, totals = [], {"slides": 0, "points": 0, "claimed": 0}
    pages = []
    for slide in slides:
        page = slide.get("original_page")
        where = f"page {page}"
        pages.append(page)
        totals["slides"] += 1
        points = slide.get("slide_points") or []
        if not points:
            errors.append(f"{where}: no slide_points; list every knowledge point before writing.")
            continue
        kinds, seen = {}, set()
        for point in points:
            pid, kind = point.get("id"), point.get("kind")
            if not pid or not str(point.get("text", "")).strip():
                errors.append(f"{where}: every point needs id and text.")
                continue
            if pid in seen:
                errors.append(f"{where}: repeated point id {pid}.")
            if kind not in KINDS:
                errors.append(f"{where}: point {pid} has invalid kind {kind!r}.")
            seen.add(pid)
            kinds[pid] = kind
        claimed, spent = set(), {}
        for section in slide.get("walkthrough", []):
            heading, body, ids = section_parts(section)
            unknown = [i for i in ids if i not in kinds]
            if unknown:
                errors.append(f"{where}: section {heading!r} claims unknown point(s) {', '.join(unknown)}.")
            substantive = [i for i in ids if kinds.get(i) not in (None, "meta")]
            length = len("".join(str(body).split()))
            if substantive and length < min_chars * len(substantive):
                errors.append(f"{where}: section {heading!r} gives {length} chars for "
                              f"{len(substantive)} substantive point(s); need >= {min_chars} each.")
            if substantive:
                for i in substantive:
                    spent[i] = spent.get(i, 0) + length / len(substantive)
            elif length > max_free:
                errors.append(f"{where}: section {heading!r} claims no substantive point but has {length} chars; "
                              f"keep openings and closings <= {max_free}.")
            if not allow_inline_math and EQUATION.search(INLINE_CODE.sub("", str(body))):
                errors.append(f"{where}: section {heading!r} writes an equation in prose; move it to a board block.")
            claimed.update(i for i in ids if i in kinds)
        for i, used in spent.items():
            if used > max_chars:
                errors.append(f"{where}: point {i} gets {round(used)} chars of prose; keep it <= {max_chars} "
                              "(cut repetition, move derivations to a board block).")
        missing = [pid for pid in kinds if pid not in claimed]
        if missing:
            errors.append(f"{where}: point(s) not lectured: {', '.join(missing)}.")
        totals["points"] += len(kinds)
        totals["claimed"] += len(kinds) - len(missing)
    if inventory is not None:
        count = inventory.get(source) if source else (next(iter(inventory.values())) if len(inventory) == 1 else None)
        if type(count) is not int:
            raise ValueError("Pass --source naming one inventory entry.")
        expected = set(range(1, count + 1))
        for label, diff in [("Missing page", expected - set(pages)), ("Unexpected page", set(pages) - expected)]:
            errors.extend(f"{label}: {p}" for p in sorted(diff, key=str))
        if len(pages) != len(set(pages)):
            errors.append("Repeated original_page entries.")
    return errors, totals


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("content", type=Path)
    parser.add_argument("--min-chars", type=int, default=60,
                        help="minimum non-space characters per substantive point claimed by a section (default 60)")
    parser.add_argument("--max-chars", type=int, default=300,
                        help="maximum prose characters per substantive point, across sections (default 300)")
    parser.add_argument("--max-free", type=int, default=200,
                        help="maximum characters for a section that claims no substantive point (default 200)")
    parser.add_argument("--allow-inline-math", action="store_true",
                        help="do not require equations to be in board blocks")
    parser.add_argument("--inventory", type=Path, help="JSON object: source ID -> actual page count")
    parser.add_argument("--source", help="inventory key for this content file")
    args = parser.parse_args(argv)
    try:
        slides = json.loads(args.content.read_text(encoding="utf-8-sig"))
        inventory = json.loads(args.inventory.read_text(encoding="utf-8-sig")) if args.inventory else None
        errors, totals = inspect(slides, args.min_chars, inventory, args.source, args.max_chars,
                                 args.max_free, args.allow_inline_math)
    except (OSError, ValueError, AttributeError, TypeError) as error:
        parser.exit(2, f"ERROR: {error}\n")
    if errors:
        print("FAIL\n" + "\n".join("- " + e for e in errors))
        return 1
    print(f"PASS: {totals['slides']} slides; {totals['claimed']}/{totals['points']} points lectured "
          "(claiming, length and board formulas only; correctness still needs review against the original slides)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
