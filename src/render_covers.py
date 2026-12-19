"""Draw specimen covers from the fonts in the five pinned labs.

Run on Windows from a recursive checkout. Outputs go to a directory of
your choice. Copy a finished cover to the relevant repository as
assets/collection.png. The five characters are isolated font specimens.
"""
import argparse
if __package__:
    from .pixel_covers import landscape
else:
    from pixel_covers import landscape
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
SCALE = 2
PAPER = "#FFF4DD"


def font(name, size):
    return ImageFont.truetype(str(name), round(size * SCALE))


def blend(a, b, t):
    parts = zip(bytes.fromhex(a[1:]), bytes.fromhex(b[1:]))
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in parts)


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


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    folder = parser.parse_args().output
    folder.mkdir(exist_ok=True, parents=True)

    def draw_cover(number=None, social=False):
        return landscape(number, SCRIPTS, SPECIMENS, LABS, social)

    draw_cover(6).save(folder / "historical.png")
    draw_cover(6, True).save(folder / "historical-social.png")
    draw_cover().save(folder / "collection.png")
    specimen_plate().save(folder / "specimens.png")
    draw_cover(None, True).save(folder / "collection-social.png")
    for number, script in enumerate(SCRIPTS):
        draw_cover(number).save(folder / (script[0] + ".png"))
        draw_cover(number, True).save(folder / (script[0] + "-social.png"))
