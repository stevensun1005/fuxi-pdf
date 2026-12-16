#!/usr/bin/env python3
"""Flag pseudo-math written as plain text in a LaTeX file.

Every formula, symbol and variable in a fuxi-pdf output is typeset as LaTeX math: ``$O(n\\log n)$``,
not "O(n log n)"; ``$\\sum_i x_i$``, not "sum_i x_i"; ``$x\\le y$``, not "x <= y" or "x ≤ y".
This script removes everything that is legitimately not prose and reports what still looks like math
in the remaining text.

Removed before checking (never flagged):
  * comments; the preamble (only the text between \\begin{document} and \\end{document} is checked;
    a fragment without \\begin{document} is checked whole). A % inside \\verb|..|, \\lstinline,
    \\mintinline, \\url{..}, the URL of \\href and verbatim-like environments is literal, not a comment;
  * math: $...$, $$...$$, \\(...\\), \\[...\\], \\ensuremath{...} and the environments equation, align,
    gather, multline, flalign, alignat, eqnarray, math, displaymath (starred too); table columns typeset
    as math with >{$}c<{$} (or >{$\\displaystyle}r<{$}) in tabular, tabularx, longtable ... Inside math, the
    argument of \\text, \\textrm, \\textup, \\textit, \\textbf, \\textsf, \\textnormal, \\mbox, \\hbox,
    \\intertext, \\shortintertext and \\note is text again and is checked (math nested in it is math);
  * code: verbatim, Verbatim, BVerbatim, lstlisting, minted, comment, filecontents, code and
    environments named with --code-env; \\verb, \\lstinline, \\mintinline, \\texttt, \\code, \\path and
    commands named with --code-cmd; TikZ pictures (tikzpicture, pgfpicture, \\tikz ...;);
  * addresses and names: \\url, \\nolinkurl, the URL of \\href, \\label/\\ref/\\cite..., \\input,
    \\includegraphics, \\usepackage, colour names (\\color, \\textcolor, \\colorbox, ...), lengths,
    geometry and box options, table column specifications, optional arguments of \\begin and of the
    commands above, and a key=value optional argument of any other command (\\foo[width=3cm]{..});
    the optional [title] of an environment declared as math (math-env=board) is text and is checked;
  * escaped characters (\\$ \\% \\& \\#). Braces, \\allowbreak, \\- and similar print nothing and are
    dropped before matching, so "x\\_\\allowbreak{}i" is read as x_i. An escaped underscore inside a
    word is an identifier (max\\_len, p\\_value, write\\_back); a single letter with a one- or
    two-character escaped subscript (a\\_i, x\\_\\{ij\\}, D\\_1) is flagged as script, and so are
    sum/prod/sqrt/log/ln/lim/max/min/argmax/argmin/int followed by an escaped underscore and a
    single-character or braced subscript ("sum\\_i", "log\\_2"). Code identifiers go in \\texttt.

Flagged in the remaining text:
  ascii-operator  <=  >=  !=  ==  ->  -->  =>  <=>  between two operands ("x <= y", "a->b")
  ascii-equation  a = between two operands ("A = MTTF / (MTTF + MTTR)", "x=1")
  ascii-compare   a lone < or > between ASCII operands, with or without spaces ("p < 0.05", "p < .05", "a<b")
  script          x^2, a_i, x_{ij}, n\\^{}2, a\\_i, x\\textsuperscript{2}, a\\textsubscript{i}
  times           2x2, 3 x 3 (the letter x between numbers; hexadecimal 0x1F is not matched)
  function        sum_ / sqrt( / log2 / log10 / log( / ln( / exp( / sin( ... written as words; "log n",
                  "n log n", "lg n", "ln x"
  big-o           O(...), O (...), o(...), Theta(...), Omega(...), Θ(...), Ω(...) in text
  probability     P(A|B), Pr(..|..), E(..|..) with a bar; E[X], Var[X], Var(X), Cov(X,Y), Pr[A], Pr(A)
  unicode         math symbols in text mode: ≤ ≥ ≠ ≈ ≡ ≅ ∝ ∼ ± ∓ × ÷ ∑ ∏ ∫ √ ∞ ∂ ∇ ∈ ∉ ∋ ⊂ ⊃ ⊆ ⊇ ∪ ∩ ∅
                  ∀ ∃ ¬ ∧ ∨ ⊕ ⊗ ⇒ ⇐ ⇔ ⌊ ⌋ ⌈ ⌉ ‖ ⟨ ⟩ ℝ ℕ ℤ ℚ ℂ ≪ ≫ ∘ ∖ ⊥ ∥ ℓ ½ ¼ ¾ ∴ ∵ ∠, the minus sign
                  U+2212, the full-width ＝ ＜ ＞, Greek letters α–ω, Α–Ω and Unicode super/subscripts
                  ⁰–⁹ ⁺ ⁻ ⁿ ₀–₉ ᵢ ⱼ ("p²"); text commands that print them (\\texttimes, \\textpm,
                  \\textdiv, \\textminus, \\textless, \\textgreater, \\textsurd, ...)
Not flagged (documented exclusions): · (middle dot) and the arrows → ← ↔ ⟶ ⟵ used as prose
separators; dashes, °, µ and \\textmu (micro sign), primes; ordinals (1\\textsuperscript{st});
single letters or "N+1" written as words (too noisy).

Cannot catch: pseudo-math in the preamble or inside macro definitions; formulas typed as words
("n squared"); a symbol a custom macro expands to; text drawn in images; a cell of a math column
that a \\multicolumn moves. Chemistry such as H\\textsubscript{2}O is flagged: write \\ce{H2O} or
math. Low false positives matter more than recall: when this passes, still look at the rendered PDF.

A file whose own environments or macros are math or code says so in a comment line, read before
comments are removed (the same as the command-line options):
  % check_inline_math: math-env=board code-env=mycode code-cmd=inlinecode text-cmd=note

Usage: python scripts/check_inline_math.py FILE.tex [FILE.tex ...] [--json] [--math-env NAME] ...
Exit code 0 when every file passes, 1 when any file has a finding, 2 on a read error.
"""
import argparse
import json
import re
import sys
from pathlib import Path

MATH_ENVS = {name + star for name in ('equation', 'align', 'gather', 'multline', 'flalign', 'alignat',
                                      'eqnarray', 'math', 'displaymath', 'dmath') for star in ('', '*')}
CODE_ENVS = {'verbatim', 'verbatim*', 'Verbatim', 'Verbatim*', 'BVerbatim', 'LVerbatim', 'lstlisting',
             'minted', 'comment', 'filecontents', 'filecontents*', 'code', 'tikzpicture', 'pgfpicture'}
TEXT_IN_MATH = {'text', 'textrm', 'textup', 'textit', 'textbf', 'textsf', 'textnormal', 'mbox', 'hbox',
                'intertext', 'shortintertext', 'note'}
CODE_CMDS = {'texttt', 'code', 'path', 'detokenize'}
# command -> number of mandatory arguments that are names/addresses/sizes (optional args are masked too)
MASK_ARGS = {
    'url': 1, 'nolinkurl': 1, 'href': 1, 'hyperlink': 1, 'hypertarget': 1, 'hyperref': 0,
    'label': 1, 'ref': 1, 'eqref': 1, 'pageref': 1, 'autoref': 1, 'cref': 1, 'Cref': 1, 'nameref': 1,
    'cite': 1, 'citep': 1, 'citet': 1, 'nocite': 1, 'input': 1, 'include': 1, 'includegraphics': 1,
    'includepdf': 1, 'lstinputlisting': 1, 'inputminted': 2, 'usepackage': 1, 'RequirePackage': 1,
    'documentclass': 1, 'bibliography': 1, 'bibliographystyle': 1, 'pdfbookmark': 2, 'qrcode': 1,
    'color': 1, 'textcolor': 1, 'colorbox': 1, 'fcolorbox': 2, 'pagecolor': 1, 'definecolor': 3,
    'colorlet': 2, 'rowcolor': 1, 'cellcolor': 1, 'arrayrulecolor': 1, 'setlength': 2, 'addtolength': 2,
    'setcounter': 2, 'addtocounter': 2, 'stepcounter': 1, 'vspace': 1, 'vspace*': 1, 'hspace': 1,
    'hspace*': 1, 'rule': 2, 'raisebox': 1, 'parbox': 1, 'makebox': 0, 'framebox': 0, 'resizebox': 2,
    'scalebox': 1, 'fontsize': 2, 'fontfamily': 1, 'multicolumn': 2, 'cline': 1, 'cmidrule': 1,
    'pagestyle': 1, 'thispagestyle': 1, 'pagenumbering': 1, 'newcommand': 2, 'renewcommand': 2,
    'providecommand': 2, 'newenvironment': 3, 'renewenvironment': 3, 'setlist': 1, 'needspace': 1,
    'tikzset': 1, 'pgfplotsset': 1, 'newtcolorbox': 2, 'renewtcolorbox': 2, 'tcbuselibrary': 1,
    'DefineVerbatimEnvironment': 3, 'fvset': 1, 'addfontfeature': 1, 'addfontfeatures': 1, 'fontspec': 1,
    'setsansfont': 1, 'setmathfont': 1, 'setmathrm': 1, 'setCJKmonofont': 1, 'setCJKsansfont': 1,
    'newfontfamily': 2, 'newCJKfontfamily': 2, 'NewDocumentCommand': 3, 'RenewDocumentCommand': 3,
    'captionsetup': 1, 'tcbset': 1, 'setkeys': 2, 'lstset': 1, 'sisetup': 1, 'linespread': 1,
    'setCJKmainfont': 1, 'setmainfont': 1, 'setmonofont': 1, 'hypersetup': 1,
    'geometry': 1, 'newgeometry': 1, 'adjustbox': 1, 'tcbox': 0, 'pgfplotstabletypeset': 1, 'includestandalone': 1,
}
ENV_ARGS = {'tabular': 1, 'tabular*': 2, 'tabularx': 2, 'tabulary': 2, 'longtable': 1, 'array': 1,
            'minipage': 1, 'wrapfigure': 2, 'multicols': 1, 'multicols*': 1}

ALLOWED_UNICODE = '·→←↔⟶⟵'  # prose separators, documented exclusion
UNICODE_MATH = set('≤≥≠≈≡≅∝∼±∓×÷∑∏∫√∞∂∇∈∉∋⊂⊃⊆⊇∪∩∅∀∃¬∧∨⊕⊗⇒⇐⇔⌊⌋⌈⌉‖⟨⟩ℝℕℤℚℂ⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿ₀₁₂₃₄₅₆₇₈₉ᵢⱼ'
                   '\N{MINUS SIGN}≪≫∘∖⊥∥ℓ½¼¾∴∵∠＝＜＞')  # also U+2212 minus and the full-width = < > of Chinese input methods
UNICODE_MATH |= {chr(c) for c in range(0x3B1, 0x3CA)} | {chr(c) for c in range(0x391, 0x3AA)} - {'\u03a2'}
UNICODE_MATH -= set(ALLOWED_UNICODE)
ESC_US = '\x01'  # an escaped underscore in the visible text
MATH = '\x02'  # where a math span starts: an operand for the operator rules ("$x$ = 3")
ZW = '\x03'  # prints nothing (braces, \allowbreak, \-, a command name); dropped before the rules match
# text-mode commands that print a math glyph -> what they print (the normal rules then apply)
TEXT_SYMBOLS = {'texttimes': '×', 'textdiv': '÷', 'textpm': '±', 'textminus': '\N{MINUS SIGN}', 'textless': '<',
                'textgreater': '>', 'textasciicircum': '^', 'textunderscore': ESC_US, 'textlnot': '¬',
                'textsurd': '√', 'textonehalf': '½', 'textonequarter': '¼', 'textthreequarters': '¾',
                'textlangle': '⟨', 'textrangle': '⟩', 'textbardbl': '‖'}
SCRIPT_TEXT_CMDS = {'textsuperscript': '^', 'textsubscript': '_'}
# x\textsuperscript{2}, a\textsubscript{i}, 10\textsuperscript{-3}; not 1\textsuperscript{st}
SCRIPT_ARG = re.compile(r'\s*(?:[-+]?\d+|[A-Za-z])\s*')
SILENT_CMDS = {'allowbreak', 'nobreak', 'relax', 'strut', 'leavevmode', 'ignorespaces', 'nolinebreak'}
TABULAR_ENVS = {'tabular', 'tabular*', 'tabularx', 'tabulary', 'longtable', 'longtable*', 'supertabular', 'xltabular'}

RULES = [
    ('ascii-operator', re.compile(r'[\w)\]' + MATH + r'][ \t]*(<=>|<=|>=|!=|==|-{1,2}>|=>)[ \t]*(?=[\w(\[+\-' + MATH + r'])'),
     'ASCII operator in text; write it in math ($\\le$, $\\ge$, $\\ne$, $=$, $\\to$, $\\Rightarrow$)'),
    ('ascii-equation', re.compile(r'[\w.)\]' + MATH + r'][ \t]*(?<![<>!=])=(?![=>])[ \t]*(?=[\w(\[.\-+' + MATH + r'])'),
     'equation written in text; put it in math ($a=b$)'),
    ('ascii-compare', re.compile(r'(?<![\w<>\-=!])(?:[A-Za-z0-9.]+|' + MATH + r')(?:[ \t]+[<>][ \t]+|[<>])'
                                 r'(?=[A-Za-z0-9.(' + MATH + r'])'),
     'comparison in text; write it in math ($a<b$)'),
    ('script', re.compile(r'[A-Za-z0-9)\]][ \t]*[\^_][ \t]*(?=[\w{(\-])'
                          r'|(?<![A-Za-z0-9' + ESC_US + r'])[A-Za-z]' + ESC_US
                          + r'(?:\{[A-Za-z0-9,]{1,4}\}|[A-Za-z0-9]{1,2}(?![A-Za-z0-9' + ESC_US + r']))'),
     'superscript/subscript written in text; use math ($x^2$, $a_i$), or \\texttt for a code identifier'),
    ('times', re.compile(r'(?<![\w.])\d+ ?x ?\d+(?![\w.])'),
     'dimension written with the letter x; write $2\\times2$'),
    ('function', re.compile(r'(?<![A-Za-z\\])(?:(?:sum|prod|sqrt|log|ln|lim|max|min|argmax|argmin|int)[_' + ESC_US
                            + r'][ \t]{0,2}(?:[(]|[A-Za-z0-9](?![A-Za-z0-9]))'
                            + r'|(?:sqrt|log|ln|exp|sin|cos|tan)[ \t]*[(\[]|log(?:2|10)(?![0-9])'
                            + r'|(?:log|lg|ln)[ \t]+[nNmkx](?![A-Za-z0-9]))'),
     'function written as a word; use \\sum_i, \\sqrt{}, \\log_2, \\log n, \\ln in math'),
    ('big-o', re.compile(r'(?<![A-Za-z/\\])(?:O ?|o|Theta|Omega|Θ|Ω)\((?=[^()\n]*[A-Za-z0-9])[^()\n]{0,40}\)'),
     'asymptotic notation in text; write $O(n\\log n)$'),
    ('probability', re.compile(r'(?<![A-Za-z\\])(?:(?:P|Pr|E|Var|Cov)\([^()|\n]*\|[^()\n]*\)'
                               r'|(?:E|Var|Cov|Pr)\[[^\]\n]{1,30}\]|(?:Var|Cov|Pr)\([^()\n]{1,30}\))'),
     'probability written in text; write $\\Pr(A\\mid B)$, $\\mathbb{E}[X]$, $\\operatorname{Var}(X)$'),
]


VERBATIM_ENVS = {'verbatim', 'verbatim*', 'Verbatim', 'Verbatim*', 'BVerbatim', 'LVerbatim', 'lstlisting',
                 'minted', 'filecontents', 'filecontents*', 'code'}
CONTROL_WORD = re.compile(r'\\([A-Za-z]+\*?)')


def _brace_end(line, i, open_='{', close='}'):
    """line[i] == open_; index after the matching close on this line (escapes skipped), or len(line)."""
    depth, j = 0, i
    while j < len(line):
        ch = line[j]
        if ch == '\\':
            j += 2
            continue
        if ch == open_:
            depth += 1
        elif ch == close:
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    return len(line)


def _verbatim_end(line, j):
    """j just after \\verb / \\lstinline / \\mintinline{lang} (and its options): index after the
    delimited argument, which may hold a literal %."""
    while j < len(line) and line[j] in ' \t':
        j += 1
    if j >= len(line):
        return j
    if line[j] == '{':
        return _brace_end(line, j)
    end = line.find(line[j], j + 1)
    return len(line) if end < 0 else end + 1


def strip_comments(src, verbatim_envs=()):
    """Blank out % comments (keeping length and newlines); \\% stays. A % inside \\verb|..|,
    \\lstinline, \\mintinline, \\url{..}, the URL of \\href and verbatim-like environments is
    literal text there, not a comment, and is kept."""
    envs = VERBATIM_ENVS | set(verbatim_envs)
    out, inside = [], None
    for line in src.split('\n'):
        i, cut = 0, len(line)
        if inside:
            end = line.find('\\end{' + inside + '}')
            if end < 0:
                out.append(line)
                continue
            i, inside = end + len(inside) + 6, None
        while i < len(line):
            ch = line[i]
            if ch == '%':
                cut = i
                break
            if ch != '\\':
                i += 1
                continue
            word = CONTROL_WORD.match(line, i)
            if not word:
                i += 2  # \% \\ \{ ...
                continue
            name, j = word.group(1), word.end()
            if name in ('verb', 'verb*'):
                i = _verbatim_end(line, j) if j < len(line) and line[j] not in ' \t' else j
            elif name in ('lstinline', 'mintinline'):
                while j < len(line) and line[j] in ' \t':
                    j += 1
                if j < len(line) and line[j] == '[':
                    j = _brace_end(line, j, '[', ']')
                if name == 'mintinline' and j < len(line) and line[j] == '{':
                    j = _brace_end(line, j)
                i = _verbatim_end(line, j)
            elif name in ('url', 'nolinkurl', 'href'):
                k = j
                while k < len(line) and line[k] in ' \t':
                    k += 1
                i = _brace_end(line, k) if k < len(line) and line[k] == '{' else j
            elif name == 'begin':
                env = re.match(r'\s*\{([^{}]*)\}', line[j:])
                i = j + (env.end() if env else 0)
                if env and env.group(1).strip() in envs:
                    inside = env.group(1).strip()
                    end = line.find('\\end{' + inside + '}', i)
                    if end < 0:
                        break
                    i, inside = end + len(inside) + 6, None
            else:
                i = j
        if inside:
            out.append(line)
            continue
        out.append(line[:cut] + ' ' * (len(line) - cut))
    return '\n'.join(out)


class Scanner:
    """Marks which characters of the source are prose (text mode) that should be checked."""

    def __init__(self, src, extra=None):
        extra = extra or {}
        self.src = src
        self.vis = [' ' if ch != '\n' else '\n' for ch in src]
        self.code_envs = CODE_ENVS | set(extra.get('code-env', ()))
        self.code_cmds = CODE_CMDS | set(extra.get('code-cmd', ()))
        self.math_envs = MATH_ENVS | set(extra.get('math-env', ()))
        self.text_cmds = TEXT_IN_MATH | set(extra.get('text-cmd', ()))

    # ---- helpers ----------------------------------------------------------
    def command(self, i):
        """Name of the control word at i (src[i] == '\\'), and the index after it."""
        j = i + 1
        while j < len(self.src) and self.src[j].isalpha():
            j += 1
        if j < len(self.src) and self.src[j] == '*' and j > i + 1:
            name = self.src[i + 1:j + 1]
            if name in MASK_ARGS:
                return name, j + 1
        return self.src[i + 1:j], j

    def skip_space(self, i):
        while i < len(self.src) and self.src[i] in ' \t\n':
            i += 1
        return i

    def group_end(self, i, open_='{', close='}'):
        """i at an opening brace/bracket; return index after its match (escapes skipped)."""
        depth, j = 0, i
        while j < len(self.src):
            ch = self.src[j]
            if ch == '\\':
                j += 2
                continue
            if ch == open_:
                depth += 1
            elif ch == close:
                depth -= 1
                if depth == 0:
                    return j + 1
            j += 1
        return len(self.src)

    def skip_args(self, i, mandatory):
        """Skip `mandatory` {..} args after a command and the optional [..] args before, between and
        right after them (as in \\newtcolorbox{name}[1][default]{options}); return the end index."""
        j = self.skip_optional(i)
        for _ in range(mandatory):
            k = self.skip_space(j)
            if k < len(self.src) and self.src[k] == '{':
                j = self.group_end(k)
            elif k < len(self.src) and self.src[k] == '\\':
                j = self.command(k)[1]
            elif k < len(self.src):
                j = k + 1
            j = self.skip_optional(j)
        return j

    def skip_optional(self, j):
        while True:
            k = self.skip_space(j)
            if k < len(self.src) and self.src[k] == '[':
                j = self.group_end(k, '[', ']')
            elif self.src[k:k + 4] == '(lr)' or self.src[k:k + 3] in ('(l)', '(r)'):  # \cmidrule(lr){2-3}
                j = self.group_end(k, '(', ')')
            else:
                return j

    def math_end(self, i, closer):
        """i is just inside a math delimiter; return (end of the math body, end after the closer)."""
        depth, j = 0, i
        while j < len(self.src):
            if depth == 0 and closer != '}' and self.src.startswith(closer, j):
                return j, j + len(closer)
            ch = self.src[j]
            if ch == '\\':
                j += 2 if j + 1 < len(self.src) and not self.src[j + 1].isalpha() else len(self.command(j)[0]) + 1
                continue
            if ch == '{':
                depth += 1
            elif ch == '}':
                depth -= 1
                if depth < 0 and closer == '}':
                    return j, j + 1
            j += 1
        return len(self.src), len(self.src)

    # ---- modes ------------------------------------------------------------
    def math(self, a, b):
        """Math body: nothing is checked except \\text{...}-style arguments."""
        j = a
        while j < b:
            if self.src[j] == '\\' and j + 1 < b and self.src[j + 1].isalpha():
                name, k = self.command(j)
                if name in self.text_cmds:
                    k = self.skip_space(k)
                    if k < b and self.src[k] == '{':
                        end = self.group_end(k)
                        self.text(k + 1, end - 1)
                        j = end
                        continue
                j = k
            elif self.src[j] == '\\':
                j += 2
            else:
                j += 1

    def text(self, a, b):
        src, i = self.src, a
        while i < b:
            ch = src[i]
            if ch == '\\' and i + 1 < b:
                nxt = src[i + 1]
                if nxt.isalpha():
                    name, k = self.command(i)
                    i = self.control_word(name, k, b, i)
                    continue
                if nxt in '([':
                    body, after = self.math_end(i + 2, '\\)' if nxt == '(' else '\\]')
                    self.vis[i] = MATH
                    self.math(i + 2, body)
                    i = after
                    continue
                self.vis[i + 1] = ZW
                if nxt == '^':
                    self.vis[i] = '^'  # escaped caret renders as ^: "n\^{}2" is still pseudo-math
                elif nxt == '_':
                    self.vis[i] = ESC_US
                elif nxt in '{}':
                    self.vis[i] = nxt  # "x\_\{ij\}"
                elif nxt in '-/':
                    self.vis[i] = ZW  # discretionary hyphen, italic correction
                i += 2
                continue
            if ch == '$':
                closer = '$$' if src.startswith('$$', i) else '$'
                body, after = self.math_end(i + len(closer), closer)
                self.vis[i] = MATH
                self.math(i + len(closer), body)
                i = after
                continue
            if ch in '{}':
                self.vis[i] = ZW  # "x\_\allowbreak{}i" prints as x_i
            elif ch not in '~\n':
                self.vis[i] = ch
            i += 1

    def silence(self, a, b):
        for j in range(a, b):
            if self.vis[j] != '\n':
                self.vis[j] = ZW

    def column_math(self, spec):
        """For a tabular column spec, one flag per column: is the column wrapped in >{$...}...<{$}?"""
        cols, pre, i = [], '', 0

        def group(j):
            end = _brace_end(spec, j) if j < len(spec) and spec[j] == '{' else j
            return spec[j + 1:end - 1] if end > j else '', end

        while i < len(spec):
            ch = spec[i]
            if ch == '>':
                content, i = group(i + 1)
                pre += content
            elif ch in '<@!':
                i = group(i + 1)[1]
            elif ch == '*':
                count, i = group(i + 1)
                sub, i = group(i)
                cols += self.column_math(sub) * (int(count) if count.strip().isdigit() else 1)
            elif ch == '\\':
                word = CONTROL_WORD.match(spec, i)
                i = word.end() if word else i + 2
            elif ch.isalpha():
                i += 1
                for _ in range({'p': 1, 'm': 1, 'b': 1, 'w': 2, 'W': 2, 'P': 1, 'M': 1, 'B': 1}.get(ch, 0)):
                    i = group(i)[1]
                cols.append(pre.count('$') % 2 == 1)
                pre = ''
            else:
                i += 1
        return cols

    def tabular(self, start, env, cols):
        """Scan a tabular body cell by cell: math columns as math, the others as text."""
        src = self.src
        end = src.find('\\end{' + env + '}', start)
        end = len(src) if end < 0 else end
        column, cell, depth, j = 0, start, 0, start

        def flush(stop):
            (self.math if column < len(cols) and cols[column] else self.text)(cell, stop)

        while j < end:
            ch = src[j]
            if ch == '\\':
                if src.startswith('\\\\', j):
                    if depth == 0:
                        flush(j)
                        j = self.skip_optional(j + 2)
                        column, cell = 0, j
                        continue
                    j += 2
                elif j + 1 < end and src[j + 1].isalpha():
                    j = self.command(j)[1]
                else:
                    j += 2
                continue
            if ch == '$' and depth == 0 and not (column < len(cols) and cols[column]):
                closer = '$$' if src.startswith('$$', j) else '$'
                j = self.math_end(j + len(closer), closer)[1]
                continue
            if ch == '{':
                depth += 1
            elif ch == '}':
                depth -= 1
            elif ch == '&' and depth == 0:
                flush(j)
                column, cell = column + 1, j + 1
            j += 1
        flush(end)
        return min(len(src), end + len(env) + 6)

    def control_word(self, name, k, b, start=None):
        src = self.src
        start = k - len(name) - 1 if start is None else start
        if name in SILENT_CMDS:
            self.silence(start, k)
            return k
        if name in TEXT_SYMBOLS:
            self.silence(start, k)
            self.vis[start] = TEXT_SYMBOLS[name]
            return k
        if name in SCRIPT_TEXT_CMDS:
            self.silence(start, k)
            j = self.skip_space(k)
            if j < len(src) and src[j] == '{' and SCRIPT_ARG.fullmatch(src[j + 1:self.group_end(j) - 1]):
                self.vis[start] = SCRIPT_TEXT_CMDS[name]
            return k
        if name in ('verb', 'lstinline'):
            k += src[k:k + 1] == '*'  # \verb*|...|
            k = self.skip_args(k, 0) if name == 'lstinline' else k
            if k < len(src) and src[k] == '{':
                return self.group_end(k)
            end = src.find(src[k], k + 1) if k < len(src) else -1
            return len(src) if end < 0 else end + 1
        if name == 'mintinline':
            return self.skip_args(k, 2)
        if name == 'ensuremath':
            k = self.skip_space(k)
            if k < len(src) and src[k] == '{':
                body, after = self.math_end(k + 1, '}')
                self.math(k + 1, body)
                return after
            return k
        if name == 'tikz':
            end = src.find(';', k)
            return len(src) if end < 0 else end + 1
        if name in ('begin', 'end'):
            k = self.skip_space(k)
            if k >= len(src) or src[k] != '{':
                return k
            close = self.group_end(k)
            env = src[k + 1:close - 1].strip()
            if name == 'end':
                return close
            if env in self.code_envs:
                end = src.find('\\end{' + env + '}', close)
                return len(src) if end < 0 else end + len(env) + 6
            if env in self.math_envs:
                if env not in MATH_ENVS:  # a declared box such as board: its [title] is text
                    while close < len(src) and src[close] == '[':
                        title_end = self.group_end(close, '[', ']')
                        self.text(close + 1, title_end - 1)
                        close = title_end
                end = src.find('\\end{' + env + '}', close)
                end = len(src) if end < 0 else end
                self.math(close, end)
                return end + len(env) + 6
            after = self.skip_args(close, ENV_ARGS.get(env, 0))
            if env in TABULAR_ENVS:  # columns typeset as >{$}c<{$} hold math
                spec, j = '', close
                for _ in range(ENV_ARGS.get(env, 0)):  # the column spec is the last mandatory argument
                    j = self.skip_space(self.skip_optional(j))
                    if j < len(src) and src[j] == '{':
                        end = self.group_end(j)
                        spec, j = src[j + 1:end - 1], end
                cols = self.column_math(spec)
                if any(cols):
                    return self.tabular(after, env, cols)
            return after
        if name in self.code_cmds:
            return self.skip_args(k, 1)
        if name in MASK_ARGS:
            return self.skip_args(k, MASK_ARGS[name])
        if name != 'item' and k < len(src) and src[k] == '[':  # key=value options of any other command
            end = self.group_end(k, '[', ']')
            if re.match(r'\s*[A-Za-z][\w ]*=', src[k + 1:end - 1]):
                return end
        return k


def body_range(src):
    start = src.find('\\begin{document}')
    if start < 0:
        return 0, len(src)
    end = src.find('\\end{document}', start)
    return start + len('\\begin{document}'), len(src) if end < 0 else end


DIRECTIVE = re.compile(r'^\s*%+\s*check_inline_math:(.*)$', re.M)
OPTIONS = ('math-env', 'code-env', 'code-cmd', 'text-cmd')


def directives(source, extra=None):
    """Merge `% check_inline_math: math-env=a,b code-cmd=c` lines of the file into `extra`."""
    merged = {key: set((extra or {}).get(key, ())) for key in OPTIONS}
    for line in DIRECTIVE.findall(source):
        for key, value in re.findall(r'([a-z-]+)=(\S+)', line):
            if key in merged:
                merged[key].update(v for v in value.split(',') if v)
    return merged


def _scan(source, extra=None):
    options = directives(source, extra)
    src = strip_comments(source, options['code-env'])
    scanner = Scanner(src, options)
    scanner.text(*body_range(src))
    return ''.join(scanner.vis)


def visible_text(source, extra=None):
    """The prose the checker reads: same length as `source`, everything else blanked."""
    return _scan(source, extra).replace(ZW, ' ')


def check_text(source, extra=None):
    """Return findings [(line, column, rule, snippet, why)] for one LaTeX source string.

    `extra` maps 'math-env' / 'code-env' / 'code-cmd' / 'text-cmd' to additional names."""
    vis = _scan(source, extra)
    keep = [i for i, ch in enumerate(vis) if ch != ZW]  # characters that print, in order
    compact = ''.join(vis[i] for i in keep)
    keep.append(len(vis))
    lines = source.split('\n')
    starts, pos = [], 0
    for line in lines:
        starts.append(pos)
        pos += len(line) + 1
    hits = {}

    def where(offset):
        lo, hi = 0, len(starts) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if starts[mid] <= offset:
                lo = mid
            else:
                hi = mid - 1
        return lo

    for rule, pattern, why in RULES:
        for match in pattern.finditer(compact):
            hits.setdefault(keep[match.start()], (rule, why, keep[match.end() - 1] + 1))
    for offset, ch in enumerate(vis):
        if ch in UNICODE_MATH:
            hits.setdefault(offset, ('unicode', f'math symbol {ch} in text; put it in math', offset + 1))
    findings, seen, covered = [], set(), -1
    for offset in sorted(hits):
        rule, why, end = hits[offset]
        if offset < covered:  # inside an earlier finding ("log n" within "O(n log n)")
            continue
        covered = end
        line = where(offset)
        column = offset - starts[line]
        if (line, rule) in seen:
            continue
        seen.add((line, rule))
        text = lines[line]
        lo, hi = max(0, column - 30), min(len(text), column + max(end - offset, 1) + 30)
        snippet = ('…' if lo else '') + text[lo:hi].strip() + ('…' if hi < len(text) else '')
        findings.append((line + 1, column + 1, rule, snippet, why))
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('files', nargs='+', type=Path)
    parser.add_argument('--json', action='store_true', help='print findings as JSON')
    parser.add_argument('--math-env', action='append', default=[], help='extra math environment name')
    parser.add_argument('--code-env', action='append', default=[], help='extra verbatim/code environment name')
    parser.add_argument('--code-cmd', action='append', default=[], help='extra inline-code command name')
    parser.add_argument('--text-cmd', action='append', default=[], help='extra command whose argument is text in math')
    args = parser.parse_args(argv)
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    report, failed = {}, False
    for path in args.files:
        try:
            source = path.read_text(encoding='utf-8-sig')
        except OSError as error:
            print(f'ERROR: {path}: {error}', file=sys.stderr)
            return 2
        extra = {'math-env': args.math_env, 'code-env': args.code_env, 'code-cmd': args.code_cmd,
                 'text-cmd': args.text_cmd}
        findings = check_text(source, extra)
        report[str(path)] = findings
        failed |= bool(findings)
    if args.json:
        print(json.dumps({name: [dict(zip(('line', 'column', 'rule', 'snippet', 'why'), f)) for f in found]
                          for name, found in report.items()}, ensure_ascii=False, indent=1))
    else:
        for name, found in report.items():
            if not found:
                print(f'PASS: {name}: no pseudo-math in text mode')
            for line, _column, rule, snippet, why in found:
                print(f'FAIL: {name}:{line}: {snippet} — {why} [{rule}]')
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
