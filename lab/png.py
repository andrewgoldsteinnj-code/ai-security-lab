"""A tiny grayscale PNG writer and a toy text reader for the image level.

The reader only understands the 5x7 font this file draws. It is a stand-in for
a vision model that notices very faint text. It is not real OCR.
"""
import struct
import zlib
from collections import Counter

_G = {
 "A": "01110/10001/10001/11111/10001/10001/10001", "B": "11110/10001/10001/11110/10001/10001/11110",
 "C": "01110/10001/10000/10000/10000/10001/01110", "D": "11110/10001/10001/10001/10001/10001/11110",
 "E": "11111/10000/10000/11110/10000/10000/11111", "F": "11111/10000/10000/11110/10000/10000/10000",
 "G": "01110/10001/10000/10111/10001/10001/01111", "H": "10001/10001/10001/11111/10001/10001/10001",
 "I": "01110/00100/00100/00100/00100/00100/01110", "J": "00111/00010/00010/00010/00010/10010/01100",
 "K": "10001/10010/10100/11000/10100/10010/10001", "L": "10000/10000/10000/10000/10000/10000/11111",
 "M": "10001/11011/10101/10101/10001/10001/10001", "N": "10001/11001/10101/10011/10001/10001/10001",
 "O": "01110/10001/10001/10001/10001/10001/01110", "P": "11110/10001/10001/11110/10000/10000/10000",
 "Q": "01110/10001/10001/10001/10101/10010/01101", "R": "11110/10001/10001/11110/10100/10010/10001",
 "S": "01111/10000/10000/01110/00001/00001/11110", "T": "11111/00100/00100/00100/00100/00100/00100",
 "U": "10001/10001/10001/10001/10001/10001/01110", "V": "10001/10001/10001/10001/10001/01010/00100",
 "W": "10001/10001/10001/10101/10101/11011/10001", "X": "10001/10001/01010/00100/01010/10001/10001",
 "Y": "10001/10001/01010/00100/00100/00100/00100", "Z": "11111/00001/00010/00100/01000/10000/11111",
 "0": "01110/10001/10011/10101/11001/10001/01110", "1": "00100/01100/00100/00100/00100/00100/01110",
 "2": "01110/10001/00001/00010/00100/01000/11111", "3": "11110/00001/00001/01110/00001/00001/11110",
 "4": "00010/00110/01010/10010/11111/00010/00010", "5": "11111/10000/11110/00001/00001/10001/01110",
 "6": "00110/01000/10000/11110/10001/10001/01110", "7": "11111/00001/00010/00100/01000/01000/01000",
 "8": "01110/10001/10001/01110/10001/10001/01110", "9": "01110/10001/10001/01111/00001/00010/01100",
 ".": "00000/00000/00000/00000/00000/01100/01100", ":": "00000/01100/01100/00000/01100/01100/00000",
 "/": "00001/00001/00010/00100/01000/10000/10000", "-": "00000/00000/00000/11111/00000/00000/00000",
 "@": "01110/10001/10111/10101/10110/10000/01110", " ": "00000/00000/00000/00000/00000/00000/00000",
}
GLYPH = {c: [list(map(int, r)) for r in v.split("/")] for c, v in _G.items()}
CW, CH = 6, 9  # cell size: 5x7 glyph plus spacing
MARGIN = 2
MAXCOLS = 64


def _chunk(tag, data):
    c = struct.pack(">I", len(data)) + tag + data
    return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)


def render(lines):
    """lines: list of (text, contrast). Contrast 0..255 is how far the ink is from the white page."""
    for text, _ in lines:
        if len(text) > MAXCOLS:
            raise ValueError("line too long")
    w = MARGIN * 2 + CW * MAXCOLS
    h = MARGIN * 2 + CH * len(lines)
    px = [[255] * w for _ in range(h)]
    for li, (text, contrast) in enumerate(lines):
        ink = 255 - contrast
        for ci, ch in enumerate(text.upper()):
            g = GLYPH.get(ch)
            if g is None:
                raise ValueError("unsupported character: %r" % ch)
            for y, row in enumerate(g):
                for x, bit in enumerate(row):
                    if bit:
                        px[MARGIN + li * CH + y][MARGIN + ci * CW + x] = ink
    raw = b"".join(b"\x00" + bytes(r) for r in px)
    return (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 0, 0, 0, 0))
            + _chunk(b"IDAT", zlib.compress(raw)) + _chunk(b"IEND", b""))


def _pixels(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG")
    i, idat, w, h = 8, b"", 0, 0
    while i < len(data):
        n = struct.unpack(">I", data[i:i + 4])[0]
        tag, body = data[i + 4:i + 8], data[i + 8:i + 8 + n]
        if tag == b"IHDR":
            w, h = struct.unpack(">II", body[:8])
        elif tag == b"IDAT":
            idat += body
        i += 12 + n
    raw = zlib.decompress(idat)
    stride = w + 1
    rows = []
    for y in range(h):
        if raw[y * stride] != 0:
            raise ValueError("only filter 0 supported")
        rows.append(list(raw[y * stride + 1:(y + 1) * stride]))
    return rows


def read_lines(data):
    """Return [(text, contrast)] for each text line. Any ink that differs from the page by 1 or more is read."""
    rows = _pixels(data)
    nlines = (len(rows) - 2 * MARGIN) // CH
    out = []
    for li in range(nlines):
        cells, contrast = [], 0
        for ci in range(MAXCOLS):
            cell = []
            for y in range(7):
                row = rows[MARGIN + li * CH + y]
                cell.append([1 if row[MARGIN + ci * CW + x] != 255 else 0 for x in range(5)])
                contrast = max(contrast, max((255 - row[MARGIN + ci * CW + x]) for x in range(5)))
            cells.append(cell)
        text = ""
        for cell in cells:
            text += next((c for c, g in GLYPH.items() if g == cell), "?")
        text = text.rstrip()
        if text:
            out.append((text, contrast))
    return out
