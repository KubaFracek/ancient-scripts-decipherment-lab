"""
Generate PLATE 0 — Master Comparative Epigraphic Atlas of Four Undeciphered Writing Systems
in classic black-on-white academic serif monograph style (Times New Roman + 4 authentic epigraphic fonts).
"""

from __future__ import annotations

import json
import pathlib
from typing import Dict, List, Tuple

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORKSPACE = ROOT.parent
OUT_PATH = ROOT / "assets" / "master_four_scripts_atlas.png"
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

# Resolve font paths from submodules first, falling back to sibling local folders
def find_file(sub_rel: str, sibling_rel: str) -> pathlib.Path:
    p1 = ROOT / sub_rel
    if p1.exists():
        return p1
    p2 = WORKSPACE / sibling_rel
    if p2.exists():
        return p2
    raise FileNotFoundError(f"Could not locate {sub_rel} or {sibling_rel}")


KHITAN_FONT = find_file(
    "labs/khitan-small-script/assets/fonts/KhitanSmallLinear.ttf",
    "Pismo Małe Kitanów/assets/fonts/KhitanSmallLinear.ttf",
)
BYBLOS_FONT = find_file(
    "labs/byblos/assets/fonts/MarkByblosScript-Regular.otf",
    "BYBLOS_Codex_Handoff/assets/fonts/MarkByblosScript-Regular.otf",
)
BYBLOS_MAP = find_file(
    "labs/byblos/assets/fonts/mapping.json",
    "BYBLOS_Codex_Handoff/assets/fonts/mapping.json",
)
RONGO_FONT = find_file(
    "labs/rongorongo/assets/fonts/MarkRongoRongo-Regular.otf",
    "Rongorongo/assets/fonts/MarkRongoRongo-Regular.otf",
)
RONGO_MAP = find_file(
    "labs/rongorongo/assets/fonts/mapping.json",
    "Rongorongo/assets/fonts/mapping.json",
)
LINEARA_FONT = find_file(
    "labs/linear-a/assets/fonts/NotoSansLinearA-Regular.ttf",
    "LinearA/assets/fonts/NotoSansLinearA-Regular.ttf",
)

# Academic serif system fonts (Windows Times New Roman)
SERIF_REG = r"C:\Windows\Fonts\times.ttf"
SERIF_BOLD = r"C:\Windows\Fonts\timesbd.ttf"
SERIF_ITAL = r"C:\Windows\Fonts\timesi.ttf"

BG = (255, 255, 255)
INK = (0, 0, 0)
MUTED = (78, 78, 78)
RULE = (180, 180, 180)
RUBRIC = (139, 30, 30)  # subtle monograph crimson accent
TINT = (248, 248, 246)


def load_mapping(path: pathlib.Path) -> Dict[str, str]:
    items = json.loads(path.read_text(encoding="utf-8"))
    out: Dict[str, str] = {}
    for it in items:
        cp_str = it["codepoint"].replace("U+", "").replace("u+", "")
        out[it["key"]] = chr(int(cp_str, 16))
    return out


def draw_centered_glyph(
    draw: ImageDraw.ImageDraw,
    ch: str,
    font: ImageFont.FreeTypeFont,
    cx: int,
    cy: int,
    fill: Tuple[int, int, int] = INK,
) -> None:
    bbox = draw.textbbox((0, 0), ch, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    draw.text((cx - w / 2 - bbox[0], cy - h / 2 - bbox[1]), ch, font=font, fill=fill)


def main() -> None:
    byb_map = load_mapping(BYBLOS_MAP)
    ron_map = load_mapping(RONGO_MAP)

    W, H = 2200, 1520
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    f_plate = ImageFont.truetype(SERIF_BOLD, 24)
    f_title = ImageFont.truetype(SERIF_BOLD, 38)
    f_sub = ImageFont.truetype(SERIF_ITAL, 22)
    f_sec = ImageFont.truetype(SERIF_BOLD, 25)
    f_meta = ImageFont.truetype(SERIF_ITAL, 19)
    f_body = ImageFont.truetype(SERIF_REG, 19)
    f_body_b = ImageFont.truetype(SERIF_BOLD, 19)
    f_small = ImageFont.truetype(SERIF_REG, 16)
    f_small_b = ImageFont.truetype(SERIF_BOLD, 16)

    f_kh = ImageFont.truetype(str(KHITAN_FONT), 54)
    f_by = ImageFont.truetype(str(BYBLOS_FONT), 56)
    f_ro = ImageFont.truetype(str(RONGO_FONT), 58)
    f_la = ImageFont.truetype(str(LINEARA_FONT), 58)

    # Outer monograph double frame
    M = 48
    draw.rectangle([M, M, W - M, H - M], outline=INK, width=2)
    draw.rectangle([M + 6, M + 6, W - M - 6, H - M - 6], outline=INK, width=1)

    # Monograph Header
    y = M + 28
    draw.text((M + 36, y), "PLATE 0.", font=f_plate, fill=RUBRIC)
    draw.text((M + 165, y - 6), "COMPARATIVE EPIGRAPHIC ATLAS OF FOUR UNDECIPHERED WRITING SYSTEMS", font=f_title, fill=INK)
    y += 46
    draw.text(
        (M + 36, y),
        "Unified Blind-Holdout Computational Epigraphy Across Eurasia, the Bronze Age Mediterranean & Oceania  (Authentic Epigraphic Typefaces · Zero Speculative Readings)",
        font=f_sub,
        fill=MUTED,
    )
    y += 38
    draw.line([(M + 30, y), (W - M - 30, y)], fill=INK, width=2)
    draw.line([(M + 30, y + 5), (W - M - 30, y + 5)], fill=INK, width=1)

    # 2x2 Quadrant Grid
    gx0, gy0 = M + 36, y + 26
    gx1, gy1 = W - M - 36, H - M - 175
    col_gap = 36
    row_gap = 28
    cw = (gx1 - gx0 - col_gap) // 2
    ch = (gy1 - gy0 - row_gap) // 2

    def draw_card_frame(ix: int, iy: int, num: str, title: str, period: str, repo_slug: str, status_tag: str) -> Tuple[int, int, int, int]:
        x0 = gx0 + ix * (cw + col_gap)
        y0 = gy0 + iy * (ch + row_gap)
        x1 = x0 + cw
        y1 = y0 + ch
        draw.rectangle([x0, y0, x1, y1], fill=BG, outline=INK, width=1)
        # Header band
        draw.rectangle([x0, y0, x1, y0 + 74], fill=TINT, outline=INK, width=1)
        draw.text((x0 + 18, y0 + 11), f"{num}.  {title}", font=f_sec, fill=INK)
        draw.text((x0 + 18, y0 + 44), f"{period}   |   github.com/KubaFracek/{repo_slug}", font=f_meta, fill=MUTED)
        # Right status pill
        tb = draw.textbbox((0, 0), status_tag, font=f_small_b)
        tw = tb[2] - tb[0]
        px0 = x1 - tw - 28
        draw.rectangle([px0, y0 + 14, x1 - 14, y0 + 42], outline=RUBRIC, width=1)
        draw.text((px0 + 8, y0 + 19), status_tag, font=f_small_b, fill=RUBRIC)
        return x0, y0, x1, y1

    # ------------------------------------------------------------------
    # PANEL I: KHITAN SMALL SCRIPT
    # ------------------------------------------------------------------
    x0, y0, x1, y1 = draw_card_frame(
        0, 0, "I", "KHITAN SMALL SCRIPT",
        "Liao & Jin Dynasties, 10th–12th c. CE  ·  Para-Mongolic",
        "khitan-small-script-decipherment-lab",
        "PHONETIC BREAKTHROUGH",
    )
    # Specimen glyph strip (6 boxes)
    kh_specimens = [
        ("\U00018B71", "#089 *zü", "Blind +2.96", True),
        ("\U00018B1D", "#021 *mö", "mör 'path'", True),
        ("\U00018C86", "#372 *ü", "Front V", True),
        ("\U00018C2B", "#245 u/ʊ", "Back V", False),
        ("\U00018C5B", "#335 ia", "ZWJ head", False),
        ("\U00018CD1", "#277 qudug", "10/10 ZWJ!", True),
    ]
    sy = y0 + 96
    bw = (cw - 36 - 5 * 12) // 6
    bh = 128
    for i, (g, lbl, sub, hi) in enumerate(kh_specimens):
        bx = x0 + 18 + i * (bw + 12)
        draw.rectangle([bx, sy, bx + bw, sy + bh], fill=BG, outline=(RUBRIC if hi else RULE), width=(2 if hi else 1))
        draw_centered_glyph(draw, g, f_kh, bx + bw // 2, sy + 44, fill=(RUBRIC if hi else INK))
        draw.text((bx + 8, sy + 84), lbl, font=f_small_b, fill=INK)
        draw.text((bx + 8, sy + 104), sub, font=f_small, fill=(RUBRIC if hi else MUTED))

    # Quantitative summary bullets
    ty = sy + bh + 22
    bullets_kh = [
        ("Corpus & 3 Blind Splits:", "19 Liao/Jin inscriptions (13,252 blocks, 33,318 signs); unseen Gao Shi & Daozong+Renyi."),
        ("Blind Reading & WSD:", "99.0% sign coverage · 70.4% strict-blind semantic A+B (50→0 WSD errors; 85.7% Chinese parallels)."),
        ("Phonological Laws:", "Blind /ö,ü/ split (4.36× MI; vs Ōtake AUC 0.857) & (C)V→VC overlap (72.7% non-i on Gao Shi)."),
        ("Facsimile Audit (98/99):", "Blind RT2026 AUC 0.889/0.952; 4 facsimile-verified revisions (#318 *ne, #363 *cha, #204 *do, #141 *döl)."),
    ]
    for k, v in bullets_kh:
        draw.text((x0 + 20, ty), "• " + k, font=f_body_b, fill=INK)
        kb = draw.textbbox((0, 0), "• " + k + " ", font=f_body_b)
        draw.text((x0 + 20 + (kb[2] - kb[0]), ty), v, font=f_body, fill=INK)
        ty += 34

    # ------------------------------------------------------------------
    # PANEL II: MINOAN LINEAR A
    # ------------------------------------------------------------------
    x0, y0, x1, y1 = draw_card_frame(
        1, 0, "II", "MINOAN LINEAR A",
        "Bronze Age Crete, ~1800–1450 BCE  ·  Pre-IE Isolate",
        "linear-a-decipherment-lab",
        "91% READABLE · ISOLATE",
    )
    la_specimens = [
        ("\U00010607", "AB08  a", "90.9% init", False),
        ("\U00010642", "AB81 ku", "ku-ro SUM", False),
        ("\U00010601", "AB02 ro", "HT 13=130", False),
        ("\U00010655", "*301 (CV)", "57% _wV!", True),
        ("\U00010648", "*118 (-o/e)", "83.3% fin!", True),
        ("\U0001065A", "*306 (V?)", "80% init!", True),
    ]
    sy = y0 + 96
    for i, (g, lbl, sub, hi) in enumerate(la_specimens):
        bx = x0 + 18 + i * (bw + 12)
        draw.rectangle([bx, sy, bx + bw, sy + bh], fill=BG, outline=(RUBRIC if hi else RULE), width=(2 if hi else 1))
        draw_centered_glyph(draw, g, f_la, bx + bw // 2, sy + 44, fill=(RUBRIC if hi else INK))
        draw.text((bx + 8, sy + 84), lbl, font=f_small_b, fill=INK)
        draw.text((bx + 8, sy + 104), sub, font=f_small, fill=(RUBRIC if hi else MUTED))

    ty = sy + bh + 22
    bullets_la = [
        ("Corpus & Blind Split:", "1,884 docs across 59 sites (6,677 signs, 1,658 words); 7 entire unseen sites held out."),
        ("Blind Phonetics & Sums:", "91.2% AB transfer confirmed (Kober p = 0.001); /a,i,u/ = 82.5%; KU-RO sums exact."),
        ("100% Ritual Syntax:", "Libation Formula automaton achieves 27/27 (100%) blind order on PK, SY, TL vessels."),
        ("Unread Signs & Wall:", "*301 (CV before wV), *118 (83.3% final), *306 (V?); 0/13 families pass; 90.5% OOV."),
    ]
    for k, v in bullets_la:
        draw.text((x0 + 20, ty), "• " + k, font=f_body_b, fill=INK)
        kb = draw.textbbox((0, 0), "• " + k + " ", font=f_body_b)
        draw.text((x0 + 20 + (kb[2] - kb[0]), ty), v, font=f_body, fill=INK)
        ty += 34

    # ------------------------------------------------------------------
    # PANEL III: BYBLOS PSEUDO-HIEROGLYPHIC
    # ------------------------------------------------------------------
    x0, y0, x1, y1 = draw_card_frame(
        0, 1, "III", "BYBLOS PSEUDO-HIEROGLYPHIC",
        "Middle Bronze Age Levant, ~1800–1500 BCE  ·  Syllabary",
        "byblos-decipherment-lab",
        "TYPOLOGY & STRUCTURE",
    )
    by_specimens = [
        (byb_map["E.6"], "E6", "Refrain 4×", True),
        (byb_map["B.5"], "B5", "d23–30", True),
        (byb_map["E.8"], "E8", "Refrain", True),
        (byb_map["E.7"], "E7", "Refrain", True),
        (byb_map["B.11"], "B11 ↔ G1", "Twin 0.90", False),
        (byb_map["E.19"], "E19", "Tally num.", False),
    ]
    sy = y0 + 96
    for i, (g, lbl, sub, hi) in enumerate(by_specimens):
        bx = x0 + 18 + i * (bw + 12)
        draw.rectangle([bx, sy, bx + bw, sy + bh], fill=BG, outline=(RUBRIC if hi else RULE), width=(2 if hi else 1))
        draw_centered_glyph(draw, g, f_by, bx + bw // 2, sy + 44, fill=(RUBRIC if hi else INK))
        draw.text((bx + 8, sy + 84), lbl, font=f_small_b, fill=INK)
        draw.text((bx + 8, sy + 104), sub, font=f_small, fill=(RUBRIC if hi else MUTED))

    ty = sy + bh + 22
    bullets_by = [
        ("Corpus & Blind Split:", "43 artifacts, 1,196 confirmed signs (OCBI/GEAS); 12 untouched Dunand artifacts blind."),
        ("Typology Resolved:", "NOT an abjad — ~93–110-sign CV/C(V) syllabary (35-sign core = 76%) + divider (3.26)."),
        ("Tablet d Architecture:", "Tripartite layout: c↔d 6-sign formula → 4× refrain → 30|31 coda changepoint (p = 0.0006)."),
        ("Audit & Info Wall:", "0 proposed keys generalize (Colless rev > fwd in 4/4 langs); CV needs >4× more text."),
    ]
    for k, v in bullets_by:
        draw.text((x0 + 20, ty), "• " + k, font=f_body_b, fill=INK)
        kb = draw.textbbox((0, 0), "• " + k + " ", font=f_body_b)
        draw.text((x0 + 20 + (kb[2] - kb[0]), ty), v, font=f_body, fill=INK)
        ty += 34

    # ------------------------------------------------------------------
    # PANEL IV: RONGORONGO
    # ------------------------------------------------------------------
    x0, y0, x1, y1 = draw_card_frame(
        1, 1, "IV", "RONGORONGO",
        "Rapa Nui (Easter Island), ~1200–1860 CE  ·  Logosyllabic",
        "rongorongo-decipherment-lab",
        "TWO-CONDITION THEOREM",
    )
    ro_specimens = [
        (ron_map["040"], "040 Moon", "Ca7 p=1e-20", True),
        (ron_map["076"], "076 Triad", "Ia2 z=+25.9", True),
        (ron_map["600"], "600 Bird", "400 ↔ 600", False),
        (ron_map["200"], "200 Man", "Core glyph", False),
        (ron_map["006"], "006 Hand", "Ligature", False),
        (ron_map["002"], "002 ↔ 021", "Allograph", True),
    ]
    sy = y0 + 96
    for i, (g, lbl, sub, hi) in enumerate(ro_specimens):
        bx = x0 + 18 + i * (bw + 12)
        draw.rectangle([bx, sy, bx + bw, sy + bh], fill=BG, outline=(RUBRIC if hi else RULE), width=(2 if hi else 1))
        draw_centered_glyph(draw, g, f_ro, bx + bw // 2, sy + 44, fill=(RUBRIC if hi else INK))
        draw.text((bx + 8, sy + 84), lbl, font=f_small_b, fill=INK)
        draw.text((bx + 8, sy + 104), sub, font=f_small, fill=(RUBRIC if hi else MUTED))

    ty = sy + bh + 22
    bullets_ro = [
        ("Corpus & Blind Split:", "26 tablets, 10,716 intact tokens, 14,325 Barthel glyphs (45.3% ligatures); 7 tablets blind."),
        ("Verified Structures:", "Ligature MI 2.47× (κ = 0.80); Mamari Lunar Calendar (p = 3.6e-20); Staff triads (z = +25.9)."),
        ("Empirical Allographs:", "326 parallel substitutions confirm 400↔600 and uncover 002↔021, 050↔132, 093↔095."),
        ("Audit & Info Wall:", "0/7 published phonetic tables pass SeqGain; Two-Condition Theorem proves logograms block CV."),
    ]
    for k, v in bullets_ro:
        draw.text((x0 + 20, ty), "• " + k, font=f_body_b, fill=INK)
        kb = draw.textbbox((0, 0), "• " + k + " ", font=f_body_b)
        draw.text((x0 + 20 + (kb[2] - kb[0]), ty), v, font=f_body, fill=INK)
        ty += 34

    # ------------------------------------------------------------------
    # FOOTER SYNTHESIS BAND — THE EMPIRICAL DECIPHERABILITY LAW
    # ------------------------------------------------------------------
    fy0 = gy1 + 24
    fy1 = H - M - 26
    draw.rectangle([gx0, fy0, gx1, fy1], fill=TINT, outline=INK, width=1)
    draw.text((gx0 + 20, fy0 + 14), "EMPIRICAL DECIPHERABILITY FRONTIER ACROSS ALL FOUR LABS (ZERO-FALSE-POSITIVE METHODOLOGY):", font=f_body_b, fill=RUBRIC)
    draw.text(
        (gx0 + 20, fy0 + 46),
        "1. Khitan Small Script (Bilinguals + Known Para-Mongolic Family + Long Texts)  →  Genuine blind phonetic & lexical breakthroughs (/ö,ü/ split, U+18CD1 = qudug).",
        font=f_body, fill=INK,
    )
    draw.text(
        (gx0 + 20, fy0 + 74),
        "2. Minoan Linear A (Related Script Linear B + 1,884 Docs, NO Bilingual / Isolate)  →  91% readable phonetics, 100% blind ritual grammar & unread-sign bounds, 90.5% OOV lexicon wall.",
        font=f_body, fill=INK,
    )
    draw.text(
        (gx0 + 20, fy0 + 102),
        "3. Byblos (1,196 Syllabic Signs) & Rongorongo (>40% Unsplit Logograms)  →  Macro-structure, typology & allographs solved; blind phonetic decoding provably underdetermined without external anchors.",
        font=f_body, fill=INK,
    )

    img.save(OUT_PATH, dpi=(220, 220))
    print(f"Saved {OUT_PATH} ({OUT_PATH.stat().st_size:,} bytes, {W}x{H})")


if __name__ == "__main__":
    main()
