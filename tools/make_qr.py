"""Regenerate assets/typst/fuxi-pdf-qr.svg, the QR code that the Typst template puts on its cover.

    python tools/make_qr.py

Needs the pure-Python ``qrcode`` package (pip install qrcode). The output is
deterministic: same URL, error correction M, no quiet zone (the page margin
around the code is the quiet zone), one square per dark module, no timestamp.
LaTeX templates do not use this file: they draw the code with the ``qrcode``
package from the same URL.
"""
from pathlib import Path

import qrcode
from qrcode.constants import ERROR_CORRECT_M

URL = 'https://github.com/stevensun1005/fuxi-pdf'
MASK = 6
OUT = Path(__file__).resolve().parents[1] / 'assets' / 'typst' / 'fuxi-pdf-qr.svg'


def build(url=URL):
    # mask pattern pinned: qrcode releases differ in which (equally valid) mask they pick,
    # and the committed SVG must not change with the installed version
    qr = qrcode.QRCode(error_correction=ERROR_CORRECT_M, border=0, mask_pattern=MASK)
    qr.add_data(url)
    qr.make(fit=True)
    matrix = qr.get_matrix()
    n = len(matrix)
    # one horizontal run of dark modules per path segment keeps the file small
    parts = []
    for y, row in enumerate(matrix):
        x = 0
        while x < n:
            if row[x]:
                start = x
                while x < n and row[x]:
                    x += 1
                parts.append(f'M{start} {y}h{x - start}v1h-{x - start}z')
            else:
                x += 1
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<!-- QR code for {url} (error correction M, version {qr.version}, '
        f'{n}x{n} modules); regenerate with: python tools/make_qr.py -->\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" '
        f'width="20mm" height="20mm" shape-rendering="crispEdges">\n'
        f'<rect width="{n}" height="{n}" fill="#fff"/>\n'
        f'<path fill="#000" d="{"".join(parts)}"/>\n'
        '</svg>\n'
    )


if __name__ == '__main__':
    OUT.write_text(build(), encoding='utf-8', newline='\n')
    print(f'wrote {OUT.name}')
