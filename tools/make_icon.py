"""Make assets/h_image_viewer.ico: a photo of mountains in a white frame, with a golden star ("Habyeol", the maker's
name, is about stars) over its top-right corner, like the icon of H PDF Reader.

Usage: python tools\\make_icon.py
Draws an SVG with Qt and writes one PNG-compressed image per size (16-256 px) into a hand-made .ico container,
because Qt's ico writer stores only a single image. Below 48 px (taskbar, title bar) the frame gets thicker edges
and a larger star.
"""
import os
import struct
import sys

from PySide6.QtCore import QBuffer, QByteArray, QIODevice, QRectF, Qt
from PySide6.QtGui import QGuiApplication, QImage, QPainter
from PySide6.QtSvg import QSvgRenderer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET = os.path.join(ROOT, "assets", "h_image_viewer.ico")
SIZES = (16, 20, 24, 32, 40, 48, 64, 128, 256)
EDGE = "#2A3C86"


def star(x, y, r, fill, waist):
    """Four-pointed star; waist = how far the sides stay from the centre."""
    a = r * waist
    return (f'<path fill="{fill}" d="M{x} {y - r}Q{x + a} {y - a} {x + r} {y}Q{x + a} {y + a} {x} {y + r}'
            f'Q{x - a} {y + a} {x - r} {y}Q{x - a} {y - a} {x} {y - r}Z"/>')


def svg(small):
    """The icon on a 512 x 512 canvas."""
    width = 26 if small else 14
    if small:
        stars = star(372, 138, 140, "#FFFFFF", .24) + star(372, 138, 118, "url(#gold)", .22)
    else:
        stars = star(376, 146, 128, "#FFFFFF", .22) + star(376, 146, 108, "url(#gold)", .19)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE68A"/>
<stop offset="1" stop-color="#FFB92A"/></linearGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6FB6F7"/>
<stop offset="1" stop-color="#D6EEFF"/></linearGradient></defs>
<rect x="34" y="104" width="444" height="354" rx="34" fill="#FFFFFF" stroke="{EDGE}" stroke-width="{width}"/>
<rect x="66" y="136" width="380" height="290" fill="url(#sky)"/>
<path d="M66 392L180 230L320 426H66Z" fill="#3E9B5F"/>
<path d="M208 426L330 290L446 412V426Z" fill="#2C7A49"/>{stars}</svg>'''


def icon(size):
    img = QImage(size, size, QImage.Format.Format_ARGB32_Premultiplied)
    img.fill(Qt.GlobalColor.transparent)
    p = QPainter(img)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    QSvgRenderer(QByteArray(svg(size < 48).encode())).render(p, QRectF(0, 0, size, size))
    p.end()
    return img


def png_bytes(img):
    data = QByteArray()
    buf = QBuffer(data)
    buf.open(QIODevice.OpenModeFlag.WriteOnly)
    img.save(buf, "PNG")
    return bytes(data)


def write_ico(path, images):
    """images: [(size, PNG bytes)]"""
    head = struct.pack("<HHH", 0, 1, len(images))
    offset = len(head) + 16 * len(images)
    entries, blobs = b"", b""
    for size, png in images:
        dim = 0 if size >= 256 else size   # 0 means 256 in the ico directory
        entries += struct.pack("<BBBBHHII", dim, dim, 0, 0, 1, 32, len(png), offset + len(blobs))
        blobs += png
    with open(path, "wb") as f:
        f.write(head + entries + blobs)


def main():
    app = QGuiApplication(sys.argv)  # noqa: F841 - painting needs a GUI application
    write_ico(TARGET, [(n, png_bytes(icon(n))) for n in SIZES])
    print("written", TARGET)


if __name__ == "__main__":
    main()
