# Ancient Scripts Decipherment Lab

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](requirements.txt)
[![Labs](https://img.shields.io/badge/labs-4%20ancient%20scripts-1b5e20.svg)](#the-four-ancient-scripts)
[![Khitan Breakthrough](https://img.shields.io/badge/Khitan-19%20inscriptions%20%C2%B7%2070.4%25%20blind-c8a24a.svg)](https://github.com/KubaFracek/khitan-small-script-decipherment-lab)
[![License: MIT](https://img.shields.io/badge/code%20license-MIT-lightgrey.svg)](LICENSE)
[![CI](https://github.com/KubaFracek/ancient-scripts-decipherment-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/KubaFracek/ancient-scripts-decipherment-lab/actions/workflows/ci.yml)
[![Cite](https://img.shields.io/badge/cite-CITATION.cff-9cf.svg)](CITATION.cff)

**By [Jakub Frąckiewicz](https://github.com/KubaFracek)** · *What can Python, blind statistical holdouts, and historical chronicles reveal about undeciphered ancient writing systems — without guessing?*

---

## The Four Ancient Scripts

| Script | Era & Language Family | Headline Verified Finding | Explore |
| :--- | :--- | :--- | :--- |
| **[1. Khitan Small Script](https://github.com/KubaFracek/khitan-small-script-decipherment-lab)** | Liao & Jin Empires (925–1234 CE) · Para-Mongolic | **19 inscriptions (13,252 blocks, 33,318 signs)** · **99.0%** sign coverage · **70.4%** strict-blind semantic reading (Reader v3 + WSD) · blind `/ö,ü/` split (`4.36×` MI) · **4 facsimile-verified revisions** to Róna-Tas (2026) | [Lab](https://github.com/KubaFracek/khitan-small-script-decipherment-lab) · [Final Report](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/blob/main/REPORT_FINAL_CEILING_EXP22_26.md) · [Technical Note](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/blob/main/docs/technical_notes/TECHNICAL_NOTE_RONA_TAS_2026.md) |
| **[2. Minoan Linear A](https://github.com/KubaFracek/linear-a-decipherment-lab)** | Bronze Age Crete (~1800–1450 BCE) · Isolate | **1,884 inscriptions (59 sites)** · **91.2%** Linear B sign transfer confirmed · **27/27 (100%)** blind ritual libation syntax order · exact `KU-RO` sums | [Lab](https://github.com/KubaFracek/linear-a-decipherment-lab) · [Report](https://github.com/KubaFracek/linear-a-decipherment-lab/blob/main/REPORT.md) · [Glyphs](https://github.com/KubaFracek/linear-a-decipherment-lab/blob/main/assets/lineara_glyph_atlas_discoveries.png) |
| **[3. Byblos Script](https://github.com/KubaFracek/byblos-decipherment-lab)** | Middle Bronze Age Lebanon (~1800–1500 BCE) · Syllabary | **43 artifacts (1,196 signs)** · proved ~100-sign CV syllabary (not an abjad) · Bronze Tablet `d` structural changepoint at lines 30\|31 (`p = 0.0006`) | [Lab](https://github.com/KubaFracek/byblos-decipherment-lab) · [Report](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/REPORT.md) · [Plates](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/assets/byblos_script_primer_plates.png) |
| **[4. Rongorongo](https://github.com/KubaFracek/rongorongo-decipherment-lab)** | Rapa Nui / Easter Island · Logosyllabic | Parallel passage alternations on Tablets H & P · **Two-Condition Theorem** separating logograms & syllables · lunar calendar & triad signatures | [Lab](https://github.com/KubaFracek/rongorongo-decipherment-lab) · [Report](https://github.com/KubaFracek/rongorongo-decipherment-lab/blob/main/REPORT.md) · [Glyphs](https://github.com/KubaFracek/rongorongo-decipherment-lab/blob/main/assets/rongorongo_glyph_atlas_discoveries.png) |

---

## How It Works (In 10 Seconds)

[![Visual Explainer: Decoding Dead Languages with Python — 3-step pipeline, live Khitan Small Script decoded example, and all 4 ancient scripts rendered in authentic epigraphic fonts](assets/how_it_works_visual_explainer.png)](assets/how_it_works_visual_explainer.png)

---

## Plate 0: Comparative Epigraphic Atlas of All Four Scripts

[![Plate 0: Comparative Epigraphic Atlas of Khitan Small Script, Minoan Linear A, Byblos, and Rongorongo](assets/master_four_scripts_atlas.png)](assets/master_four_scripts_atlas.png)

---

## Core Scientific Rules Across Every Lab

1. **Frozen Blind Holdouts First:** Entire unseen epitaphs, archaeological sites, or tablets are locked *before* any modeling — so every reported accuracy or mutual-information gain is measured strictly out-of-sample.
2. **Unrelated-Language Negative Controls:** Every linguistic signal is tested against size- and POS-matched unrelated languages (**Basque** & **harmonic Finnish**) and 1,000-permutation nulls with BH-FDR correction.
3. **Facsimile Verification & Honest Zero Results:** Where mathematics hits an archaeological wall (such as onset consonants without bilingual proper names, or hapax legomena), we report **`0` validated readings** rather than forcing speculative translations.

---

## Rebuild the Visual Plates Locally

To regenerate both `assets/master_four_scripts_atlas.png` and `assets/how_it_works_visual_explainer.png` (Python 3.10+ on Windows with Times New Roman & Segoe UI; authentic script fonts are supplied by the four submodules):

```bash
git clone --recurse-submodules https://github.com/KubaFracek/ancient-scripts-decipherment-lab.git
cd ancient-scripts-decipherment-lab
python -m pip install -r requirements.txt
python src/render_master_atlas.py
python src/render_github_showcase.py
```

## Work with an Agent

1. Give your agent read access to [this GitHub repository](https://github.com/KubaFracek/ancient-scripts-decipherment-lab) or open a local clone.
2. Ask it to read [AGENTS.md](AGENTS.md).

## Credits & Font Licences

- **Khitan Small Linear** — Andrew West / BabelStone (SIL OFL 1.1)
- **Noto Sans Linear A** — Google Fonts (SIL OFL 1.1)
- **MarkByblosScript** & **MarkRongoRongo** — ClueSurf (SIL OFL 1.1), built from Dunand 1945 and Barthel 1958 drawings
- Corpus provenance, SigLA CC BY-NC-SA credit lines, and scholarly citations live inside each individual laboratory's `LICENSE` / `NOTICE` / `REPORT.md`.

**Code in this hub:** MIT · **Plates & documentation:** CC BY 4.0 · **Author:** Jakub Frąckiewicz
