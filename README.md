<p align="center">
  <strong>English</strong> · <a href="README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <img src="docs/assets/banner.en.svg" alt="I built an AI tutor for finals. Slide walkthroughs, cheat sheets and practice tests based on past papers." width="100%">
</p>

<p align="center">
  <a href="https://github.com/stevensun1005/fuxi-pdf/actions/workflows/validate.yml"><img src="https://github.com/stevensun1005/fuxi-pdf/actions/workflows/validate.yml/badge.svg" alt="Validate skill"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/skill_%26_code-MIT-5240d8" alt="Skill and code: MIT"></a>
  <a href="references/sources.md"><img src="https://img.shields.io/badge/course_demos-CC_BY--NC--SA_4.0-5240d8" alt="Course demos: CC BY-NC-SA 4.0"></a>
  <img src="https://img.shields.io/badge/for-Codex_%C2%B7_Claude_Code-14162e" alt="For Codex and Claude Code">
</p>

<p align="center">
  <a href="https://github.com/stevensun1005/fuxi-pdf/raw/refs/heads/main/examples/english/demo.mp4"><strong>Watch the 37s demo</strong></a> ·
  <a href="#install">Install</a> ·
  <a href="#studying-for-finals">Study guide</a> ·
  <a href="#examples">Examples</a> ·
  <a href="#use">Use</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="#license-and-attribution">License</a>
</p>

**I built fuxi-pdf to study for finals. It’s an open-source skill for Codex and Claude Code.**

A lecturer can spend ten minutes explaining a diagram and leave just a few arrows on the slide. Revisiting it weeks later, I want to know how one step leads to the next. And once I understand it, I’d rather practise than spend the evening shrinking fonts to fit a page.

Here’s how I study with it. Pick any one step or use the same materials for all three.

## Studying for finals

### 01  Get a walkthrough of every slide

Attach a PDF or PPTX. **Each page keeps the original slide on top and the explanation underneath.** Follow the arrows in a diagram, work through the missing steps in a derivation and try a numerical example.

Take [slide 12 of MIT 6.033 Lecture 14](examples/input/demo-slides.pdf#page=12). Why can two writes to different data disks still end up waiting for each other? Follow the arrows. Both writes update **the same parity disk**. That’s the write bottleneck in RAID 4.

[Read the walkthrough](examples/english/slide-walkthrough.pdf#page=12) · [Try the RAID 4 questions on page 6](examples/english/exam-reference.pdf#page=6)

### 02  Make a cheat sheet and get back to practice

Tell the assistant the page limit, language and layout. It handles the columns, font sizes and margins. Organise formulas **by topic** to review a chapter or **by question type** to find the next step during a timed test. When a question asks for `A = LU`, block **L1** on the question-type sheet gives the elimination rule you need first.

[One-page cheat sheet](examples/english/cheatsheet.pdf) · [By topic](examples/formula-sheet/formula-sheet.pdf) · [By question type](examples/formula-sheet/formula-sheet-bytype.pdf)

### 03  Practise with a new test in your instructor’s style

Attach **the exam scope, a sample test or past papers, and assignments**. Does your instructor ask for explanations or calculations? How many parts does a question have, and where do the marks go? The assistant uses those patterns to write fresh questions. With only lecture notes, it labels the question mix and marks as practice choices.

Time yourself on the question paper, then open the separate solutions. In the linear algebra example, Question 1 gives 2 marks for LU factorisation, 3 for solving a system and 1 for the determinant. Stuck on the first step? The solution points back to **side 1, block L1** on your sheet.

[Try the practice paper](examples/formula-sheet/mock-exam.pdf) · [Check your work against the sheet](examples/english/solutions.pdf)

### Try all three in one prompt

After [installation](#install), attach the slides and sample test in Codex or Claude Code. Adjust the language and page limit to match your exam.

```text
Use fuxi-pdf to help me prepare for finals. Stay within the attached exam scope.
1. Assume I missed the lectures. Keep each slide above an English walkthrough.
   Explain the diagrams, formulas and examples step by step.
2. Make a one-page landscape Letter cheat sheet in English.
   Number the blocks by question type.
   Put formulas in solving order and include the conditions for using them.
3. Write a fresh practice test in English based on the sample test and assignments.
   Match the question types, difficulty and marks.
   Give me separate PDFs for questions and solutions.
   In each solution, cite the relevant block on my sheet.
```

[More prompts](#use) · [Compare the four PDFs](#four-outputs) · [See how coverage and formulas are checked](#how-quality-is-checked)

## Examples

[Watch the 37-second demo](https://github.com/stevensun1005/fuxi-pdf/raw/refs/heads/main/examples/english/demo.mp4) · [Browse the English PDFs and sources](examples/english/README.md) · [中文与双语示例](examples/README.zh-CN.md)

[![English demo of the three study tools](examples/english/demo-preview.jpg)](https://github.com/stevensun1005/fuxi-pdf/raw/refs/heads/main/examples/english/demo.mp4)

These English study materials draw on two MIT OpenCourseWare courses. The practice questions and solutions are independent work by fuxi-pdf.

### Walkthrough + detailed reference · MIT 6.033 Lecture 14 (fault tolerance and RAID)

The [15-page walkthrough](examples/english/slide-walkthrough.pdf) pairs every slide with an English explanation. The [8-page exam reference](examples/english/exam-reference.pdf) groups the same material into seven topics with worked examples and 14 practice questions.

| Walkthrough · slide 12: RAID 4 | Reference · page 3: availability arithmetic |
| --- | --- |
| ![Walkthrough preview](examples/english/walkthrough.png) | ![Availability calculation and two practice questions](examples/english/exam-reference.png) |

[Slides](examples/input/demo-slides.pdf) · [Walkthrough](examples/english/slide-walkthrough.pdf) · [Reference](examples/english/exam-reference.pdf) · [English guide](examples/english/README.md)

### Formula sheets + mock exam · MIT 18.06SC Linear Algebra

**One-page cheat sheet.** Review 20 topics from 21 lecture summaries on one landscape Letter page. Four short checks flag common mistakes.
[PDF](examples/english/cheatsheet.pdf) · [Editable source](examples/english/cheatsheet.tex) · [Lecture sources](examples/compact-math/sources.json)

[![One-page linear algebra cheat sheet in English](examples/english/cheatsheet.png)](examples/english/cheatsheet.pdf)

**Two layouts for a formulas-only exam.** The same formulas fit on one side of a sheet, organised into 15 topics or 13 question types. The highlighted editions keep each formula in the same place.

[By topic](examples/formula-sheet/formula-sheet.pdf) · [By question type](examples/formula-sheet/formula-sheet-bytype.pdf) · [Highlighted topics](examples/formula-sheet/formula-sheet_HL.pdf) · [Highlighted question types](examples/formula-sheet/formula-sheet-bytype_HL.pdf)

![Highlighted sheets by topic on the left and by question type on the right](examples/formula-sheet/preview-sheets.png)

### From the practice test back to the sheet

The [practice paper](examples/formula-sheet/mock-exam.pdf) has 6 questions worth 32 marks. The candidate Alex Chen is fictional. Open the [solutions](examples/english/solutions.pdf) after your timed attempt. In Question 3(b), the highlighted box shows the least-squares formula **before** any numbers go in. Its two labels point to **column 3** on the topic sheet and **P3** on the question-type sheet.

[![Worked example with references to column 3 and block P3](examples/english/solutions.png)](examples/english/solutions.pdf#page=5)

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

**A whole set: formula sheet + topic book + two mock exams**

```text
Use the fuxi-pdf skill to make three things from <this course's notes>: a double-sided formula sheet (formulas only), a topic book that explains every key point, and two sample finals with solutions. Exam: <date, length, closed book, one formula sheet, calculator>. Lay the sample finals out like our school's exam paper, with <Name> (userid <id>) on the cover and in the footer; the solutions should say which section of the formula sheet and which page of the topic book to look at.
```

**Slide walkthrough**

```text
Use the fuxi-pdf skill to turn <slides.pdf> into a slide walkthrough: the original slide on top and, below it, every point explained the way a professor would teach it, with formulas written out as a blackboard. Explain in English.
```

**One-page formula sheet**

```text
Use the fuxi-pdf skill to make a one-page landscape Letter formula sheet from <these notes>. Write everything in English. Use narrow margins, multiple columns and black, blue and red ink. Leave out the footer.
```

**Formulas-only exam sheet**

```text
Use the fuxi-pdf skill. The exam allows one double-sided sheet with formulas only. Organise it by question type, in plain and highlighted versions.
```

**Detailed reference**

```text
Use the fuxi-pdf skill to turn <lectures 1–8> into a detailed reference of unlimited length: organised by exam topic, with the reasoning, comparisons, examples and answer phrasing, a table of contents and an index.
```

**Mock exam and solutions**

```text
Use the fuxi-pdf skill to make a mock exam on <lectures 1–8>: <6> calculation questions, <90> minutes, <50> marks, one formula sheet allowed. Give me the question paper without answers and the solutions as a separate PDF; each step should say which formula on the sheet it uses.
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
Use the fuxi-pdf skill. I am starting this course from zero. Study guide: original slide on top, explanation below, every slide explained with concrete examples. Use English for both the walkthrough and the detailed reference. There is no page limit.
```

Before it starts, it asks about anything you left open, all in one go, and does not ask again about what you already said:

| Choice | Options |
| --- | --- |
| Formula-sheet length | one page / two pages (both sides) / unlimited (that is, the detailed reference) |
| Language | English only / English-first / more Chinese explanation / full Chinese–English; each output can differ |
| Formula-sheet layout (one or two pages) | by topic / by question type / both |
| Mock exam | number of questions / time / total marks / question types and scope / how many papers / formula sheet allowed or not / paper + solutions, or solutions only; your school's exam format if you have one; whose name goes on the cover |

By default everything goes to `outputs/复习pdf-<course>/` in the current folder (intermediate files in `work/`; you can name another place): the PDFs, the matching `.tex` or `.typ` sources, `coverage.csv` (where every source page went) and `coverage-report.md` (what was compressed, left out and checked).

## Four outputs

The assistant reads the materials and writes the explanations and questions. The skill supplies templates and checks. Alongside the PDFs, you can keep the editable `.tex` or `.typ` files and a record of the original sources.

| Output | For when you need | What it looks like | Example |
| --- | --- | --- | --- |
| **Slide walkthrough** | to know what every slide is really saying | the original slide on top, a point-by-point lecture below; every figure, formula and example is covered, and maths is written as blackboard steps, one per line. Tall pages for screen reading by default; ask for A4 or Letter to print | [15-page PDF](examples/english/slide-walkthrough.pdf) |
| **Formula sheet** | a one- or two-page exam aid | one page or both sides, dense multi-column, three colours, with a **formulas-only** option; by topic or by question type, in plain and highlighted versions; deep navy and deep red with thickened strokes, so it stays clear in black-and-white print | [one page](examples/english/cheatsheet.pdf) · [exam sheet](examples/formula-sheet/formula-sheet.pdf) |
| **Detailed reference (topic book)** | systematic review or an open-book exam | organised by concept, keeping reasoning, comparisons, examples and answer phrasing; optional contents and index | [8-page PDF](examples/english/exam-reference.pdf) |
| **Mock exam + solutions** | practice before the exam | a question paper in school exam layout (no answers) plus separate solutions; each question says which side and section of the formula sheet holds the formula, and which page of the topic book explains it | [question paper](examples/formula-sheet/mock-exam.pdf) · [solutions](examples/english/solutions.pdf) |

Ask for one and you get only that one, or ask for a whole set at once (for example a formula sheet, a topic book and two mock exams). It can also make a full review pack (three booklets plus a course map), chapter notes (concepts, formulas, methods, worked examples, practice, review) and practice sets by question type. If you already have a sample test or past paper from your instructor, it can just write worked solutions for it.

### When the exam allows formulas only

- **Formulas only**: anything that can be a formula, an inequality, an arrow relation or a small comparison table is not written as a sentence; the text that must stay is a few-word phrase. No worked examples, no example sections and no calculations with numbers plugged in; the critical-value tables the exam provides are left out too, unless you ask for them. Spare space gets more formulas (SE / CI, test statistics, conversions, identities, conditions), never a bigger font.
- **Conditions travel with the formula**: the condition is printed in red in front of the formula it governs; symbols, denominators and degrees of freedom are kept.
- **Two layouts**: by course topic, or by question type, with one block per type holding the formulas for that kind of question in solving order. You can have both; the formulas are word for word the same.
- **Dark and thick enough for black-and-white printing**: deep navy for blue, deep red for red, pure black body text, and the blue and red formulas get a thin outline in the same colour to thicken them. Glyph widths do not change, so the page count and the locations quoted in the solutions stay the same.
- **Highlighted version**: the same source with highlighter colour, every character in the same place as the plain version.
- If the exam requires a handwritten sheet, the PDF is the copy to write from.

### Mock exams and solutions

- **The question paper is a school exam paper**: photo box and userid box, Examination / paper title / term / course code, open or closed book and allowed aids, a questions-points table and Instructions; the userid in the running header of every page, the course, paper title and "Page n of N" in the footer, and Extra Space pages at the end. Answer space is left blank with no ruled lines; multiple-choice options are printed (A) (B) (C) (D) with no circles in front.
- **Your school's own layout**: give it the cover or a few pages of your school's exam (photo, PDF or a past paper) and it adjusts the cover, running header and footer and page numbers to match, element by element. No crest and no real exam id; this skill's QR code (it scans to this repo) takes the place of the official QR code, and a practice marker stays visible.
- **Whose name is printed**: in this order only: the name and userid you give; else those printed on your own exam or sample test that you supply; else blank. It is never guessed from accounts, file paths or earlier sessions, and no real names go into the public repo.
- **Solutions tell you where to look**: each question opens with "Formula: sheet front/back §section; explanation: topic book item (p. page)". With a formula sheet, every step first copies the formula as printed on the sheet and says where it is, then substitutes the numbers; then come the answer in the exam's language, common traps and a suggested (unofficial) marking scheme.
- You choose the number of questions, time, total marks, question types, scope and how many papers; without official figures they are labelled "practice design".

### Every output

- **Every formula is real math**: variables in running text are typeset too, as $O(n\log n)$, $\sum_i x_i$, $x\le y$, never as plain text such as `O(n log n)`, `x^2` or `<=`; complexities, probabilities and sets in CS courses as well. A formula's background matches the box it sits in, with no white patches.
- **QR code**: outputs that are not taken into the exam (walkthroughs, review packs, notes, practice sets, mock exams and solutions) carry a small QR code linking to this repository; formula sheets and the detailed reference do not. You can ask for it to be removed; see the [FAQ](#faq).

## How quality is checked

- **Every page is accounted for**: each source page is logged as covered, duplicate, administrative or blank (the last three with a reason), and the work is not done while any page is unresolved; page-limited outputs say what was left out.
- **No point is skipped**: a walkthrough first lists each slide's title, bullets, figures, formulas and examples as points; a script checks that every point is explained, then each slide is re-checked against the original.
- **Formulas keep their conditions and are real math**: symbols, units and assumptions are kept; derivations and calculations are written one step per line, like a blackboard; a script scans every `.tex` file for plain-text pseudo-math.
- **Solutions line up**: scripts check that every formula quoted in the solutions matches the sheet word for word at the side and column given, and that the question paper and solutions agree on numbering, marks, parts and the numbers in each question, with no answers in the paper. The answers themselves are re-computed independently.
- **The PDFs are actually looked at**: every page is rendered after compiling and checked for missing glyphs, broken formulas, tables, overlaps and print size; formula sheets are also viewed in greyscale to check black-and-white printing.
- **Priorities have a basis**: what the instructor said, what past questions show and what is inferred are kept apart; original practice questions are never passed off as real exam questions.

See the [English demo checks](examples/english/README.md#rebuild-and-check) or the [original validation log in Chinese](docs/validation.md).

## FAQ

<details>
<summary><strong>What if it does not fit on one page?</strong></summary>

Space is shared across all topics: explanatory text goes first, and the well-supported priorities, formula conditions and key methods stay; the omissions are listed. It will not quietly add pages, cut formulas off or keep shrinking the font. For the full explanation, make a walkthrough or a detailed reference as well.

</details>

<details>
<summary><strong>Why are there no worked examples or numbers on the formula sheet?</strong></summary>

Every inch of the sheet goes to formulas: in the exam, what you are missing is the formula and its conditions, not an example you have already worked through. Worked examples live in the solutions and the topic book, and the solutions point back to the right section of the sheet. If you want a critical-value table or a particular example on it, just ask.

</details>

<details>
<summary><strong>Will it be too faint in black-and-white print?</strong></summary>

No. The blue and red on formula sheets are very dark, formula strokes are thickened, and the sheet is checked in greyscale before delivery. Print at 100% actual size, not "fit to page".

</details>

<details>
<summary><strong>Can it handle scanned or formula-heavy slides?</strong></summary>

That depends on the OCR and rendering tools your agent has. Formulas, figures and layout are checked against the page images; anything that cannot be read reliably is marked unresolved instead of guessed.

</details>

<details>
<summary><strong>Can I take these into the exam?</strong></summary>

Your exam rules decide: whether you may bring them, how many pages, one side or both, and whether the sheet must be handwritten. "Unlimited length" is only a length choice, not permission from the exam; if the sheet must be handwritten, the formula-sheet PDF is the copy to write from.

</details>

<details>
<summary><strong>What is the QR code on the cover? Can I remove it?</strong></summary>

It opens this repository; next to it are the words "Made with fuxi-pdf" and the URL, so anyone who sees the material can get the skill. Walkthroughs and similar outputs carry it once, on the cover or first page, about 2 cm wide; mock exams carry it where a school exam has its QR code, at the top right of the cover and in the running header of each page. Formula sheets, the one-page cheatsheet and the detailed reference never carry it, and neither does anything you say you will take into the exam. To drop it, say "no QR code" and it is removed (`\skillqrfalse` in the LaTeX source).

</details>

## Contributing

Report problems or ideas in [Issues](https://github.com/stevensun1005/fuxi-pdf/issues); [pull requests](https://github.com/stevensun1005/fuxi-pdf/pulls) are welcome. When reporting a problem, include your OS, the output type, the length and language you chose, and a minimal example you can share. After a change, send this to Claude Code or Codex to run the same checks as CI:

```text
In this fuxi-pdf repository, run python -m pip install -r requirements-dev.txt, then run every check command in .github/workflows/validate.yml in order, and tell me which ones failed and why.
```

On Python 3.11 and 3.13, CI checks the metadata and links, the unit tests, the coverage ledgers of both examples, that every walkthrough point is explained, that the formula-sheet solutions quote the sheet correctly and give real locations (once for the plain sheets and once for the highlighted ones), that the mock-exam question paper and its solutions agree on numbering, marks and numbers, and that no `.tex` body has pseudo-math in plain text (`scripts/check_inline_math.py`).

| Folder | Contents |
| --- | --- |
| [SKILL.md](SKILL.md) | The skill's entry point and overall rules |
| [references/](references/) | How each output is made (slide lectures, formula sheets, mock exams, quality gates and more) |
| [assets/](assets/) | LaTeX / Typst / Markdown templates (handouts, both formula-sheet layouts, mock-exam paper, keyed solutions, notes) |
| [scripts/](scripts/) | Checks to run before delivery |
| [examples/](examples/english/README.md) | Sources, PDFs and previews of the three public examples |

Keep the English `README.md` and Chinese `README.zh-CN.md` in sync. When you change an example, update its sources, PDFs, previews and license notes together.

## License and attribution

| Content | License |
| --- | --- |
| Skill instructions, templates and code | [MIT](LICENSE) |
| [English PDFs, sources, previews and video](examples/english/README.md) | [CC BY-NC-SA 4.0](examples/english/README.md#demo-and-credits) |
| MIT 6.033 Lecture 14 example: adapted public slides, explanations, PDFs and previews | [CC BY-NC-SA 4.0](licenses/MIT-OCW-demo-LICENSE.md) |
| MIT 18.06SC examples: sources, PDFs and previews of the one-page cheatsheet, exam formula sheets, mock-exam paper and solutions | [CC BY-NC-SA 4.0](licenses/MIT-OCW-math-LICENSE.md) |

Course material is not relicensed because the code is MIT. This project is not affiliated with or endorsed by MIT or the course instructors; font files are not distributed. All sources are listed in [references/sources.md](references/sources.md).
