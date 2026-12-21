# fuxi-pdf in English

[English home](../../README.md) · [中文示例](../README.zh-CN.md) · [Watch the 37-second demo](https://github.com/stevensun1005/fuxi-pdf/raw/refs/heads/main/examples/english/demo.mp4)

Start with a slide you find hard to explain, or take the practice paper and see how the solutions point back to your formula sheet. The two examples use different courses.

[![Watch the English demo with the lecture, formula sheet and practice paper](demo-preview.jpg)](https://github.com/stevensun1005/fuxi-pdf/raw/refs/heads/main/examples/english/demo.mp4)

## A lecture you can follow from the first slide

**MIT 6.033 · Computer System Engineering · Lecture 14**

| Open | What to try |
| --- | --- |
| [Source slides](../input/demo-slides.pdf) | Look at the arrow on slide 12. Why might writes to different data disks still queue up? |
| [Walkthrough, 15 pages](slide-walkthrough.pdf) | Turn to page 12. Rebuild the missing blue block with XOR, then follow two writes to the same parity disk. |
| [Exam reference, 8 pages](exam-reference.pdf) | Cover the answers on page 6 and try both RAID 4 questions. Page 7 explains what rotating parity changes. |

The walkthrough keeps one source slide per page. The reference groups the material into seven topics with a comparison table and fourteen original practice questions. This English edition uses shorter explanations and a different page layout from the [Chinese walkthrough](../output/slide-walkthrough.pdf) and [bilingual reference](../output/exam-reference.pdf).

## A practice paper you can mark yourself

**MIT 18.06SC · Linear Algebra · Selected first-half topics**

1. Review the [one-page cheat sheet](cheatsheet.pdf). It summarises 21 sets of lecture notes in 20 sections. The small S01–S21 tags refer to the [source list](../compact-math/sources.json).
2. Choose a formulas-only sheet below. Both fit on one side of landscape Letter paper. Use the plain version for your own annotations.
3. Set a timer for the [six-question practice exam](../formula-sheet/mock-exam.pdf). Work through the 32 marks before opening the [worked solutions](solutions.pdf).
4. Use the formula finder on page 1 of the solutions. If you got stuck on the first elimination multiplier in Question 1, turn to page 2 and compare your work with **L1**. In Question 3(b), the fitted line uses **P3**.

| Layout | Plain PDF | Highlighted PDF |
| --- | --- | --- |
| 15 topics | [By topic](../formula-sheet/formula-sheet.pdf) | [By topic, highlighted](../formula-sheet/formula-sheet_HL.pdf) |
| 13 question types | [By type](../formula-sheet/formula-sheet-bytype.pdf) | [By type, highlighted](../formula-sheet/formula-sheet-bytype_HL.pdf) |

[![Question 3(b) with two ways to locate the formula](solutions.png)](solutions.pdf#page=5)

The paper and the four formulas-only PDFs are already in English. The new English solutions refer to those exact files. The candidate details are fictional. The questions, time limit and marking suggestions are for practice.

## Rebuild and check

The four editable sources are [walkthrough](slide-walkthrough.tex), [exam reference](exam-reference.tex), [cheat sheet](cheatsheet.tex) and [solutions](solutions.tex). From this directory, run XeLaTeX twice on each file to resolve bookmarks and QR codes. Keep the source slides in `../input/`. The cheat sheet uses TeX Gyre Termes and TeX Gyre Termes Math.

```sh
xelatex -halt-on-error slide-walkthrough.tex
xelatex -halt-on-error exam-reference.tex
xelatex -halt-on-error cheatsheet.tex
xelatex -halt-on-error solutions.tex
```

From the repository root, check the paper against the English solutions and the 19 quoted steps against both sheet layouts.

```sh
python scripts/check_mock_exam.py examples/formula-sheet/mock-exam.tex examples/english/solutions.tex
python scripts/check_sheet_formulas.py examples/formula-sheet/formula-sheet.tex examples/english/solutions.tex --sheet-pdf examples/formula-sheet/formula-sheet.pdf --also-sheet examples/formula-sheet/formula-sheet-bytype.tex examples/formula-sheet/formula-sheet-bytype.pdf
```

These checks compare question text, marks and formula references. Review the reasoning and calculations separately.

## Demo and credits

The [video](demo.mp4) uses English captions, original music and enlarged excerpts of the PDFs. Its [cover](cover.png) and the course adaptations in this directory are shared under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

- **Katrina LaCurts, MIT OpenCourseWare, 6.033, Spring 2018.** The [lecture and outline](../../licenses/MIT-OCW-demo-LICENSE.md) inform the new English explanations and examples. Slide 9 uses the existing text replacement for the excluded vendor image.
- **Gilbert Strang, MIT OpenCourseWare, 18.06SC, Fall 2011.** The [linear algebra sources](../../licenses/MIT-OCW-math-LICENSE.md) inform the formula selection and original practice problems. The English sheet replaces four Chinese notes, and the solutions translate the reasoning and reorganise the pages.

These are independent study materials by fuxi-pdf. MIT and the instructors have not endorsed them.
