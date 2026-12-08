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

**Formulas-only exam sheet**: the same material laid out by topic (15 topics) and by question type (13 blocks, each holding the formulas for one kind of question in solving order), each in a plain and a highlighted version. A 6-question, 32-mark mock test goes with them: a question paper with no answers, and solutions where every step quotes the sheet word for word and says where the formula is on both sheets.
[By topic](examples/formula-sheet/formula-sheet.pdf) · [By question type](examples/formula-sheet/formula-sheet-bytype.pdf) · [Question paper](examples/formula-sheet/mock-exam.pdf) · [Solutions](examples/formula-sheet/solutions.pdf) · [Highlighted versions and sources](examples/formula-sheet/README.md)

![Highlighted by-topic (left) and by-question-type (right) formula sheets](examples/formula-sheet/preview-sheets.png)

## Install

You need:

- Codex or Claude Code (with local skills), and Git;
- a typesetting tool for the PDFs: XeLaTeX (TeX Live / MiKTeX, recommended) or Typst;
- a Chinese font: the default templates use SimSun; if it is missing, any installed CJK font such as Noto Sans CJK SC (Source Han Sans) or Microsoft YaHei will do.

Without XeLaTeX or Typst you can still ask for Markdown output.

Clone the repository into your skills folder and keep the folder name `fuxi-pdf`:

```sh
# Codex (macOS / Linux)
git clone https://github.com/stevensun1005/fuxi-pdf.git "${CODEX_HOME:-$HOME/.codex}/skills/fuxi-pdf"

# Claude Code (macOS / Linux)
git clone https://github.com/stevensun1005/fuxi-pdf.git ~/.claude/skills/fuxi-pdf
```

```powershell
# Codex (Windows PowerShell)
$skills = if ($env:CODEX_HOME) { Join-Path $env:CODEX_HOME 'skills' } else { Join-Path $env:USERPROFILE '.codex\skills' }
git clone https://github.com/stevensun1005/fuxi-pdf.git (Join-Path $skills 'fuxi-pdf')

# Claude Code (Windows PowerShell)
git clone https://github.com/stevensun1005/fuxi-pdf.git (Join-Path $env:USERPROFILE '.claude\skills\fuxi-pdf')
```

Start a new session after installing. To update, run `git pull`; if you changed files in it, back them up first.

## Use

Attach the slides or textbook. If you have a syllabus, exam scope, rules on what you may bring into the exam, or past papers, include them too; the priorities will be more accurate. Then say what you want:

```text
Use $fuxi-pdf to turn these slides into a slide walkthrough and a one-page formula sheet.
```

(In Claude Code you can also type `/fuxi-pdf`, or just describe what you need.)

Before it starts, it asks about anything you left open, all in one go, and does not ask again about what you already said:

| Choice | Options |
| --- | --- |
| Formula-sheet length | one page / two pages (both sides) / unlimited (that is, the detailed reference) |
| Language | English-first / more Chinese explanation / full Chinese–English; each output can differ |
| Formula-sheet layout (one or two pages) | by topic / by question type / both |
| Mock test | number of questions / time / total marks / question types and scope / formula sheet allowed or not / paper + solutions, or solutions only |

By default everything goes to `outputs/复习pdf-<course>/` in the current folder (intermediate files in `work/`; you can name another place): the PDFs, the matching `.tex` or `.typ` sources, `coverage.csv` (where every source page went) and `coverage-report.md` (what was compressed, left out and checked).

<details>
<summary><strong>More requests you can copy</strong></summary>

```text
Use $fuxi-pdf to make a one-page landscape Letter formula sheet from these linear algebra notes.
English-first, with Chinese only where things are easy to mix up; multi-column, narrow margins, black/blue/red, no footer.
```

```text
Use $fuxi-pdf. The exam allows one double-sided sheet with formulas only.
Organise it by question type, in plain and highlighted versions; then write mock-test solutions that say where each formula is on the sheet.
```

```text
Use $fuxi-pdf to make a mock test on lectures 1–8: 6 calculation questions, 90 minutes, 50 marks, one formula sheet allowed.
Give me the question paper without answers and the solutions as a separate PDF; each step should say which formula on the sheet it uses.
```

```text
Use $fuxi-pdf. Here is my professor's sample test; write worked solutions for every question.
Keep the original numbering and marks; key every step to my formula sheet and say where each formula is on it; answers in English.
```

```text
Use $fuxi-pdf. I am starting this course from zero.
Study guide: original slide on top, Chinese explanation below, every slide explained with concrete examples.
Reference: unlimited length, full Chinese–English, mechanism in Chinese first, then English answer phrasing.
```

```text
Use $fuxi-pdf to explain this deck slide by slide; I only want the study guide.
Explain every figure, formula, code block and example in Chinese, keeping the English terms.
```

</details>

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

Report problems or ideas in [Issues](https://github.com/stevensun1005/fuxi-pdf/issues); [pull requests](https://github.com/stevensun1005/fuxi-pdf/pulls) are welcome. When reporting a problem, include your OS, the output type, the length and language you chose, and a minimal example you can share.

```sh
python -m pip install -r requirements-dev.txt
python tools/check_package.py               # metadata, Markdown links and license files
python -m unittest discover -s tests        # unit tests
```

On Python 3.11 and 3.13, CI also checks the coverage ledgers of the 6.033 example and the one-page cheatsheet, that every walkthrough point is explained, that the formula-sheet solutions quote the sheet correctly and give real locations, and that the mock-test question paper and its solutions agree on numbering, marks and numbers; the full commands are in [validate.yml](.github/workflows/validate.yml). Keep the Chinese and English READMEs in step; when you change an example, update its sources, PDFs, previews and license notes together. The skill's own rules are in [SKILL.md](SKILL.md) and [references/](references/).

## License and attribution

| Content | License |
| --- | --- |
| Skill instructions, templates and code | [MIT](LICENSE) |
| MIT 6.033 Lecture 14 example: adapted public slides, explanations, PDFs and previews | [CC BY-NC-SA 4.0](licenses/MIT-OCW-demo-LICENSE.md) |
| MIT 18.06SC examples: sources, PDFs and previews of the one-page cheatsheet, exam formula sheets, mock-test paper and solutions | [CC BY-NC-SA 4.0](licenses/MIT-OCW-math-LICENSE.md) |

Course material is not relicensed because the code is MIT. This project is not affiliated with or endorsed by MIT or the course instructors; font files are not distributed. All sources are listed in [references/sources.md](references/sources.md).
