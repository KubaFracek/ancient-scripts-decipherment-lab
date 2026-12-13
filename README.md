# Ancient Scripts Decipherment Lab — Master Research Hub

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](requirements.txt)
[![Labs](https://img.shields.io/badge/labs-4%20independent%20repos-8B1E1E.svg)](#directory-of-the-four-decipherment-laboratories)
[![Reproducible](https://img.shields.io/badge/method-blind%20holdout%20%2B%20zero%20FP-brightgreen.svg)](#empirical-decipherability-frontier)
[![License: MIT](https://img.shields.io/badge/code%20license-MIT-lightgrey.svg)](LICENSE)
[![CI](https://github.com/KubaFracek/ancient-scripts-decipherment-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/KubaFracek/ancient-scripts-decipherment-lab/actions/workflows/ci.yml)
[![Cite this repository](https://img.shields.io/badge/cite-CITATION.cff-9cf.svg)](CITATION.cff)

**Unified portal** for four fully reproducible, blind-validated computational epigraphy laboratories investigating four of the world's major undeciphered (or only partially deciphered) writing systems. Each laboratory is an independent GitHub repository with its own corpus, experiments, academic monograph plates, and frozen blind holdouts — this hub is the single entry point that lets you jump between them file-by-file.

> **Comparative Atlas (Plate 0):** see below  
> **Four Lab Repositories:** [Khitan](https://github.com/KubaFracek/khitan-small-script-decipherment-lab) · [Linear A](https://github.com/KubaFracek/linear-a-decipherment-lab) · [Byblos](https://github.com/KubaFracek/byblos-decipherment-lab) · [Rongorongo](https://github.com/KubaFracek/rongorongo-decipherment-lab)

---

## Plate 0 — Comparative Epigraphic Atlas of Four Undeciphered Writing Systems

Every glyph below is rendered from an **authentic open epigraphic typeface** (BabelStone Khitan Small Linear · Noto Sans Linear A · MarkByblosScript · MarkRongoRongo), so browsers without native Unicode coverage still show the real scripts:

![PLATE 0 — Comparative Epigraphic Atlas of Four Undeciphered Writing Systems](assets/master_four_scripts_atlas.png)

---

## Directory of the Four Decipherment Laboratories

| # | Script | Period & Region | Status (Honest) | Corpus (Blind Holdout) | Jump to Lab |
|---|---|---|---|---|---|
| **I** | **Khitan Small Script** | Liao & Jin Dynasties, 10th–12th c. CE · Para-Mongolic | **Phonetic breakthrough** (blind `/ö,ü/` split; `U+18CD1 = qudug`) | 8 epitaphs · 4,148 blocks · **3 unseen epitaphs** | [`khitan-small-script-decipherment-lab`](https://github.com/KubaFracek/khitan-small-script-decipherment-lab) |
| **II** | **Minoan Linear A** | Bronze Age Crete, ~1800–1450 BCE · Pre-IE Isolate | **91% readable phonetics** · 100% blind Libation grammar · **language isolate wall** | 1,884 docs / 59 sites · **7 unseen sites** | [`linear-a-decipherment-lab`](https://github.com/KubaFracek/linear-a-decipherment-lab) |
| **III** | **Byblos Pseudo-Hieroglyphic** | Middle Bronze Age Levant, ~1800–1500 BCE · Syllabary | **Typology & Tablet `d` structure solved** · phonetics underdetermined | 43 artifacts / 1,196 signs · **12 unseen Dunand artifacts** | [`byblos-decipherment-lab`](https://github.com/KubaFracek/byblos-decipherment-lab) |
| **IV** | **Rongorongo** | Rapa Nui (Easter Island), ~1200–1860 CE · Logosyllabic | **Structures & allographs solved** · Two-Condition Theorem | 26 tablets / 10,716 tokens · **7 unseen tablets** | [`rongorongo-decipherment-lab`](https://github.com/KubaFracek/rongorongo-decipherment-lab) |

---

## File-Level Jump Map (Hub → Exact Lab Files)

Use this map to go straight from the hub into the exact monograph, plates, or experiment folders of each laboratory.

### I. [Khitan Small Script Decipherment Lab](https://github.com/KubaFracek/khitan-small-script-decipherment-lab)
| What | Direct Link |
|---|---|
| Lab README (primer + findings table) | [`README.md`](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/blob/main/README.md) |
| Full scientific monograph | [`REPORT.md`](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/blob/main/REPORT.md) |
| Plate 1 — Word Blocks Primer | [`assets/khitan_script_primer_blocks.png`](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/blob/main/assets/khitan_script_primer_blocks.png) |
| Plate 2 — Glyph Atlas of Discoveries | [`assets/khitan_glyph_atlas_discoveries.png`](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/blob/main/assets/khitan_glyph_atlas_discoveries.png) |
| Experiments `exp00`–`exp07` | [`experiments/`](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/tree/main/experiments) |
| Blind epitaph splits | [`data/processed/splits.json`](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/blob/main/data/processed/splits.json) |
| BabelStone Khitan font (SIL OFL 1.1) | [`assets/fonts/KhitanSmallLinear.ttf`](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/blob/main/assets/fonts/KhitanSmallLinear.ttf) |

### II. [Linear A Decipherment Lab](https://github.com/KubaFracek/linear-a-decipherment-lab)
| What | Direct Link |
|---|---|
| Lab README (primer + findings table) | [`README.md`](https://github.com/KubaFracek/linear-a-decipherment-lab/blob/main/README.md) |
| Full scientific monograph | [`REPORT.md`](https://github.com/KubaFracek/linear-a-decipherment-lab/blob/main/REPORT.md) |
| Plate 1 — Epigraphy, Phonology & Formulae | [`assets/lineara_script_primer_plates.png`](https://github.com/KubaFracek/linear-a-decipherment-lab/blob/main/assets/lineara_script_primer_plates.png) |
| Plate 2 — Unread `A`-Series Atlas | [`assets/lineara_glyph_atlas_discoveries.png`](https://github.com/KubaFracek/linear-a-decipherment-lab/blob/main/assets/lineara_glyph_atlas_discoveries.png) |
| Experiments `exp00`–`exp05` | [`experiments/`](https://github.com/KubaFracek/linear-a-decipherment-lab/tree/main/experiments) |
| Specialist audits (allographs / libation / comparanda) | [`subagent_a`](https://github.com/KubaFracek/linear-a-decipherment-lab/tree/main/experiments/subagent_a_allographs) · [`subagent_b`](https://github.com/KubaFracek/linear-a-decipherment-lab/tree/main/experiments/subagent_b_libation_grammar) · [`subagent_c`](https://github.com/KubaFracek/linear-a-decipherment-lab/tree/main/experiments/subagent_c_comparanda_audit) |
| Blind site-level splits (7 unseen Minoan sites) | [`data/processed/splits.json`](https://github.com/KubaFracek/linear-a-decipherment-lab/blob/main/data/processed/splits.json) |
| Noto Sans Linear A font (SIL OFL 1.1) | [`assets/fonts/NotoSansLinearA-Regular.ttf`](https://github.com/KubaFracek/linear-a-decipherment-lab/blob/main/assets/fonts/NotoSansLinearA-Regular.ttf) |

### III. [Byblos Pseudo-Hieroglyphic Decipherment Lab](https://github.com/KubaFracek/byblos-decipherment-lab)
| What | Direct Link |
|---|---|
| Lab README (primer + executive verdict) | [`README.md`](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/README.md) |
| Full scientific monograph | [`REPORT.md`](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/REPORT.md) |
| Plate 1 — Script Primer & Carved Formulas | [`assets/byblos_script_primer_plates.png`](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/assets/byblos_script_primer_plates.png) |
| Plate 2 — Glyph Atlas (Core / Affixes / Twins) | [`assets/byblos_glyph_atlas_discoveries.png`](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/assets/byblos_glyph_atlas_discoveries.png) |
| Experiments `exp00`–`exp07` | [`experiments/`](https://github.com/KubaFracek/byblos-decipherment-lab/tree/main/experiments) |
| Tablet `d` deep structure | [`experiments/exp06_tablet_d_deep_structure/`](https://github.com/KubaFracek/byblos-decipherment-lab/tree/main/experiments/exp06_tablet_d_deep_structure) |
| Blind artifact splits | [`data/processed/splits.json`](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/data/processed/splits.json) |
| MarkByblosScript font + Dunand mapping (SIL OFL 1.1) | [`assets/fonts/`](https://github.com/KubaFracek/byblos-decipherment-lab/tree/main/assets/fonts) |

### IV. [Rongorongo Decipherment Lab](https://github.com/KubaFracek/rongorongo-decipherment-lab)
| What | Direct Link |
|---|---|
| Lab README (primer + core findings) | [`README.md`](https://github.com/KubaFracek/rongorongo-decipherment-lab/blob/main/README.md) |
| Full technical monograph | [`REPORT.md`](https://github.com/KubaFracek/rongorongo-decipherment-lab/blob/main/REPORT.md) |
| Plate 1 — Calendar, Triads & Parallel Tablets | [`assets/rongorongo_script_primer_plates.png`](https://github.com/KubaFracek/rongorongo-decipherment-lab/blob/main/assets/rongorongo_script_primer_plates.png) |
| Plate 2 — Glyph Atlas (Core / Allographs / Anchors) | [`assets/rongorongo_glyph_atlas_discoveries.png`](https://github.com/KubaFracek/rongorongo-decipherment-lab/blob/main/assets/rongorongo_glyph_atlas_discoveries.png) |
| Experiments `exp00`–`exp06` | [`experiments/`](https://github.com/KubaFracek/rongorongo-decipherment-lab/tree/main/experiments) |
| Blind tablet splits | [`data/processed/splits.json`](https://github.com/KubaFracek/rongorongo-decipherment-lab/blob/main/data/processed/splits.json) |
| MarkRongoRongo font + Barthel mapping (SIL OFL 1.1) | [`assets/fonts/`](https://github.com/KubaFracek/rongorongo-decipherment-lab/tree/main/assets/fonts) |

---

## Empirical Decipherability Frontier

The same zero-false-positive methodology (frozen blind holdouts · permutation nulls · size-matched unrelated-language controls · forward-over-reverse / SeqGain gates) was applied across all four labs. The resulting empirical law is:

1. **Khitan Small Script** — bilingual Chinese anchors + known Para-Mongolic family + long epitaphs → **genuine blind phonetic & lexical breakthroughs** (front-rounded `/ö, ü/` split; `U+18CD1 = qudug`).
2. **Minoan Linear A** — related script (Linear B) + 1,884 docs, but **no bilingual and a language isolate** → **91% readable phonetics**, **100% blind Libation Formula syntax**, calibrated unread-sign bounds (`*301`, `*118`, `*306`, …), and a hard **90.5% OOV lexical wall**.
3. **Byblos** (~1,196 syllabic signs) **& Rongorongo** (>40% unsplit logograms) → **macro-structure, typology & allographs solved**; blind phonetic decoding is **provably underdetermined** without a bilingual or a 4–5× corpus expansion (Two-Condition Theorem for Rongorongo).

---

## Shared Methodology (All Four Labs)

| Control | What It Blocks |
|---|---|
| **Frozen blind holdout** (epitaph / site / artifact / tablet level) | Training leakage & post-hoc story-fitting |
| **Shuffled-label / position-preserving permutation nulls** ($N \ge 500$) | Chance co-occurrence masquerading as signal |
| **Size-matched unrelated-language negative controls** (Basque, Finnish, Japanese, …) | False-positive “family matches” |
| **Calibrated positive controls** (Kane 2009 LOO; Anc.↔Mod. Greek; Ugaritic↔Phoenician; Old Rapa Nui CV) | Underpowered solvers that pass everything |
| **Authentic open epigraphic fonts** (SIL OFL 1.1) | Catalog-code-only papers that never show the script |
| **Academic black-on-white serif monograph plates** (`Times New Roman` + `#8B1E1E` rubric) | Inconsistent, non-portable visuals |

---

## Reproduce Plate 0 Locally

```bash
pip install -r requirements.txt
python src/render_master_atlas.py
```

The renderer looks first for fonts inside optional `labs/` git submodules, then falls back to the sibling local folders of this workspace (`Pismo Małe Kitanów/`, `LinearA/`, `BYBLOS_Codex_Handoff/`, `Rongorongo/`).

### Optional: attach the four labs as git submodules

```bash
git submodule add https://github.com/KubaFracek/khitan-small-script-decipherment-lab.git labs/khitan-small-script
git submodule add https://github.com/KubaFracek/linear-a-decipherment-lab.git labs/linear-a
git submodule add https://github.com/KubaFracek/byblos-decipherment-lab.git labs/byblos
git submodule add https://github.com/KubaFracek/rongorongo-decipherment-lab.git labs/rongorongo
git submodule update --init --recursive
```

---

## Credits & Font Licences

- **Khitan Small Linear** — Andrew West / BabelStone (SIL OFL 1.1)
- **Noto Sans Linear A** — Google Fonts (SIL OFL 1.1)
- **MarkByblosScript** & **MarkRongoRongo** — ClueSurf (SIL OFL 1.1), built from Dunand 1945 and Barthel 1958 drawings
- Corpus provenance, SigLA CC BY-NC-SA credit lines, and scholarly citations live inside each individual laboratory's `LICENSE` / `REPORT.md`

**Code in this hub:** MIT · **Plate 0 & documentation:** CC BY 4.0
