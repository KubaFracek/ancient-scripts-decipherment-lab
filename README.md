# Ancient Scripts Decipherment Lab

What can we learn from an inscription before we can read it? These four Python projects use repeated sequences, numerical totals and parallel texts to test hypotheses about writing systems.

[![CI](https://github.com/KubaFracek/ancient-scripts-decipherment-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/KubaFracek/ancient-scripts-decipherment-lab/actions/workflows/ci.yml)
[Comparative atlas](assets/master_four_scripts_atlas.png) · [Rebuild the atlas](#rebuild-the-atlas) · [Cite this project](CITATION.cff) · [Contribute](CONTRIBUTING.md)

## Choose a research question

| Script | Question | Explore |
| :--- | :--- | :--- |
| **[Khitan Small Script](https://github.com/KubaFracek/khitan-small-script-decipherment-lab)** | Can vowel patterns predict how a sign behaves in an unseen epitaph? | [Report](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/blob/main/REPORT.md) · [Experiment](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/tree/main/experiments/exp07_vowel_overlapping_bilingual) · [Signs](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/blob/main/assets/khitan_glyph_atlas_discoveries.png) |
| **[Linear A](https://github.com/KubaFracek/linear-a-decipherment-lab)** | Do the same sequences recur in libation inscriptions from different sites? | [Report](https://github.com/KubaFracek/linear-a-decipherment-lab/blob/main/REPORT.md) · [Experiment](https://github.com/KubaFracek/linear-a-decipherment-lab/tree/main/experiments/exp02_minoan_morphology_and_libation) · [Signs](https://github.com/KubaFracek/linear-a-decipherment-lab/blob/main/assets/lineara_glyph_atlas_discoveries.png) |
| **[Byblos](https://github.com/KubaFracek/byblos-decipherment-lab)** | Where does the sign distribution change on tablet `d`? | [Report](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/REPORT.md) · [Experiment](https://github.com/KubaFracek/byblos-decipherment-lab/tree/main/experiments/exp06_tablet_d_deep_structure) · [Signs](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/assets/byblos_glyph_atlas_discoveries.png) |
| **[Rongorongo](https://github.com/KubaFracek/rongorongo-decipherment-lab)** | Which signs alternate in parallel passages on tablets H and P? | [Report](https://github.com/KubaFracek/rongorongo-decipherment-lab/blob/main/REPORT.md) · [Experiment](https://github.com/KubaFracek/rongorongo-decipherment-lab/tree/main/experiments/exp02_structural_analysis) · [Signs](https://github.com/KubaFracek/rongorongo-decipherment-lab/blob/main/assets/rongorongo_glyph_atlas_discoveries.png) |

[![Examples of Khitan Small Script, Linear A, Byblos and Rongorongo, arranged for comparison](assets/master_four_scripts_atlas.png)](assets/master_four_scripts_atlas.png)

## Follow the evidence

Start with [tablet d](https://github.com/KubaFracek/byblos-decipherment-lab/tree/main/experiments/exp06_tablet_d_deep_structure). A change in the distribution of signs around lines 30–31 suggests a possible section boundary. What would it take to interpret that boundary?

1. **Inspect the text.** Compare the sign groups on either side of the proposed break using the [Byblos plates](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/assets/byblos_script_primer_plates.png).
2. **Check the test.** Read the [structural analysis](https://github.com/KubaFracek/byblos-decipherment-lab/tree/main/experiments/exp02_structural_full_corpus) to see how the observed pattern compares with randomized sequences.
3. **Check independence.** The earlier analysis already used tablets `c` and `d`. Testing a prediction on a new artifact would provide stronger evidence. See the [artifact split](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/data/processed/splits.json).

The same distinction matters across the collection. A model can predict where a sign occurs while its sound and meaning remain open. Each report documents its own controls and limitations.

## Rebuild the atlas

The atlas is ready to view above. To render it locally, use Python 3.11 and Git on Windows. The renderer reads Times New Roman regular, bold and italic from `C:\Windows\Fonts`. The four submodules supply the script fonts and sign mappings.

```bash
git clone --recurse-submodules https://github.com/KubaFracek/ancient-scripts-decipherment-lab.git
cd ancient-scripts-decipherment-lab
python -m pip install -r requirements.txt
python src/render_master_atlas.py
```

For an existing checkout, run `git submodule update --init --recursive` from the repository root before installing dependencies. The renderer writes `assets/master_four_scripts_atlas.png`.

The links above follow each lab’s current branch. The [submodules](labs/) preserve the versions selected for this atlas. To reproduce an experiment, follow the instructions in the corresponding lab.

## Credits & Font Licences

- **Khitan Small Linear** — Andrew West / BabelStone (SIL OFL 1.1)
- **Noto Sans Linear A** — Google Fonts (SIL OFL 1.1)
- **MarkByblosScript** & **MarkRongoRongo** — ClueSurf (SIL OFL 1.1), built from Dunand 1945 and Barthel 1958 drawings
- Corpus provenance, SigLA CC BY-NC-SA credit lines, and scholarly citations live inside each individual laboratory's `LICENSE` / `REPORT.md`

**Code in this hub:** MIT · **Plate 0 & documentation:** CC BY 4.0
