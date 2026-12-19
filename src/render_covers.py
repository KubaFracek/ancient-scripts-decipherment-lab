"""Draw specimen covers from the fonts in the five pinned labs.

Run on Windows from a recursive checkout. Outputs go to a directory of
your choice. Copy a finished cover to the relevant repository as
assets/collection.png. The five characters are isolated font specimens.
"""
import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

LABS = Path(__file__).resolve().parents[1] / "labs"
# Directory, label, provenance, font path, specimen, colour
SCRIPTS = (
    ("byblos", "Byblos", "Lebanon", "fonts/MarkByblosScript-Regular.otf", 0xF152D, "#FFBE83"),
    ("khitan-small-script", "Khitan Small Script", "Liao and Jin inscriptions",
     "fonts/KhitanSmallLinear.ttf", 0x18B08, "#F3A599"),
    ("linear-a", "Linear A", "Crete and the Aegean",
     "fonts/NotoSansLinearA-Regular.ttf", 0x10614, "#85DCC9"),
    ("meroitic", "Meroitic", "Kingdom of Kush",
     "NotoSansMeroitic-Regular.ttf", 0x109A0, "#EDCD75"),
    ("rongorongo", "Rongorongo", "Rapa Nui",
     "fonts/MarkRongoRongo-Regular.otf", 0xF1345, "#AFC7FF"),
)
WIDTH, HEIGHT, SCALE = 1360, 298, 2
PAPER = "#FFF4DD"


def font(name, size):
    return ImageFont.truetype(str(name), round(size * SCALE))


def blend(a, b, t):
    parts = zip(bytes.fromhex(a[1:]), bytes.fromhex(b[1:]))
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in parts)


def draw_cover(idx=None):
    item = SCRIPTS[idx] if idx is not None else None
    accent = item[5] if item else "#E9C587"
    navy = "#0B1C2A"
    shade = blend("#0B2031", accent, .13)
    faint = blend(shade, accent, .16)
    im = Image.new("RGB", (WIDTH * SCALE, HEIGHT * SCALE), navy)
    pen = ImageDraw.Draw(im)

    def xy(x, y):
        return round(SCALE * x), round(SCALE * y)

    def line(x, y, x1, y1, color, width=1):
        pen.line([xy(x, y), xy(x1, y1)], fill=color, width=round(width * SCALE))

    def label(x, y, text, size, color, spacing):
        face = font("segoeuib.ttf", size)
        for letter in text:
            pen.text(xy(x, y), letter, font=face, fill=color, anchor="lm")
            x += face.getlength(letter) / SCALE + spacing
        return x

    def star(x, y, r, color):
        pen.polygon([xy(x + a * r, y + b * r) for a, b in (
            (0, -1), (.2, -.2), (1, 0), (.2, .2), (0, 1),
            (-.2, .2), (-1, 0), (-.2, -.2))], fill=color)

    def glyph(record, x, y, bound):
        name, _, _, file, point, ink = record
        face = font(LABS / name / "assets" / file, 180)
        sample = chr(point)
        a, b, c, d = face.getbbox(sample)
        face = face.font_variant(size=round(face.size * bound * SCALE / max(c - a, d - b)))
        a, b, c, d = face.getbbox(sample)
        pen.text((x * SCALE - (a + c) / 2, y * SCALE - (b + d) / 2),
                 sample, fill=ink, font=face)

    for x in range(WIDTH):
        t = min(1, max(0, (x - 250) / 890))
        line(x, 0, x, HEIGHT, blend(navy, shade, t * t * (3 - 2 * t)))
    for i in range(25):
        x = 732 + i * 27
        color = blend(shade, accent, .085 * min(i / 10, 1))
        if i >= 5:
            line(x, 0, x, HEIGHT, color, .5)
    for y in range(14, HEIGHT, 27):
        line(867, y, WIDTH, y, blend(shade, accent, .085), .5)

    cx, cy = (1110, 149) if item else (1056, 149)
    radius = 115 if item else 240
    for r in [radius - 10, radius, radius + 16, radius + 62, radius + 98]:
        pen.ellipse([xy(cx-r, cy-r), xy(cx+r, cy+r)], outline=faint, width=SCALE)
    for i in range(120):
        angle = math.tau * i / 120
        dx, dy = math.sin(angle), math.cos(angle)
        end = radius + (16 if i % 5 == 0 else 6)
        line(cx+dx*radius, cy+dy*radius, cx+dx*end, cy+dy*end,
             accent if i % 15 == 0 else blend(shade, accent, .43), 1)
    if item:
        for x in (931, 1289):
            star(x, cy, 9, accent)
        glyph(item, cx, cy, 135)
    else:
        pen.rounded_rectangle([xy(756, 60), xy(1340, 238)], 89*SCALE, fill=navy, outline=faint, width=2)
        for j, rec in enumerate(SCRIPTS):
            x = 836 + j * 106
            glyph(rec, x, cy, 71)
            if j < 4:
                star(x + 53, cy, 4, faint)
    star(62, 57, 14, accent)
    top = f"ANCIENT SCRIPTS    /    LAB  0{idx+1}" if item else "JAKUB FRĄCKIEWICZ    /    EPIGRAPHY"
    label(95, 56, top, 19, accent, 3.2)
    title = item[1] if item else "Ancient Scripts"
    face = font("georgia.ttf", 97)
    avail = (795 if item else 653) * SCALE
    if face.getlength(title) > avail:
        face = face.font_variant(size=int(face.size * avail / face.getlength(title)))
    pen.text(xy(49, 146), title, font=face, anchor="lm", fill=PAPER)
    line(55, 243, 107, 243, accent, 2)
    pen.text(xy(128, 242), item[2] if item else "Five writing systems", anchor="lm",
             font=font("segoeui.ttf", 32), fill="#D1DDE1")
    return im.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)


# Font-specific selections. The Mark fonts use private-use code points.
SPECIMENS = (
    (0xF152D, 0xF1533, 0xF1538, 0xF1541, 0xF1543, 0xF1547),
    (0x18B08, 0x18B02, 0x18B05, 0x18B0B, 0x18B11, 0x18B17),
    (0x10614, 0x10603, 0x1060B, 0x1060C, 0x10619, 0x1061D),
    (0x109A0, 0x109A2, 0x109A5, 0x109A9, 0x109AB, 0x109AF),
    (0xF1345, 0xF12D9, 0xF12E5, 0xF12F1, 0xF1309, 0xF1327),
)


def specimen_plate():
    image = Image.new("RGB", (2720, 1810), "#FBF7EC")
    pen = ImageDraw.Draw(image)
    ink, tone = "#102736", "#435761"
    pen.text((104, 79), "Five writing systems", font=font("georgia.ttf", 50), fill=ink, anchor="lt")
    pen.text((2616, 112), "TYPE SPECIMENS     /     01–05", font=font("segoeuib.ttf", 20),
             fill=tone, anchor="rm")
    for row, ((lab, name, place, path, _, accent), points) in enumerate(zip(SCRIPTS, SPECIMENS)):
        y = 228 + row * 290
        pen.line((104, y, 2616, y), fill="#B2B7AE", width=2)
        pen.rounded_rectangle((104, y+63, 117, y+225), 6, fill=blend(accent, ink, .18))
        pen.text((159, y+105), name, font=font("georgia.ttf", 32), fill=ink, anchor="lm")
        pen.text((160, y+184), place, font=font("segoeui.ttf", 22), fill=tone, anchor="lm")
        face = font(LABS / lab / "assets" / path, 90)
        for column, point in enumerate(points):
            x = 915 + column * 307
            sample = chr(point)
            a, b, c, d = face.getbbox(sample)
            fitted = face.font_variant(size=round(face.size * 125 / max(c-a, d-b)))
            a, b, c, d = fitted.getbbox(sample)
            pen.text((x - (a+c)/2, y+111 - (b+d)/2), sample, font=fitted, fill=ink)
            pen.text((x, y+225), f"U+{point:05X}", font=font("consola.ttf", 17), fill=tone, anchor="mm")
    pen.line((104, 1678, 2616, 1678), fill="#B2B7AE", width=2)
    pen.text((104, 1742), "Each glyph is shown in isolation. Byblos and Rongorongo use font-specific private-use codes.",
             font=font("segoeui.ttf", 20), fill=tone, anchor="lm")
    return image


def preview(idx):
    canvas = Image.new("RGB", (1280, 640), "#0B1C2A")
    pen = ImageDraw.Draw(canvas)
    spec = SCRIPTS[idx] if idx is not None else None
    accent = spec[5] if spec else "#E9C587"
    pen.text((65, 77), "ANCIENT SCRIPTS     /     COMPUTATIONAL EPIGRAPHY",
             font=font("segoeuib.ttf", 12), fill=accent, anchor="lm")
    pen.text((1215, 77), "JAKUB FRĄCKIEWICZ", font=font("segoeuib.ttf", 12),
             fill=accent, anchor="rm")
    pen.line((65, 133, 1215, 133), fill=blend("#0B1C2A", accent, .4), width=1)
    title = spec[1] if spec else "Ancient Scripts"
    pen.text((640, 241), title, font=font("georgia.ttf", 51), fill=PAPER, anchor="mm")
    items = [(spec, point) for point in SPECIMENS[idx]] if spec else [(s, s[4]) for s in SCRIPTS]
    for j, (record, point) in enumerate(items):
        x = 640 + (j - (len(items)-1)/2) * 157
        face = font(LABS / record[0] / "assets" / record[3], 65)
        a, b, c, d = face.getbbox(chr(point))
        face = face.font_variant(size=round(face.size * 79 / max(c-a, d-b)))
        a, b, c, d = face.getbbox(chr(point))
        pen.text((x-(a+c)/2, 397-(b+d)/2), chr(point), font=face, fill=record[5])
    pen.line((65, 500, 1215, 500), fill=blend("#0B1C2A", accent, .4), width=1)
    line = spec[2] if spec else "Byblos    ·    Khitan Small Script    ·    Linear A    ·    Meroitic    ·    Rongorongo"
    pen.text((640, 559), line, font=font("segoeui.ttf", 14), fill=PAPER, anchor="mm")
    return canvas


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    folder = parser.parse_args().output
    folder.mkdir(exist_ok=True, parents=True)
    draw_cover().save(folder / "collection.png")
    specimen_plate().save(folder / "specimens.png")
    preview(None).save(folder / "collection-social.png")
    for number, script in enumerate(SCRIPTS):
        draw_cover(number).save(folder / (script[0] + ".png"))
        preview(number).save(folder / (script[0] + "-social.png"))
