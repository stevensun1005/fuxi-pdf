<p align="center">
  <img src="docs/assets/banner.svg" alt="fuxi-pdf: slide walkthroughs, compact formula sheets and detailed exam references" width="100%">
</p>

<h1 align="center">fuxi-pdf · 复习pdf</h1>

<p align="center"><strong>Understand the slides. Turn the essentials into printable references.</strong></p>

<p align="center">
  <a href="https://github.com/stevensun1005/fuxi-pdf/actions/workflows/validate.yml"><img src="https://github.com/stevensun1005/fuxi-pdf/actions/workflows/validate.yml/badge.svg" alt="Validate skill"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/skill_%26_code-MIT-26705d" alt="Skill and code: MIT"></a>
  <a href="references/sources.md"><img src="https://img.shields.io/badge/course_demos-CC_BY--NC--SA_4.0-26705d" alt="Course demos: CC BY-NC-SA 4.0"></a>
  <img src="https://img.shields.io/badge/for-Codex_%C2%B7_Claude_Code-173e36" alt="For Codex and Claude Code">
</p>

<p align="center">
  <a href="README.md">中文</a> ·
  <a href="#examples">Examples</a> ·
  <a href="#install">Install</a> ·
  <a href="#use">Use</a> ·
  <a href="#license-and-attribution">License</a>
</p>

**fuxi-pdf is a skill for AI coding agents** (it works in Codex and Claude Code). Give it PDF/PPTX slides, a textbook or exam instructions, and you get review PDFs that cite the original pages, plus editable `.tex` / `.typ` sources and a source ledger so you can keep revising. It is not standalone software: the agent reads the material and writes the explanations; this repository supplies the method, templates and checking scripts.

## Three outputs

| Output | For when you need | What it looks like | Example |
| --- | --- | --- | --- |
| **Slide walkthrough** | to know what every slide is really saying | the original slide on top, a point-by-point lecture below; every figure, formula and example is covered, and maths is written as blackboard steps. Tall pages for screen reading by default; ask for A4 or Letter to print | [15-page PDF](examples/output/slide-walkthrough.pdf) |
| **Formula sheet** | a one- or two-page exam aid | one page or both sides, dense multi-column, three colours; can be formulas-only, organised by topic or by question type, in plain and highlighted versions | [one page](examples/compact-math/cheatsheet.pdf) · [exam sheet](examples/formula-sheet/formula-sheet.pdf) |
| **Detailed reference** | systematic review or an open-book exam | organised by concept, keeping reasoning, comparisons, examples and answer phrasing; optional contents and index | [18-page PDF](examples/output/exam-reference.pdf) |

Ask for one and you get only that one; you can also ask for several. It can also make a full review pack (three booklets plus a course map), chapter notes (concepts, formulas, methods, worked examples, practice, review), practice sets, and mock tests: a question paper with no answers plus separate solutions, with the number of questions, time and total marks you choose. If you already have a sample test or past paper from your instructor, it can just write worked solutions for it. When there is a formula sheet, each solution step first copies the formula exactly as printed on the sheet, says where it is, then substitutes the numbers.

The question paper is laid out like a school exam paper by default (photo box and userid box, a questions-points table, userid and "Page n of N" on every page, blank answer space; see [mock-exam.pdf](examples/formula-sheet/mock-exam.pdf)). Give it the cover or a few pages of your school's exam (photo, PDF or a past paper) and it adjusts the cover, running header and footer and page numbers to that format element by element, without the crest or a real exam id, with this skill's QR code (it scans to this repo) where the official QR code sits, and with a visible practice marker. The name on covers and footers comes only from a name you give, or else the name and user ID printed on your own exam or sample test; otherwise it stays blank. It is never guessed from accounts, file paths or earlier sessions, and no real names go into the public repo. Every formula, symbol and variable, including complexities, probabilities and sets on CS cheatsheets, is typeset as LaTeX math, e.g. $O(n\log n)$, $\sum_i x_i$, $x\le y$, never as plain text such as `O(n log n)`, `x^2` or `<=`.

Outputs that are not taken into the exam (walkthroughs, review packs, notes, practice sets, mock tests and solutions) carry a small QR code on the cover that links to this repository; formula sheets and the detailed reference do not. You can ask for it to be removed; see the [FAQ](#faq).

## Examples

All examples come from public MIT OpenCourseWare courses. They are independently written study material, not official answers. The example guides they link to are in Chinese.

### Walkthrough + detailed reference · MIT 6.033 Lecture 14 (fault tolerance and RAID)

15 slides → a 15-page Chinese walkthrough (all 116 slide points covered) and an 18-page Chinese–English reference (7 concepts, 14 original short-answer questions, 5 appendices, contents and index).

| Walkthrough · slide 12: RAID 4 | Reference · page 4: availability arithmetic |
| --- | --- |
| ![Walkthrough preview](docs/assets/walkthrough.png) | ![Bilingual reference preview](docs/assets/exam-reference.png) |

[Slides](examples/input/demo-slides.pdf) · [Walkthrough](examples/output/slide-walkthrough.pdf) · [Reference](examples/output/exam-reference.pdf) · [Example guide](examples/README.md)

### Formula sheets · MIT 18.06SC Linear Algebra

**One-page cheatsheet**: 21 lecture summaries on one landscape Letter page, 20 topics, English-first with Chinese on 4 hard points.
[PDF](examples/compact-math/cheatsheet.pdf) · [Sources and what was cut](examples/compact-math/README.md)

![English-first one-page linear algebra cheatsheet](examples/compact-math/preview-english.png)

**Formulas-only exam sheet**: the same material laid out by topic (15 topics) and by question type (13 blocks, each holding the formulas for one kind of question in solving order), each in a plain and a highlighted version. A 6-question, 32-mark mock test goes with them: a question paper with no answers, and solutions where every step quotes the sheet word for word and says where the formula is on both sheets. The same questions also come as a paper laid out like a school final (the fictional Example University and candidate Alex Chen).
[By topic](examples/formula-sheet/formula-sheet.pdf) · [By question type](examples/formula-sheet/formula-sheet-bytype.pdf) · [Question paper](examples/formula-sheet/mock-exam.pdf) · [Solutions](examples/formula-sheet/solutions.pdf) · [Highlighted versions and sources](examples/formula-sheet/README.md)

![Highlighted by-topic (left) and by-question-type (right) formula sheets](examples/formula-sheet/preview-sheets.png)

## Install

Open Claude Code or Codex in a terminal and paste the whole block below. The same text works in both: the agent works out where to install, installs the dependencies, checks the typesetting tools and fonts, and asks you before installing anything that is missing.

```text
Please install the fuxi-pdf skill: https://github.com/stevensun1005/fuxi-pdf
Run every command yourself in the terminal, in this order:
1. Find the skills folder: if you are Claude Code, use ~/.claude/skills; if you are Codex, use $CODEX_HOME/skills, or ~/.codex/skills when CODEX_HOME is not set. On Windows, ~ means %USERPROFILE%.
2. The target is <skills folder>/fuxi-pdf. If it does not exist, git clone the repository above into it; if it exists and is this repository, git pull to update it; if it has local changes or is a different repository, stop and tell me instead of overwriting or deleting anything.
3. In that folder, run python -m pip install -r requirements-dev.txt (use python3 or py if python is not found).
4. Check for a typesetting tool: xelatex --version first, then typst --version if there is no XeLaTeX. Also check for a Chinese font (any of SimSun, Noto Sans CJK SC or Microsoft YaHei). If something is missing, tell me what to install and roughly how big it is, and wait for my OK; do not install system software on your own.
5. Run python tools/check_package.py and confirm it prints PASS.
6. Finally tell me where it is installed, which checks passed and what is still missing, and remind me to start a new session before using it.
```

To update later, send the same block again (it runs `git pull`). Without XeLaTeX or Typst you can still ask for Markdown output.

## Use

Open Claude Code or Codex in the folder with your slides (or attach the files in the chat), copy any block below, replace the parts in angle brackets and send it. The same text works in both agents: mentioning "fuxi-pdf" calls the skill. If you have a syllabus, exam scope, rules on what you may bring into the exam, or past papers, include them too; the priorities will be more accurate.

**Slide walkthrough**

```text
Use the fuxi-pdf skill to turn <slides.pdf> into a slide walkthrough: the original slide on top and, below it, every point explained the way a professor would teach it, with formulas written out as a blackboard. Explain in English.
```

**One-page formula sheet**

```text
Use the fuxi-pdf skill to make a one-page landscape Letter formula sheet from <these notes>. English-first, with Chinese only where things are easy to mix up; multi-column, narrow margins, black/blue/red, no footer.
```

**Formulas-only exam sheet**

```text
Use the fuxi-pdf skill. The exam allows one double-sided sheet with formulas only. Organise it by question type, in plain and highlighted versions.
```

**Detailed reference**

```text
Use the fuxi-pdf skill to turn <lectures 1–8> into a detailed reference of unlimited length: organised by exam topic, with the reasoning, comparisons, examples and answer phrasing, a table of contents and an index.
```

**Mock test and solutions**

```text
Use the fuxi-pdf skill to make a mock test on <lectures 1–8>: <6> calculation questions, <90> minutes, <50> marks, one formula sheet allowed. Give me the question paper without answers and the solutions as a separate PDF; each step should say which formula on the sheet it uses.
```

**Sample final in your school's exam format**

```text
Use the fuxi-pdf skill to make a sample final in the format of this school exam, <exam-cover.jpg>, with <Name> (user id <id>) on the cover and in the footer. Copy the cover, title line, points table, instructions and footer element by element, without the crest or a real exam id, and put the fuxi-pdf QR code where the exam's QR code is; solutions as a separate PDF.
```

If you leave the name out, it uses the name and user ID printed on the exam when the exam you supply is your own; otherwise the fields stay blank.

**Solutions for your professor's sample test**

```text
Use the fuxi-pdf skill. <sample-test.pdf> is my professor's sample test; write worked solutions for every question. Keep the original numbering and marks; key every step to my formula sheet <formula-sheet.pdf> and say where each formula is on it; answers in English.
```

**Learning a course from zero**

```text
Use the fuxi-pdf skill. I am starting this course from zero. Study guide: original slide on top, explanation below, every slide explained with concrete examples. Reference: unlimited length, full Chinese–English.
```

Before it starts, it asks about anything you left open, all in one go, and does not ask again about what you already said:

| Choice | Options |
| --- | --- |
| Formula-sheet length | one page / two pages (both sides) / unlimited (that is, the detailed reference) |
| Language | English-first / more Chinese explanation / full Chinese–English; each output can differ |
| Formula-sheet layout (one or two pages) | by topic / by question type / both |
| Mock test | number of questions / time / total marks / question types and scope / formula sheet allowed or not / paper + solutions, or solutions only; your school's exam format if you have one, and whose name goes on the cover |

By default everything goes to `outputs/复习pdf-<course>/` in the current folder (intermediate files in `work/`; you can name another place): the PDFs, the matching `.tex` or `.typ` sources, `coverage.csv` (where every source page went) and `coverage-report.md` (what was compressed, left out and checked).

## How quality is checked

- **Every page is accounted for**: each source page is logged as covered, duplicate, administrative or blank (the last three with a reason), and the work is not done while any page is unresolved; page-limited outputs say what was left out.
- **No point is skipped**: a walkthrough first lists each slide's title, bullets, figures, formulas and examples as points; a script checks that every point is explained, then each slide is re-checked against the original.
- **Formulas keep their conditions**: symbols, units and assumptions are kept; derivations and calculations are written one step per line, like a blackboard.
- **The PDFs are actually looked at**: every page is rendered after compiling and checked for missing glyphs, broken formulas, tables, overlaps and print size.
- **Priorities have a basis**: what the instructor said, what past questions show and what is inferred are kept apart; original practice questions are never passed off as real exam questions.

The checks behind each example are in the [validation log](docs/validation.md) (Chinese).

## FAQ

<details>
<summary><strong>What if it does not fit on one page?</strong></summary>

Space is shared across all topics, keeping the well-supported priorities, formula conditions and key methods, and the omissions are listed. It will not quietly add pages, cut formulas off or keep shrinking the font. For the full explanation, make a walkthrough or a detailed reference as well.

</details>

<details>
<summary><strong>Can it handle scanned or formula-heavy slides?</strong></summary>

That depends on the OCR and rendering tools your agent has. Formulas, figures and layout are checked against the page images; anything that cannot be read reliably is marked unresolved instead of guessed.

</details>

<details>
<summary><strong>Can I take these into the exam?</strong></summary>

Your exam rules decide: whether you may bring them, how many pages, one side or both. "Unlimited length" is only a length choice, not permission from the exam.

</details>

<details>
<summary><strong>What is the QR code on the cover? Can I remove it?</strong></summary>

It opens this repository; next to it are the words "Made with fuxi-pdf" and the URL, so anyone who sees the material can get the skill. It appears once, on the cover or first page, about 2 cm wide. Formula sheets, the one-page cheatsheet and the detailed reference never carry it, and neither does anything you say you will take into the exam. To drop it, say "no QR code" and it is removed (`\skillqrfalse` in the LaTeX source).

</details>

## Contributing

Report problems or ideas in [Issues](https://github.com/stevensun1005/fuxi-pdf/issues); [pull requests](https://github.com/stevensun1005/fuxi-pdf/pulls) are welcome. When reporting a problem, include your OS, the output type, the length and language you chose, and a minimal example you can share. After a change, send this to Claude Code or Codex to run the same checks as CI:

```text
In this fuxi-pdf repository, run python -m pip install -r requirements-dev.txt, then run every check command in .github/workflows/validate.yml in order, and tell me which ones failed and why.
```

On Python 3.11 and 3.13, CI checks the metadata and links, the unit tests, the coverage ledgers of both examples, that every walkthrough point is explained, that the formula-sheet solutions quote the sheet correctly and give real locations, that the mock-test question papers (including the school-format one) and their solutions agree on numbering, marks and numbers, and that no `.tex` body has pseudo-math in plain text (`scripts/check_inline_math.py`). Keep the Chinese and English READMEs in step; when you change an example, update its sources, PDFs, previews and license notes together. The skill's own rules are in [SKILL.md](SKILL.md) and [references/](references/).

## License and attribution

| Content | License |
| --- | --- |
| Skill instructions, templates and code | [MIT](LICENSE) |
| MIT 6.033 Lecture 14 example: adapted public slides, explanations, PDFs and previews | [CC BY-NC-SA 4.0](licenses/MIT-OCW-demo-LICENSE.md) |
| MIT 18.06SC examples: sources, PDFs and previews of the one-page cheatsheet, exam formula sheets, mock-test paper and solutions | [CC BY-NC-SA 4.0](licenses/MIT-OCW-math-LICENSE.md) |

Course material is not relicensed because the code is MIT. This project is not affiliated with or endorsed by MIT or the course instructors; font files are not distributed. All sources are listed in [references/sources.md](references/sources.md).
