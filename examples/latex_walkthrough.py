"""Fixed-demo generator: demo-content.json -> slide-walkthrough.tex -> XeLaTeX PDF.

One tall page per slide: the original slide (vector, from an upright copy of the
input deck) on top, the professor-style Chinese lecture below. Page width is A4
(595.28 pt); the height grows with the lecture, in 10 mm steps, never below A4.

    python examples/latex_walkthrough.py          # rebuild the walkthrough only

Needs MiKTeX/TeX Live xelatex. Fonts: Microsoft YaHei (fallback Noto Sans CJK SC,
then SimSun) also for Latin text, Consolas + NSimSun for code,
Latin Modern Math for boards. This is the builder of one fixed demo, not a
general course summarizer.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unicodedata

from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject

ROOT = Path(__file__).resolve().parents[1]
SLIDES_NAME = 'slides-upright.pdf'

PREAMBLE = r"""% !TEX program = xelatex
%% ══════════════════════════════════════════════════════════════════
%%  MIT 6.033 第 14 讲 全讲逐页中文精讲（fuxi-pdf 固定演示）
%%  由 examples/latex_walkthrough.py 从 examples/demo-content.json 生成；可直接编辑，
%%  但重新运行生成器会覆盖本文件。
%%  编译：python examples/latex_walkthrough.py（会先把 examples/input/demo-slides.pdf
%%  的旋转归一化为 slides-upright.pdf，再在临时目录运行两遍 xelatex）。
%%  手动编译：把归一化后的 slides-upright.pdf 放在本文件旁边，xelatex 运行两遍。
%%  原课件：Katrina LaCurts, MIT 6.033 Spring 2018, Lecture 14, MIT OpenCourseWare,
%%  CC BY-NC-SA 4.0；第 9 页厂商图片不在许可内，已换成公开适配页。
%%  板书 board 是数学环境（flalign*），正文里的公式写成 $...$；核对：python scripts/check_inline_math.py
%% check_inline_math: math-env=board
%% ══════════════════════════════════════════════════════════════════
\documentclass[11pt]{article}
\usepackage[paperwidth=595.276bp,paperheight=841.89bp,margin=34bp]{geometry}
\usepackage{fontspec}
\usepackage{amsmath}
\usepackage[math-style=ISO,bold-style=ISO]{unicode-math}
\setmathfont{Latin Modern Math}
\setmathfont{Latin Modern Math}[version=bold,FakeBold=4] % \boldmath: math in a bold heading is bold too
\setmathrm{Latin Modern Roman} % \mathrm{MTTF}, units: same serif as the math, not the sans body font
% Latin text uses YaHei's own (Segoe-style) Latin glyphs so both scripts match. Not Segoe UI
% itself: its hyphen glyph extracts as U+2010, which breaks copy/paste and text checks.
\IfFontExistsTF{Microsoft YaHei}
  {\setmainfont{Microsoft YaHei}[Ligatures={TeXOff,NoCommon},BoldFont={Microsoft YaHei Bold}]}
  {\IfFontExistsTF{Noto Sans}{\setmainfont{Noto Sans}[Ligatures={TeXOff,NoCommon}]}
                            {\setmainfont{TeX Gyre Heros}[Ligatures={TeXOff,NoCommon}]}}
\setmonofont{Consolas}[Ligatures={TeXOff,NoCommon}]
\usepackage{xeCJK}
\IfFontExistsTF{Microsoft YaHei}
  {\setCJKmainfont{Microsoft YaHei}[BoldFont={Microsoft YaHei Bold}]}
  {\IfFontExistsTF{Noto Sans CJK SC}{\setCJKmainfont{Noto Sans CJK SC}[BoldFont={* Bold}]}
                                   {\setCJKmainfont{SimSun}[AutoFakeBold=2]}}
% Consolas advance is 0.55 em; scale the CJK mono font so one hanzi fills two code columns
\IfFontExistsTF{NSimSun}{\setCJKmonofont{NSimSun}[Scale=1.1]}{\setCJKmonofont{SimSun}[Scale=1.1]}
\usepackage{xcolor,colortbl,graphicx,array,booktabs,fancyvrb}
\usepackage[most]{tcolorbox}
\usepackage[hidelinks,pdfusetitle]{hyperref}
\usepackage{bookmark}
\urlstyle{same}
\hypersetup{pdftitle={MIT 6.033 第 14 讲 全讲逐页中文精讲},
  pdfauthor={fuxi-pdf; source lecture: Katrina LaCurts / MIT OpenCourseWare},
  pdfsubject={CC BY-NC-SA 4.0; not an official course handout; original page 9 replaced by a public adaptation}}
__SKILLQR__
%% ---- 配色（walkthrough-style.md） ----
\definecolor{ink}{HTML}{20262D}
\definecolor{teal}{HTML}{146B72}
\definecolor{line}{HTML}{D9E1E3}
\definecolor{codebg}{HTML}{F1F3F4}
\definecolor{tipbg}{HTML}{EAF5F4}
\definecolor{boardbg}{HTML}{F2F6F3}
\definecolor{notegray}{HTML}{5A6B70}
%% ---- 不在英文单词内断字，便于文本提取 ----
\hyphenpenalty=10000 \exhyphenpenalty=10000
\tolerance=2000 \emergencystretch=2em
% punctuation spacing may stretch but never shrink, so a tight line cannot squeeze ，：（） to half width
\xeCJKsetup{CheckFullRight=true,RubberPunctSkip=plus}
\setlength{\parindent}{0pt}
\newcommand\body{\fontsize{11}{18}\selectfont}
\newcommand\lic[1]{{\addfontfeature{Kerning=Off}\mbox{#1}}}
%% ---- 讲解元素 ----
\newcommand\wptitle[1]{{\fontsize{16}{23}\selectfont\bfseries\boldmath\color{teal}#1\par}\vskip 6bp}
\newcommand\wpsec[1]{\par\vskip 9bp{\fontsize{12}{18}\selectfont\bfseries\boldmath\color{teal!75!black}#1\par}\nobreak\vskip 3bp}
\newcommand\wpclose[1]{\par\vskip 9bp{\fontsize{10.5}{16}\selectfont\bfseries\boldmath\color{notegray}#1\par}\nobreak\vskip 2bp}
\newenvironment{wptable}{\par\vskip 7bp\fontsize{10}{15}\selectfont\renewcommand\arraystretch{1.12}%
  \arrayrulecolor{notegray!70}\setlength\tabcolsep{5bp}\noindent\ignorespaces}{\unskip\par\vskip 7bp}
\newtcolorbox{wpcode}{enhanced,colback=codebg,colframe=line,boxrule=.5bp,arc=1.5bp,
  left=11bp,right=11bp,top=7bp,bottom=7bp,before skip=8bp,after skip=8bp}
\makeatletter % like tcolorbox's "ams align*", but flalign* (formulas flush left, notes flush right)
% and with the board title typeset inside the same box
% Rows with a display fraction or a big operator are taller than \baselineskip; a 7bp \lineskip(limit)
% (+\jot inside the display) gives them about the same clearance as plain rows. amsmath starts the
% alignment with \vskip-\lineskiplimit, so the title skip below is tuned with that: a tall first row
% sits 12bp under the title's baseline, a plain one a little lower.
\tcbset{board title/.style={before upper*={{\fontsize{9.5}{13}\selectfont\bfseries\boldmath\color{teal}#1\par}%
  \lineskiplimit=7bp \lineskip=7bp \vskip\dimexpr12bp-\baselineskip\relax
  \tcb@hack@amsmath\csname flalign*\endcsname},after upper*=\csname endflalign*\endcsname}}
\makeatother
\newtcolorbox{board}[1][板书]{enhanced,colback=boardbg,colframe=line,boxrule=.5bp,arc=1.5bp,
  left=10bp,right=10bp,top=6bp,bottom=4bp,before skip=8bp,after skip=8bp,board title={#1}}
\newtcolorbox{takeaway}{enhanced,colback=tipbg,colframe=tipbg,boxrule=0bp,arc=1.5bp,
  left=11bp,right=11bp,top=9bp,bottom=9bp,before skip=12bp,after skip=0bp,
  fontupper=\bfseries\boldmath\color{teal}}
\newcommand\note[1]{\text{\fontsize{9.5}{13}\selectfont\color{notegray}#1}}
\setlength{\jot}{5bp}
\DefineVerbatimEnvironment{code}{Verbatim}{formatcom=\xeCJKVerbAddon,fontsize=\fontsize{10}{15}\selectfont}
%% ---- 可变页高：整页排进盒子，量高后设页面尺寸再 \shipout ----
\newdimen\usable \usable=\dimexpr595.276bp-68bp\relax
\newdimen\wpheight
\newbox\pagebody
\newcount\wpno
\newcommand\wptotal{15}
\newcommand\slidesfile{slides-upright.pdf}
% \includegraphics drops the slide's own link annotations; \wplink re-creates one over the embedded
% slide: #1,#2 = lower-left corner, #3,#4 = size, all as fractions of the slide; #5 = URL
\newbox\slidebox
\newcommand\wplinks{}
\newcommand\wplink[5]{\llap{\raisebox{#2\ht\slidebox}[0pt][0pt]{\special{pdf:ann
  width \the\dimexpr#3\wd\slidebox\relax\space height \the\dimexpr#4\ht\slidebox\relax\space depth 0pt
  <</Type/Annot/Subtype/Link/Border[0 0 0]/A<</S/URI/URI(#5)>>>>}}\hspace*{\dimexpr\wd\slidebox-#1\wd\slidebox\relax}}}
% #1 原页码, #2 书签, #3 页脚第二行附加内容
\newenvironment{walkpage}[3]{%
  \global\advance\wpno by 1
  \gdef\wpslide{#1}\gdef\wpmark{#2}\gdef\wpextra{#3}%
  \setbox\pagebody=\vbox\bgroup\hsize=\usable \linewidth=\usable \textwidth=\usable
    \columnwidth=\usable \parindent=0pt \parskip=0pt \color{ink}\body
    \hbox to\usable{\fontsize{8.5}{11}\selectfont\color{notegray}MIT 6.033 第 14 讲 | 全讲逐页中文精讲\hfil
      原课件第 #1 页 / 共 \wptotal\ 页}\par\vskip 6bp
    \setbox\slidebox=\hbox{\includegraphics[page=#1,width=\dimexpr\usable-1bp\relax]{\slidesfile}}%
    {\fboxsep=0pt\fboxrule=.5bp\fcolorbox{line}{white}{\copy\slidebox\wplinks}}\par
    \vskip 14bp}
 {\par\egroup\wpship}
\newcommand\wpfooter{\vbox{\hsize=\usable \fontsize{7.5}{10.5}\selectfont\color{notegray}%
  {\color{line}\hrule height .4bp}\vskip 5bp
  \hbox to\usable{\href{__RESOURCE__}{MIT 6.033 Computer System Engineering | Spring 2018 | Lecture 14 | Katrina LaCurts | 原课件第 \wpslide\ 页}\hfil fuxi-pdf 讲解页 \the\wpno/\wptotal}
  \hbox to\usable{\href{__LICENSE__}{\lic{CC BY-NC-SA 4.0}} | 讲解与适配：fuxi-pdf | 非官方讲义\wpextra\hfil}}}
\newcommand\wpship{%
  \wpheight=\dimexpr\ht\pagebody+\dp\pagebody+30bp+62bp\relax
  \count255=\numexpr\wpheight/\dimexpr28.45274pt\relax\relax % \numexpr rounds; step up below
  \ifdim\count255\dimexpr28.45274pt\relax<\wpheight \advance\count255 by 1 \fi
  \wpheight=\count255\dimexpr28.45274pt\relax
  \ifdim\wpheight<841.89bp \wpheight=841.89bp\fi
  \global\pdfpageheight=\wpheight \global\pdfpagewidth=595.276bp
  \shipout\vbox to\dimexpr\wpheight-1in\relax{\vskip -1in
    \moveleft1in\vbox{\pdfbookmark[0]{\wpmark}{walk.\the\wpno}}\vskip 30bp
    \moveright\dimexpr34bp-1in\relax\box\pagebody\vfil
    \moveright\dimexpr34bp-1in\relax\wpfooter\vskip 20bp}%
  \stepcounter{page}}
\pagestyle{empty}
\begin{document}
"""

ESCAPES = {'\\': r'\textbackslash{}', '{': r'\{', '}': r'\}', '#': r'\#', '$': r'\$', '%': r'\%',
           '&': r'\&', '_': r'\_', '^': r'\^{}', '~': r'\textasciitilde{}'}
URL = re.compile(r'https?://[A-Za-z0-9./_\-~%#?=&:]*[A-Za-z0-9/_\-~%#=&]')


def plain(text: str) -> str:
    return ''.join(ESCAPES.get(ch, ch) for ch in text)


def prose(text: str) -> str:
    """Escape lecture prose: `inline code` -> \\texttt, $math$ unchanged, URLs -> \\url, the rest literal."""
    out = []
    for piece in re.split(r'(`[^`]+`|\$[^$]+\$)', text):
        if piece.startswith('`') and piece.endswith('`') and len(piece) > 1:
            out.append(r'\texttt{' + plain(piece[1:-1]) + '}')
            continue
        if piece.startswith('$') and piece.endswith('$') and len(piece) > 2:
            out.append(piece)  # inline math such as $N+1$ is LaTeX already
            continue
        last = 0
        for match in URL.finditer(piece):
            out.append(plain(piece[last:match.start()]))
            out.append(r'\url{' + match.group(0).replace('%', r'\%').replace('#', r'\#') + '}')
            last = match.end()
        out.append(plain(piece[last:]))
    return re.sub(r'(RAID|Lecture|第) (\d)', r'\1~\2', ''.join(out))  # keep "RAID 5" on one line


def paragraph(text: str, keep: int = 5) -> str:
    """Prose paragraph whose last few CJK characters cannot be split, so no line holds only "了。".

    The kept tail always starts with a hanzi: an \\mbox that starts with an opening bracket or quote
    loses xeCJK's half-width space before it and the bracket looks half-width ("一样(自编)")."""
    tail = re.search(r'[　-〿一-鿿＀-￯（）“”]{%d,}$' % keep, text)
    if len(text) < 30 or not tail:
        return prose(text)
    cut = len(text) - keep
    while cut > tail.start() and not '一' <= text[cut] <= '鿿':
        cut -= 1
    if not '一' <= text[cut] <= '鿿':
        return prose(text)
    return prose(text[:cut]) + r'\mbox{' + prose(text[cut:]) + '}'


def display_width(text: str) -> int:
    return sum(2 if unicodedata.east_asian_width(ch) in 'WF' else 1 for ch in text)


def table_tex(block: dict) -> str:
    rows = [block['headers'], *block['rows']]
    ncol = len(block['headers'])
    # size columns by their body cells; a long header may wrap rather than starve the other columns
    weights = [min(max(max(display_width(row[c]) for row in block['rows']),
                       0.6 * display_width(block['headers'][c]), 8), 44) for c in range(ncol)]
    total = sum(weights)
    # @{} at both ends: the columns plus (ncol-1) inner gaps of 2\tabcolsep fill exactly \linewidth,
    # so the rules end flush with the boards and boxes above and below
    spec = ''.join(r'>{\raggedright\arraybackslash}p{%.4f\dimexpr\linewidth-%d\tabcolsep\relax}'
                   % (w / total, 2 * (ncol - 1)) for w in weights)
    lines = [r'\begin{wptable}', r'\begin{tabular}{@{}' + spec + '@{}}', r'\toprule[.6bp]',
             ' & '.join(r'\textbf{' + prose(v) + '}' for v in block['headers']) + r' \\',
             r'\midrule[.4bp]']
    for index, row in enumerate(block['rows']):
        lines.append(' & '.join(prose(v) for v in row) + r' \\')
        if index < len(block['rows']) - 1:
            lines.append(r'\arrayrulecolor{line}\midrule[.3bp]\arrayrulecolor{notegray!70}')
    lines += [r'\bottomrule[.6bp]', r'\end{tabular}', r'\end{wptable}']
    return '\n'.join(lines)


def board_tex(block: dict) -> str:
    """Board lines are [align row with & before the relation, short note]; both are raw LaTeX."""
    rows = []
    for expr, note in block['lines']:
        rows.append(expr + (r' && \note{' + note + '}' if note else ''))
    return '\n'.join([r'\begin{board}[' + block.get('title', '板书') + ']',
                      ' \\\\\n'.join(rows), r'\end{board}'])


def code_tex(block: dict) -> str:
    return '\n'.join([r'\begin{wpcode}', r'\begin{code}', block['text'].expandtabs(4).rstrip('\n'),
                      r'\end{code}', r'\end{wpcode}'])


def slide_links(slides_pdf: Path) -> dict:
    """URI links of each slide as (x0, y0, width, height, url), in fractions of the upright slide."""
    links = {}
    for number, page in enumerate(PdfReader(slides_pdf).pages, 1):
        x0, y0, x1, y1 = (float(v) for v in page.mediabox)
        width, height = x1 - x0, y1 - y0
        for annot in page.get('/Annots') or []:
            annot = annot.get_object()
            uri = annot.get('/A', {}).get('/URI')
            if annot.get('/Subtype') != '/Link' or not uri:
                continue
            ax0, ay0, ax1, ay1 = (float(v) for v in annot['/Rect'])
            ax0, ax1, ay0, ay1 = min(ax0, ax1) - x0, max(ax0, ax1) - x0, min(ay0, ay1) - y0, max(ay0, ay1) - y0
            rotation = page.rotation % 360
            if rotation == 0:
                box = (ax0 / width, ay0 / height, (ax1 - ax0) / width, (ay1 - ay0) / height)
            elif rotation == 90:  # shown turned clockwise: upright (x, y) = (y, width - x)
                box = (ay0 / height, (width - ax1) / width, (ay1 - ay0) / height, (ax1 - ax0) / width)
            elif rotation == 270:  # counter-clockwise: upright (x, y) = (height - y, x)
                box = ((height - ay1) / height, ax0 / width, (ay1 - ay0) / height, (ax1 - ax0) / width)
            else:  # 180
                box = ((width - ax1) / width, (height - ay1) / height, (ax1 - ax0) / width, (ay1 - ay0) / height)
            links.setdefault(number, []).append((*box, str(uri)))
    return links


def page_tex(item: dict, source: dict, number: int, total: int, links=()) -> str:
    original = item['original_page']
    extra = ''
    if number == total:
        extra = r' | 使用条款：\url{https://ocw.mit.edu/terms}'
    bookmark = f"原页 {original}：{item['title'].replace('$', '')}"  # a bookmark is plain text: $2N$ -> 2N
    overlay = ''.join(r'\wplink{%.4f}{%.4f}{%.4f}{%.4f}{%s}' % (x, y, w, h, url.replace('%', r'\%').replace('#', r'\#'))
                      for x, y, w, h, url in links)
    parts = ['%% ' + '-' * 66, f'%% 原课件第 {original} 页',
             r'\renewcommand\wplinks{' + overlay + '}',
             r'\begin{walkpage}{%d}{%s}{%s}' % (original, plain(bookmark), extra),
             r'\wptitle{' + paragraph(item['title'], keep=6) + '}']
    blocks = {}
    for block in item.get('walkthrough_insertions', []):
        blocks.setdefault(block['after'], []).append(block)
    for index, (heading, body, *_) in enumerate(item['walkthrough']):
        if index:
            numbered = bool(re.match(r'\d+\.', heading))
            parts.append((r'\wpsec{' if numbered else r'\wpclose{') + prose(heading) + '}')
        parts.append(paragraph(body) + r'\par')
        for block in blocks.get(index, []):
            kind = block['type']
            if kind == 'board':
                parts.append(board_tex(block))
            elif kind == 'table':
                parts.append(table_tex(block))
            elif kind == 'code':
                parts.append(code_tex(block))
            else:
                raise ValueError('Unknown walkthrough block: ' + kind)
    parts.append(r'\begin{takeaway}' + paragraph(item['takeaway']) + r'\end{takeaway}')
    if number == 1:  # fuxi-pdf QR: first page only, after the takeaway box, right-aligned
        parts.append(r'\ifskillqr\par\vskip 12bp\hfill\skillqr\par\fi')
    parts.append(r'\end{walkpage}')
    return '\n'.join(parts)


QR_START, QR_END = '%% ── fuxi-pdf 二维码 开始', '%% ── fuxi-pdf 二维码 结束 ──'


def skillqr_block(root: Path = ROOT) -> str:
    """The shared QR block (\\skillqr, \\ifskillqr ...), copied verbatim from assets/latex/template.tex."""
    text = (root / 'assets/latex/template.tex').read_text(encoding='utf-8')
    start = text.index(QR_START)
    return text[start:text.index(QR_END, start) + len(QR_END)]


def document_tex(content: list, source: dict, links: dict | None = None) -> str:
    head = PREAMBLE.replace('__RESOURCE__', source['resource_url'].replace('%', r'\%')) \
                   .replace('__LICENSE__', source['license_url']).replace('__SKILLQR__', skillqr_block())
    links = links or {}
    pages = [page_tex(item, source, n, len(content), links.get(item['original_page'], ()))
             for n, item in enumerate(content, 1)]
    return head + '\n\n'.join(pages) + '\n\\end{document}\n'


SHOWN = re.compile(rb'/([^\s/\[\]()<>]+)\s+[-\d.]+\s+Tf|\((?:\\.|[^\\)])*\)|<[0-9A-Fa-f\s]*>')


def embed_space_only_times(reader: PdfReader) -> list:
    """The OCW deck draws a few spaces with the non-embedded base-14 Times-Roman. In our private
    working copy, swap that font for an embedded one-glyph subset of Times New Roman, so every font in
    the walkthrough is embedded. Only fonts that show nothing but spaces are touched."""
    try:
        from fontTools import subset
        from fontTools.ttLib import TTFont
    except ImportError:
        return []
    ttf = next((p for p in [Path('C:/Windows/Fonts/times.ttf'),
                            Path('/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman.ttf')] if p.is_file()), None)
    if ttf is None:
        return []
    from io import BytesIO
    from pypdf.generic import (ArrayObject, DictionaryObject, FloatObject, IndirectObject, NameObject,
                               NumberObject, StreamObject)
    candidates, shown = {}, {}
    for page in reader.pages:
        fonts = page.get('/Resources', {}).get('/Font', {})
        for name, ref in fonts.items():
            font = ref.get_object()
            if font.get('/Subtype') == '/Type1' and font.get('/BaseFont') == '/Times-Roman' \
                    and '/FontDescriptor' not in font and isinstance(ref, IndirectObject):
                candidates[ref.idnum] = font  # pypdf may rebuild objects, so key by object number
        current = None
        contents = page.get_contents()
        # a ContentStream is an (often empty) dict, so test against None, not truthiness
        for token in SHOWN.finditer(contents.get_data() if contents is not None else b''):
            if token.group(1):
                name = '/' + token.group(1).decode('latin-1')
                current = fonts.raw_get(name) if name in fonts else None
            elif current is not None:
                text = token.group(0)
                raw = text[1:-1] if text.startswith(b'(') else bytes.fromhex(re.sub(rb'\s', b'', text[1:-1]).decode())
                key = current.idnum if isinstance(current, IndirectObject) else None
                shown.setdefault(key, []).append(raw.strip(b' ') == b'')
    fixed = [font for key, font in candidates.items() if shown.get(key) and all(shown[key])]
    if not fixed:
        return []
    options = subset.Options()
    options.notdef_outline = True
    options.drop_tables += ['meta']
    face = TTFont(ttf)
    subsetter = subset.Subsetter(options)
    subsetter.populate(text=' ')
    subsetter.subset(face)
    data = BytesIO()
    face.save(data)
    head, os2, hhea = face['head'], face['OS/2'], face['hhea']
    scale = 1000 / head.unitsPerEm
    width = round(face['hmtx']['space'][0] * scale)
    for font in fixed:
        stream = StreamObject()
        stream.set_data(data.getvalue())
        stream[NameObject('/Length1')] = NumberObject(len(data.getvalue()))
        descriptor = DictionaryObject({
            NameObject('/Type'): NameObject('/FontDescriptor'),
            NameObject('/FontName'): NameObject('/FXSPCE+TimesNewRomanPSMT'),
            NameObject('/Flags'): NumberObject(34),
            NameObject('/FontBBox'): ArrayObject([NumberObject(round(v * scale)) for v in
                                                  (head.xMin, head.yMin, head.xMax, head.yMax)]),
            NameObject('/ItalicAngle'): NumberObject(0),
            NameObject('/Ascent'): NumberObject(round(hhea.ascent * scale)),
            NameObject('/Descent'): NumberObject(round(hhea.descent * scale)),
            NameObject('/CapHeight'): NumberObject(round(getattr(os2, 'sCapHeight', 662) * scale)),
            NameObject('/StemV'): NumberObject(80),
            NameObject('/FontFile2'): stream,
        })
        font[NameObject('/Subtype')] = NameObject('/TrueType')
        font[NameObject('/BaseFont')] = NameObject('/FXSPCE+TimesNewRomanPSMT')
        font[NameObject('/FirstChar')] = NumberObject(32)
        font[NameObject('/LastChar')] = NumberObject(32)
        font[NameObject('/Widths')] = ArrayObject([FloatObject(width)])
        font[NameObject('/FontDescriptor')] = descriptor
    return fixed


def upright_copy(slides_pdf: Path, out: Path) -> None:
    """Private working copy of the deck: /Rotate moved into the content stream so embedded pages
    extract upright, and the deck's space-only base-14 font embedded."""
    reader = PdfReader(slides_pdf)
    embed_space_only_times(reader)
    writer = PdfWriter()
    for page in reader.pages:
        if page.rotation:
            page.transfer_rotation_to_content()
        writer.add_page(page)
    with out.open('wb') as handle:
        writer.write(handle)


STANDIN = r"""% Public stand-in for original slide 9 (the vendor image is excluded from the OCW licence).
\documentclass[border=0pt]{standalone}
\usepackage{fontspec}
\IfFontExistsTF{Arial}{\setmainfont{Arial}[Ligatures={TeXOff,NoCommon}]}
  {\setmainfont{Liberation Sans}[Ligatures={TeXOff,NoCommon}]}
\usepackage{tikz}
\usepackage[hidelinks]{hyperref}
\definecolor{fg}{HTML}{000000}\definecolor{soft}{HTML}{6B6B6B}\definecolor{foot}{HTML}{B4B4B4}
\definecolor{linkblue}{HTML}{0000EE}
\newcommand\fs[1]{\fontsize{#1}{#1}\selectfont}
\begin{document}
\begin{tikzpicture}[x=1bp,y=1bp,inner sep=0pt]
\useasboundingbox[fill=white] (0,0) rectangle (1024,768);
\node[anchor=west,text=soft] at (46,728) {\fs{15}Public adaptation of original slide 9};
\node[text=fg] at (512,648) {\fs{36}\bfseries MTBF quoted by a disk vendor (image omitted)};
\draw[soft!70,dash pattern=on 9bp off 6bp,line width=1.2bp,rounded corners=6bp] (222,352) rectangle (802,592);
\node[text=soft] at (512,556) {\fs{19}[ disk vendor's specification image, not reproduced ]};
\node[text=fg] at (512,478) {\fs{44}MTBF ≈ 700,000 hours};
\node[text=soft] at (512,402) {\fs{19}the vendor's quoted mean time between failures};
\node[text=fg] at (512,290) {\fs{21}The vendor image is excluded from the OCW Creative Commons license,};
\node[text=fg] at (512,260) {\fs{21}so this public adaptation does not reproduce it.};
\node[text=fg] at (512,196) {\fs{19}Original image: official lecture PDF, slide 9};
\node[text=linkblue] at (512,164) {\fs{12.5}\href{__PDF__}{\underline{__PDFTEXT__}}};
\node[text=fg] at (512,31) {\fs{7}9};
\node[anchor=south east,text=foot] at (1004,11) {\fs{13}6.033 | spring 2018 | Katrina LaCurts};
\end{tikzpicture}
\end{document}
"""


def build_standin_slide(root: Path, out_pdf: Path) -> Path:
    """Typeset the vector-only public stand-in for original slide 9 (1024 x 768 bp, no raster images)."""
    source = json.loads((root / 'examples/source.json').read_text(encoding='utf-8'))
    url = source['pdf_url']
    tex_text = STANDIN.replace('__PDF__', url.replace('%', r'\%').replace('#', r'\#')) \
                      .replace('__PDFTEXT__', plain(url))
    with tempfile.TemporaryDirectory(prefix='fuxi-p9-') as tmp:
        tex = Path(tmp) / 'standin-p9.tex'
        tex.write_text(tex_text, encoding='utf-8', newline='\n')
        run_xelatex(tex, runs=1)
        shutil.copyfile(tex.with_suffix('.pdf'), out_pdf)
    reader = PdfReader(out_pdf)
    page = reader.pages[0]
    assert [round(float(v)) for v in page.mediabox] == [0, 0, 1024, 768], page.mediabox
    page.mediabox = RectangleObject([0, 0, 1024, 768])  # standalone rounds to 1023.99
    page.cropbox = RectangleObject([0, 0, 1024, 768])
    writer = PdfWriter()
    writer.add_page(page)
    with out_pdf.open('wb') as handle:
        writer.write(handle)
    assert not page.images, 'the stand-in must stay vector-only'
    return out_pdf


def replace_standin_page(root: Path, deck: Path, page_number: int = 9) -> None:
    """Swap only the stand-in page of the public deck; every other page object is copied unchanged."""
    reader = PdfReader(deck)
    with tempfile.TemporaryDirectory(prefix='fuxi-p9-') as tmp:
        card = PdfReader(build_standin_slide(root, Path(tmp) / 'card.pdf')).pages[0]
        writer = PdfWriter()
        for number, page in enumerate(reader.pages, 1):
            writer.add_page(card if number == page_number else page)
        if reader.metadata:
            writer.add_metadata({key: value for key, value in reader.metadata.items()})
        data = Path(tmp) / 'deck.pdf'
        with data.open('wb') as handle:
            writer.write(handle)
        shutil.copyfile(data, deck)


def run_xelatex(tex: Path, runs: int = 2) -> None:
    for _ in range(runs):
        result = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', tex.name],
                                cwd=tex.parent, capture_output=True, text=True, encoding='utf-8', errors='replace')
        if result.returncode != 0:
            log = tex.with_suffix('.log')
            tail = log.read_text(encoding='utf-8', errors='replace')[-3000:] if log.exists() else result.stdout[-3000:]
            raise RuntimeError(f'xelatex failed on {tex}:\n{tail}')


def squeezed_punctuation(pdf: Path, top: float = 480.0, ratio: float = 0.8) -> list:
    """Layout gate: full-width ，。：；？！、 followed by a hanzi on the same line must keep at least
    `ratio` em of advance; less means the line was squeezed and the mark looks like ASCII. Only the
    lecture below the slide (more than `top` pt from the page top) is checked."""
    try:
        import pypdfium2 as pdfium
    except ImportError:
        return []
    hits = []
    document = pdfium.PdfDocument(str(pdf))
    try:
        for index in range(len(document)):
            page = document[index]
            text = page.get_textpage()
            height = page.get_height()
            boxes = []
            for k in range(text.count_chars()):
                try:
                    boxes.append((text.get_text_range(k, 1), text.get_charbox(k, loose=False)))
                except Exception:
                    boxes.append(('', None))
            for (char, box), (after, nbox) in zip(boxes, boxes[1:]):
                if char and char in '，。：；？！、' and box and nbox and '一' <= (after or ' ') <= '鿿' \
                        and abs(box[1] - nbox[1]) <= 3 and height - box[3] > top:
                    size = nbox[3] - nbox[1]
                    if size > 8 and nbox[0] - box[0] < ratio * size:
                        hits.append((index + 1, round(height - box[3]), char + after, round(nbox[0] - box[0], 1)))
    finally:
        document.close()
    return hits


def build_walkthrough(root: Path, slides_pdf: Path, out_pdf: Path, build_dir: Path | None = None) -> dict:
    content = json.loads((root / 'examples/demo-content.json').read_text(encoding='utf-8'))
    source = json.loads((root / 'examples/source.json').read_text(encoding='utf-8'))
    if len(PdfReader(slides_pdf).pages) != len(content):
        raise ValueError('Slide deck and demo-content.json disagree on the page count.')
    tex_text = document_tex(content, source, slide_links(slides_pdf))
    tex_out = root / 'examples/output/slide-walkthrough.tex'
    tex_out.parent.mkdir(parents=True, exist_ok=True)
    tex_out.write_text(tex_text, encoding='utf-8', newline='\n')
    owned = build_dir is None
    work = Path(tempfile.mkdtemp(prefix='fuxi-walk-')) if owned else build_dir
    work.mkdir(parents=True, exist_ok=True)
    try:
        upright_copy(slides_pdf, work / SLIDES_NAME)
        tex = work / 'slide-walkthrough.tex'
        tex.write_text(tex_text, encoding='utf-8', newline='\n')
        run_xelatex(tex)
        log = tex.with_suffix('.log').read_text(encoding='utf-8', errors='replace')
        overfull = re.findall(r'Overfull \\hbox \((\d+\.\d+)pt too wide\)', log)
        out_pdf.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(tex.with_suffix('.pdf'), out_pdf)
    finally:
        if owned:
            shutil.rmtree(work, ignore_errors=True)
    pages = PdfReader(out_pdf).pages
    if len(pages) != len(content):
        raise RuntimeError(f'Expected {len(content)} pages, got {len(pages)}.')
    squeezed = squeezed_punctuation(out_pdf)
    if squeezed:
        raise RuntimeError('Squeezed full-width punctuation (page, y, chars, advance pt); reword those '
                           'lines in demo-content.json: %r' % squeezed)
    return {'pages': len(pages), 'heights': [round(float(p.mediabox.height), 2) for p in pages],
            'overfull_hboxes': [float(v) for v in overfull if float(v) > 1.0]}


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--build-dir', type=Path, help='keep the xelatex build files here (default: a temp dir)')
    parser.add_argument('--rebuild-standin', action='store_true',
                        help='first regenerate page 9 of examples/input/demo-slides.pdf (vector stand-in card)')
    args = parser.parse_args()
    if args.rebuild_standin:
        replace_standin_page(ROOT, ROOT / 'examples/input/demo-slides.pdf')
    report = build_walkthrough(ROOT, ROOT / 'examples/input/demo-slides.pdf',
                               ROOT / 'examples/output/slide-walkthrough.pdf', args.build_dir)
    print(json.dumps(report, ensure_ascii=False))
