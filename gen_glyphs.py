"""Offline type preparation for the 4 December 2026 entry.

The grading sandbox runs main.py with the Python standard
library only and no font files, so letterforms are baked in
advance: Pillow draws each DejaVu glyph once, here, and the
result is stored in glyphs.py as compact 4-bit alpha maps.
Run this script once at build time; main.py never imports it.
"""
import base64
import zlib

from PIL import Image, ImageDraw, ImageFont

FONT_FILES = {
    "SERIFB": ("/usr/share/fonts/truetype/dejavu/"
               "DejaVuSerif-Bold.ttf", 120),
    "SERIF": ("/usr/share/fonts/truetype/dejavu/"
              "DejaVuSerif.ttf", 120),
    "SANS": ("/usr/share/fonts/truetype/dejavu/"
             "DejaVuSans.ttf", 60),
    "SANSB": ("/usr/share/fonts/truetype/dejavu/"
              "DejaVuSans-Bold.ttf", 60),
}

PUNCT = "€·—–×−°’‘“”•…±àáâäåæçèéêëìíîïñòóôöøùúûüýÿß"
PUNCT += "ÀÁÂÄÅÆÇÈÉÊËÌÍÎÏÑÒÓÔÖØÙÚÛÜÝ✓✗★●○▲▼←→↑↓¡¿"
LETTERS = [chr(code) for code in range(32, 127)] + list(PUNCT)


def bake(path, em_size):
    """Return {char: (advance, x_off, y_off, w, h, code)}."""
    face = ImageFont.truetype(path, em_size)
    baked = {}
    for char in LETTERS:
        step = int(round(face.getlength(char)))
        sheet = Image.new("L", (em_size * 3, em_size * 3), 0)
        ImageDraw.Draw(sheet).text(
            (em_size, em_size), char, font=face, fill=255,
            anchor="la")
        bounds = sheet.getbbox()
        if bounds is None:
            baked[char] = (step, 0, 0, 0, 0, "")
            continue
        left, top, right, bottom = bounds
        tile = sheet.crop(bounds)
        width, height = tile.size
        pixels = list(tile.getdata())
        nibbles = bytearray()
        for pos in range(0, len(pixels), 2):
            high = pixels[pos] // 17
            low = pixels[pos + 1] // 17 if pos + 1 < len(pixels) else 0
            nibbles.append((high << 4) | low)
        packed = base64.b85encode(
            zlib.compress(bytes(nibbles), 9)).decode("ascii")
        baked[char] = (step, left - em_size, top - em_size,
                       width, height, packed)
    return baked


def main():
    lines = ['"""Baked DejaVu alpha maps. See gen_glyphs.py."""']
    for face_name, (path, em_size) in FONT_FILES.items():
        glyphs = bake(path, em_size)
        lines.append(f"{face_name} = ({em_size}, {path!r}, {{")
        for char in LETTERS:
            adv, ox, oy, w, h, code = glyphs[char]
            lines.append(
                f"    {char!r}: ({adv}, {ox}, {oy}, {w}, {h}, "
                f"{code!r}),")
        lines.append("})")
        lines.append("")
    with open("glyphs.py", "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))
    print("glyphs.py written")


if __name__ == "__main__":
    main()
