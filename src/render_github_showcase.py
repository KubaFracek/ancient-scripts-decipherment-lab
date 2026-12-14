"""Render GitHub Profile Hero Banner & Visual Explainer Infographic using ALL FOUR
authentic epigraphic typefaces (Khitan Small Linear, Noto Sans Linear A,
MarkByblosScript, MarkRongoRongo) — zero AI-garbled glyphs!

Outputs:
  1. D:/Dev/BYBLOS/KubaFracek/assets/banner-epigraphy.png
  2. D:/Dev/BYBLOS/ancient-scripts-decipherment-lab/assets/how_it_works_visual_explainer.png
  3. D:/Dev/BYBLOS/KubaFracek/assets/ancient-scripts-showcase.png (synchronized copy)
"""
from __future__ import annotations

import json
import pathlib
from PIL import Image, ImageDraw, ImageFont

HUB = pathlib.Path(r"D:\Dev\BYBLOS\ancient-scripts-decipherment-lab")
PROFILE = pathlib.Path(r"D:\Dev\BYBLOS\KubaFracek")

KHITAN_FONT = HUB / "labs" / "khitan-small-script" / "assets" / "fonts" / "KhitanSmallLinear.ttf"
LINEARA_FONT = HUB / "labs" / "linear-a" / "assets" / "fonts" / "NotoSansLinearA-Regular.ttf"
BYBLOS_FONT = HUB / "labs" / "byblos" / "assets" / "fonts" / "MarkByblosScript-Regular.otf"
BYBLOS_MAP = HUB / "labs" / "byblos" / "assets" / "fonts" / "mapping.json"
RONGO_FONT = HUB / "labs" / "rongorongo" / "assets" / "fonts" / "MarkRongoRongo-Regular.otf"
RONGO_MAP = HUB / "labs" / "rongorongo" / "assets" / "fonts" / "mapping.json"

SANS_REG = r"C:\Windows\Fonts\segoeui.ttf"
SANS_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
SANS_ITAL = r"C:\Windows\Fonts\segoeuii.ttf"
SERIF_BOLD = r"C:\Windows\Fonts\timesbd.ttf"
SERIF_ITAL = r"C:\Windows\Fonts\timesi.ttf"
SERIF_REG = r"C:\Windows\Fonts\times.ttf"


def load_mapping(path: pathlib.Path) -> dict[str, str]:
    items = json.loads(path.read_text(encoding="utf-8"))
    return {it["key"]: chr(int(it["codepoint"].replace("U+", "").replace("u+", ""), 16)) for it in items}


def f_sans(size: int, bold: bool = False, italic: bool = False) -> ImageFont.FreeTypeFont:
    if bold:
        return ImageFont.truetype(SANS_BOLD, size)
    if italic:
        return ImageFont.truetype(SANS_ITAL, size)
    return ImageFont.truetype(SANS_REG, size)


def f_ser(size: int, bold: bool = False, italic: bool = False) -> ImageFont.FreeTypeFont:
    if bold:
        return ImageFont.truetype(SERIF_BOLD, size)
    if italic:
        return ImageFont.truetype(SERIF_ITAL, size)
    return ImageFont.truetype(SERIF_REG, size)


def draw_centered(draw: ImageDraw.ImageDraw, cx: float, y: float, text: str, font, fill):
    bb = draw.textbbox((0, 0), text, font=font)
    draw.text((cx - (bb[2] - bb[0]) / 2 - bb[0], y), text, font=font, fill=fill)


def draw_glyph_centered(draw: ImageDraw.ImageDraw, cx: float, cy: float, ch: str, font, fill):
    bb = draw.textbbox((0, 0), ch, font=font)
    draw.text((cx - (bb[2] - bb[0]) / 2 - bb[0], cy - (bb[3] - bb[1]) / 2 - bb[1]), ch, font=font, fill=fill)


def draw_kss_block(draw: ImageDraw.ImageDraw, x: int, y: int, w: int, h: int, chars: list[str], bg, border, fg):
    draw.rounded_rectangle((x, y, x + w, y + h), radius=10, fill=bg, outline=border, width=2)
    n = len(chars)
    cx, cy = x + w / 2, y + h / 2
    if n == 1:
        draw_glyph_centered(draw, cx, cy, chars[0], ImageFont.truetype(str(KHITAN_FONT), int(min(w, h) * 0.58)), fg)
    elif n == 2:
        fn = ImageFont.truetype(str(KHITAN_FONT), int(min(w * 0.40, h * 0.55)))
        draw_glyph_centered(draw, x + w * 0.29, cy, chars[0], fn, fg)
        draw_glyph_centered(draw, x + w * 0.71, cy, chars[1], fn, fg)
    elif n == 3:
        fn = ImageFont.truetype(str(KHITAN_FONT), int(min(w * 0.36, h * 0.38)))
        for ch, (px, py) in zip(chars, [(x + w * 0.29, y + h * 0.28), (x + w * 0.71, y + h * 0.28), (cx, y + h * 0.73)]):
            draw_glyph_centered(draw, px, py, ch, fn, fg)


# ===========================================================================
# 1. DARK-OBSIDIAN & ANTIQUE-GOLD GITHUB PROFILE HERO BANNER (1600 x 420)
# ===========================================================================
def build_hero_banner(byb_map: dict[str, str], ron_map: dict[str, str]) -> None:
    W, H = 1600, 420
    img = Image.new("RGB", (W, H), "#0B1528")
    draw = ImageDraw.Draw(img)

    # Subtle vertical slate gradient bands + antique gold geometric astrolabe frame
    for y in range(H):
        t = y / H
        r = int(10 + 9 * t)
        g = int(19 + 15 * t)
        b = int(38 + 20 * t)
        draw.line((0, y, W, y), fill=(r, g, b))

    # Subtle gridlines
    for x in range(80, W, 80):
        draw.line((x, 0, x, H), fill="#14233D", width=1)
    for y in range(60, H, 60):
        draw.line((0, y, W, y), fill="#14233D", width=1)

    # Decorative faint monumental background glyphs on left & right flanks (100% authentic!)
    f_kh_bg = ImageFont.truetype(str(KHITAN_FONT), 76)
    f_la_bg = ImageFont.truetype(str(LINEARA_FONT), 74)
    f_by_bg = ImageFont.truetype(str(BYBLOS_FONT), 74)
    f_ro_bg = ImageFont.truetype(str(RONGO_FONT), 74)

    left_glyphs = [
        ("\U00018C87", f_kh_bg, 98, 108),
        ("\U00018B9D", f_kh_bg, 214, 108),
        ("\U00018B1D", f_kh_bg, 98, 224),
        ("\U00010607", f_la_bg, 214, 224),
        ("\U00010642", f_la_bg, 152, 324),
    ]
    right_glyphs = [
        (byb_map["E.6"], f_by_bg, W - 214, 108),
        (byb_map["B.5"], f_by_bg, W - 98, 108),
        (ron_map["040"], f_ro_bg, W - 214, 224),
        (ron_map["076"], f_ro_bg, W - 98, 224),
        (ron_map["600"], f_ro_bg, W - 152, 324),
    ]
    for ch, fn, gx, gy in left_glyphs + right_glyphs:
        draw_glyph_centered(draw, gx, gy, ch, fn, "#1C3052")

    # Outer double museum border in antique gold
    draw.rounded_rectangle((20, 20, W - 20, H - 20), radius=18, outline="#C8A24A", width=2)
    draw.rounded_rectangle((28, 28, W - 28, H - 28), radius=14, outline="#2A446E", width=1)

    # Top eyebrow tag
    draw_centered(draw, W / 2, 54, "COMPUTATIONAL EPIGRAPHY  ·  ANCIENT SCRIPTS DECIPHERMENT LAB", f_sans(17, bold=True), "#56C2C6")

    # Gold divider accent
    draw.line((W / 2 - 220, 90, W / 2 + 220, 90), fill="#C8A24A", width=2)

    # Main Name
    draw_centered(draw, W / 2, 106, "JAKUB FRĄCKIEWICZ", f_ser(66, bold=True), "#F7F4EA")

    # Clear Plain-Language Tagline
    draw_centered(
        draw, W / 2, 192,
        "Using Python, blind holdout testing & historical chronicles to decode undeciphered ancient writing systems",
        f_sans(21), "#C6D4E6",
    )
    draw_centered(
        draw, W / 2, 226,
        "(plus daily geography games, indie worlds & automated tools)",
        f_sans(17, italic=True), "#8EA5C2",
    )

    # 4 Authentic Script Badges across bottom
    pills = [
        ("Khitan Small Script", "925 CE · 70.4% Blind Reading", "\U00018C87", ImageFont.truetype(str(KHITAN_FONT), 30), "#E8C56B"),
        ("Minoan Linear A", "1700 BCE · 91% Transfer", "\U00010607", ImageFont.truetype(str(LINEARA_FONT), 30), "#63D2D6"),
        ("Byblos Script", "1800 BCE · Syllabary", byb_map["E.6"], ImageFont.truetype(str(BYBLOS_FONT), 30), "#F2A65A"),
        ("Rongorongo", "Rapa Nui · Logosyllabic", ron_map["040"], ImageFont.truetype(str(RONGO_FONT), 30), "#A3BE8C"),
    ]
    pw, ph = 290, 74
    pgap = 22
    total_w = 4 * pw + 3 * pgap
    px0 = (W - total_w) // 2
    py0 = 292
    for idx, (title, sub, glyph, gfn, col) in enumerate(pills):
        px = px0 + idx * (pw + pgap)
        draw.rounded_rectangle((px, py0, px + pw, py0 + ph), radius=12, fill="#11213C", outline=col, width=2)
        draw.rounded_rectangle((px + 10, py0 + 10, px + 64, py0 + ph - 10), radius=8, fill="#0B1528", outline="#284066", width=1)
        draw_glyph_centered(draw, px + 37, py0 + ph / 2, glyph, gfn, col)
        draw.text((px + 76, py0 + 13), title, font=f_sans(17, bold=True), fill="#F7F4EA")
        draw.text((px + 76, py0 + 40), sub, font=f_sans(13), fill="#A7BCD6")

    out = PROFILE / "assets" / "banner-epigraphy.png"
    img.save(out)
    print(f"Saved {out}")


# ===========================================================================
# 2. CRYSTAL-CLEAR VISUAL EXPLAINER INFOGRAPHIC (1840 x 1240)
#    Answers "WHAT IS THIS ALL ABOUT?" in 10 seconds with REAL ANCIENT GLYPHS!
# ===========================================================================
def build_visual_explainer(byb_map: dict[str, str], ron_map: dict[str, str]) -> None:
    W, H = 1840, 1240
    img = Image.new("RGB", (W, H), "#FFFFFF")
    draw = ImageDraw.Draw(img)

    # Top dark header bar
    draw.rectangle((0, 0, W, 134), fill="#0B1528")
    draw.line((0, 134, W, 134), fill="#C8A24A", width=4)
    draw_centered(draw, W / 2, 24, "WHAT IS THIS PROJECT?  —  DECODING DEAD LANGUAGES WITH PYTHON", f_ser(34, bold=True), "#F7F4EA")
    draw_centered(
        draw, W / 2, 74,
        "How statistical pattern analysis, real ancient scripts, and blind scientific verification reveal what forgotten stone inscriptions say",
        f_sans(19), "#B8CBE0",
    )

    # ---- ROW 1: 3-STEP VISUAL PIPELINE (ZERO JARGON!) ----
    r1_y = 162
    steps = [
        ("STEP 1", "Digitize Real Ancient Stones",
         "Collect real Unicode signs from stone epitaphs,\nbronze tablets & clay altars. Mark every damaged\nstone gap (□) so damaged edges never create fake pairs.",
         "#1D4E89", "#EBF3FC"),
        ("STEP 2", "Let Math Find Hidden Grammar",
         "Without guessing a single meaning, measure how\nsigns cluster, harmonize vowels, and attach suffixes.\nTest every rule blindly on unseen inscriptions + Basque/Finnish controls.",
         "#0B7285", "#E8F7F9"),
        ("STEP 3", "Verify Against History & Scans",
         "Cross-check findings against medieval chronicles,\nparallel Chinese texts, and original printed facsimiles.\nWhere math hits an archaeological wall, report zero — never hallucinate.",
         "#1B5E20", "#EBF6ED"),
    ]
    sw, sh = 540, 168
    sgap = 46
    sx0 = (W - (3 * sw + 2 * sgap)) // 2
    for i, (tag, title, desc, col, bg) in enumerate(steps):
        sx = sx0 + i * (sw + sgap)
        draw.rounded_rectangle((sx, r1_y, sx + sw, r1_y + sh), radius=14, fill=bg, outline=col, width=2)
        draw.rounded_rectangle((sx + 18, r1_y + 16, sx + 106, r1_y + 44), radius=6, fill=col)
        draw_centered(draw, sx + 62, r1_y + 20, tag, f_sans(14, bold=True), "#FFFFFF")
        draw.text((sx + 120, r1_y + 16), title, font=f_sans(20, bold=True), fill="#111111")
        for li, ln in enumerate(desc.splitlines()):
            draw.text((sx + 18, r1_y + 62 + li * 28), ln, font=f_sans(15), fill="#333333")
        if i < 2:
            ax = sx + sw + 8
            ay = r1_y + sh // 2
            draw.line((ax, ay, ax + 24, ay), fill="#555555", width=4)
            draw.polygon([(ax + 32, ay), (ax + 20, ay - 9), (ax + 20, ay + 9)], fill="#555555")

    # ---- ROW 2: LIVE EXAMPLE — REAL KHITAN SMALL SCRIPT DECODED STEP BY STEP ----
    r2_y = 360
    draw.rounded_rectangle((64, r2_y, W - 64, r2_y + 340), radius=16, fill="#FAF9F5", outline="#C8A24A", width=2)
    draw.rectangle((64, r2_y, W - 64, r2_y + 48), fill="#13223D")
    draw.text((88, r2_y + 11), "LIVE EXAMPLE:  REAL KHITAN SMALL SCRIPT INSCRIPTION DECODED BLOCK BY BLOCK (1134 CE & 1091 CE)", font=f_sans(18, bold=True), fill="#E8C56B")

    demo_blocks = [
        (["𘲇"], "[GREAT]", "Logogram", "Great", "A: Confirmed", "#1B5E20"),
        (["𘮝"], "[GOLD]", "Logogram", "Gold / Jin", "A: Confirmed", "#1B5E20"),
        (["𘱚", "𘮒", "𘲦"], "g.ür-en", "stem + GEN", "of the State", "A: Confirmed", "#1B5E20"),
        (["𘭅", "𘭂", "𘬐"], "qa.ha.an", "3-sign block", "Emperor", "A: Confirmed", "#1B5E20"),
        (["𘮉"], "deu", "Para-Mongolic", "Younger Brother", "A: Confirmed", "#1B5E20"),
        (["𘱛", "𘳑", "𘰕"], "qudug-n", "ZWJ Ligature", "Blessing / Hudujin", "EXP07 Solved!", "#8B1E1E"),
        (["𘬝", "𘱰", "𘲦"], "mö.d2-en", "Blind /ö/ + d2", "of the Tree (mod)", "EXP12 Verified!", "#0B7285"),
    ]
    n_b = len(demo_blocks)
    lm = 225
    slot_w = (W - 64 - 24 - lm) // n_b
    bw, bh = 128, 108
    by = r2_y + 68

    for ry, rlbl in [
        (by + 40, "1. Stone Glyphs"),
        (by + bh + 14, "2. Sound (/ö,ü/)"),
        (by + bh + 44, "3. Grammar"),
        (by + bh + 74, "4. Meaning"),
        (by + bh + 106, "5. Verification"),
    ]:
        draw.text((86, ry), rlbl, font=f_sans(15, bold=True), fill="#333333")

    for i, (chars, snd, gram, mean, badge, col) in enumerate(demo_blocks):
        cx = lm + i * slot_w + slot_w / 2
        draw_kss_block(draw, int(cx - bw / 2), by, bw, bh, chars, "#FFFFFF", col, "#111111")
        draw_centered(draw, cx, by + bh + 12, snd, f_ser(18, bold=True), "#111111")
        draw_centered(draw, cx, by + bh + 42, gram, f_sans(14, italic=True), "#1D4E89")
        draw_centered(draw, cx, by + bh + 72, mean, f_sans(15, bold=True), "#111111")
        pw = 136
        draw.rounded_rectangle((int(cx - pw / 2), by + bh + 102, int(cx + pw / 2), by + bh + 128), radius=6, fill=col)
        draw_centered(draw, cx, by + bh + 106, badge, f_sans(13, bold=True), "#FFFFFF")

    draw_centered(
        draw, W / 2, r2_y + 306,
        "Result:  \"The Imperial Younger Brother of the Great Jin State...\"  ·  Every glyph rendered from real Unicode 13.0 Khitan Small Linear",
        f_sans(15, italic=True), "#444444",
    )

    # ---- ROW 3: FOUR ANCIENT WRITING SYSTEMS SHOWCASE (AUTHENTIC GLYPHS FOR ALL 4!) ----
    r3_y = 730
    draw.text((64, r3_y), "THE FOUR ANCIENT SCRIPTS IN THIS LAB", font=f_ser(24, bold=True), fill="#111111")
    draw.text((575, r3_y + 4), "Click any language in the README to inspect its corpus, blind experiments & visual plates", font=f_sans(16, italic=True), fill="#555555")

    f_kh = ImageFont.truetype(str(KHITAN_FONT), 46)
    f_la = ImageFont.truetype(str(LINEARA_FONT), 46)
    f_by = ImageFont.truetype(str(BYBLOS_FONT), 46)
    f_ro = ImageFont.truetype(str(RONGO_FONT), 46)

    scripts = [
        ("1. KHITAN SMALL SCRIPT", "Liao & Jin Empires · 925–1234 CE", "#1B5E20", "FLAGSHIP BREAKTHROUGH",
         [("\U00018C87", f_kh), ("\U00018B1D", f_kh), ("\U00018B71", f_kh), ("\U00018CD1", f_kh), ("\U00018C70", f_kh)],
         "• 19 inscriptions (13,252 blocks, 33,318 signs)\n• 99.0% sign readability · 70.4% blind semantic reading\n• 4 facsimile-verified revisions to Róna-Tas (2026)\n• Blind /ö,ü/ split (4.36× MI) & (C)V→VC law (72.7%)"),
        ("2. MINOAN LINEAR A", "Bronze Age Crete · ~1800–1450 BCE", "#1D4E89", "91% SIGN TRANSFER",
         [("\U00010607", f_la), ("\U00010642", f_la), ("\U00010601", f_la), ("\U00010655", f_la), ("\U00010648", f_la)],
         "• 1,884 inscriptions across 59 Aegean sites\n• 100% (27/27) blind ritual libation syntax order\n• Exact KU-RO accounting sums verified\n• 0/13 language families pass (honest isolate result)"),
        ("3. BYBLOS SCRIPT", "Bronze Age Lebanon · ~1800–1500 BCE", "#9C5700", "SYLLABARY PROVED",
         [(byb_map["E.6"], f_by), (byb_map["B.5"], f_by), (byb_map["E.8"], f_by), (byb_map["B.11"], f_by), (byb_map["E.19"], f_by)],
         "• 43 artifacts (1,196 confirmed signs)\n• Proved ~100-sign CV syllabary (not an abjad)\n• Tablet d structural changepoint at lines 30|31\n• Blind audit refutes prior forced phonetic keys"),
        ("4. RONGORONGO", "Rapa Nui / Easter Island · ~1200–1860 CE", "#0B7285", "TWO-CONDITION LAW",
         [(ron_map["040"], f_ro), (ron_map["076"], f_ro), (ron_map["600"], f_ro), (ron_map["200"], f_ro), (ron_map["002"], f_ro)],
         "• Parallel passage alternations on Tablets H & P\n• Two-Condition separation of logograms & syllables\n• Structural lunar calendar & triad signatures\n• Reproducible permutation nulls on all tablets"),
    ]

    cw4, ch4 = 414, 412
    cgap = 18
    cx0 = 64
    cy0 = r3_y + 44
    for idx, (name, era, col, pill, glyphs, bullets) in enumerate(scripts):
        cx = cx0 + idx * (cw4 + cgap)
        draw.rounded_rectangle((cx, cy0, cx + cw4, cy0 + ch4), radius=14, fill="#FFFFFF", outline=col, width=2)
        draw.rectangle((cx, cy0, cx + cw4, cy0 + 66), fill=col)
        draw.text((cx + 16, cy0 + 10), name, font=f_sans(18, bold=True), fill="#FFFFFF")
        draw.text((cx + 16, cy0 + 38), era, font=f_sans(13, italic=True), fill="#E8EEF5")

        # 5 authentic specimen glyph tiles
        gy_top = cy0 + 82
        tw_g = 68
        tgap = 10
        gx_start = cx + (cw4 - (5 * tw_g + 4 * tgap)) // 2
        for gi, (gch, gfn) in enumerate(glyphs):
            gx = gx_start + gi * (tw_g + tgap)
            draw.rounded_rectangle((gx, gy_top, gx + tw_g, gy_top + 78), radius=8, fill="#F6F7F9", outline="#D0D7DE", width=1)
            draw_glyph_centered(draw, gx + tw_g / 2, gy_top + 39, gch, gfn, "#111111")

        # Pill badge
        draw.rounded_rectangle((cx + 16, gy_top + 94, cx + cw4 - 16, gy_top + 124), radius=6, fill="#F1F3F5", outline=col, width=1)
        draw_centered(draw, cx + cw4 / 2, gy_top + 99, pill, f_sans(13, bold=True), col)

        # Bullets
        for li, ln in enumerate(bullets.splitlines()):
            draw.text((cx + 16, gy_top + 140 + li * 34), ln, font=f_sans(14), fill="#222222")

    # Footer
    draw.line((64, H - 44, W - 64, H - 44), fill="#CCCCCC", width=1)
    draw_centered(
        draw, W / 2, H - 32,
        "Jakub Frąckiewicz  ·  github.com/KubaFracek/ancient-scripts-decipherment-lab  ·  Authentic Epigraphic Fonts (SIL OFL 1.1)  ·  100% Open & Reproducible",
        f_sans(13, italic=True), "#555555",
    )

    out1 = HUB / "assets" / "how_it_works_visual_explainer.png"
    out2 = PROFILE / "assets" / "ancient-scripts-showcase.png"
    img.save(out1)
    img.save(out2)
    print(f"Saved {out1} and {out2}")


if __name__ == "__main__":
    byb = load_mapping(BYBLOS_MAP)
    ron = load_mapping(RONGO_MAP)
    build_hero_banner(byb, ron)
    build_visual_explainer(byb, ron)
