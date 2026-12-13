# Ancient Scripts Decipherment Lab

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](requirements.txt)
[![Labs](https://img.shields.io/badge/labs-4-brightgreen.svg)](#choose-a-research-question)
[![Atlas](https://img.shields.io/badge/atlas-4%20scripts-orange.svg)](assets/master_four_scripts_atlas.png)
[![License: MIT](https://img.shields.io/badge/code%20license-MIT-lightgrey.svg)](LICENSE)
[![CI](https://github.com/KubaFracek/ancient-scripts-decipherment-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/KubaFracek/ancient-scripts-decipherment-lab/actions/workflows/ci.yml)
[![Cite this repository](https://img.shields.io/badge/cite-CITATION.cff-9cf.svg)](CITATION.cff)
[![Agent setup](https://img.shields.io/badge/Agent-setup-087F73.svg)](#work-with-an-agent)

What can we learn from an inscription before we can read it? These four Python projects use repeated sequences, numerical totals and parallel texts to test hypotheses about writing systems.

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

## Work with an agent

1. Give your agent read access to [this GitHub repository](https://github.com/KubaFracek/ancient-scripts-decipherment-lab) or open a local clone in its workspace.
2. Ask it to read [AGENTS.md](AGENTS.md). If your tool cannot open files, attach the instructions and the files needed for the task.
3. Try this read-only prompt.

```text
For KubaFracek/ancient-scripts-decipherment-lab, read AGENTS.md and limit this task to review only.
Compare the four research questions in README.md with the linked experiments. List the evidence each experiment uses and flag any inaccessible sources. Make no changes.
```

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
