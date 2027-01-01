# Ancient Scripts Decipherment Lab

[![CI](https://github.com/KubaFracek/ancient-scripts-decipherment-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/KubaFracek/ancient-scripts-decipherment-lab/actions/workflows/ci.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25842341.svg)](https://doi.org/10.5281/zenodo.25842341)
[![Code License: MIT](https://img.shields.io/badge/code%20license-MIT-blue.svg)](LICENSE)
[![Plates & Docs: CC BY 4.0](https://img.shields.io/badge/plates%20%26%20docs-CC%20BY%204.0-lightgrey.svg)](LICENSE-ASSETS)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](requirements.txt)

![Ancient Scripts, five writing systems studied by Jakub Frąckiewicz](assets/collection.png)

Two tablets from Rapa Nui share a passage. What changes between the copies? On Crete, do the quantities on a tablet add up? Each lab pairs an illustrated guide with machine-readable inscriptions, frozen blind-holdout splits, and reproducible Python code behind the study.

[Historical Ciphers](https://github.com/KubaFracek/historical-cipher-decipherment-lab#letters) · [Five labs](#ancient-writing-systems) · [Quickstart](#quickstart) · [Corpora & benchmarks](#machine-readable-corpora--benchmarks) · [Visual atlas](#visual-atlas) · [Reproduce a study](#reproduce-a-study) · [Contribute](CONTRIBUTING.md) · [Cite](CITATION.cff)

## Ancient writing systems

| Writing system | Corpus scale | Experiments | Tests | Highlights & links | CI |
| :--- | :--- | :--- | :---: | :--- | :---: |
| **[Byblos](https://github.com/KubaFracek/byblos-decipherment-lab)** | 43 inscriptions · 1,727 tokens | `exp00`–`exp07` | 7 | [Guide](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/assets/byblos_script_primer_plates.png) · [Study](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/experiments/exp06_tablet_d_deep_structure/notes.md) | [![CI](https://github.com/KubaFracek/byblos-decipherment-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/KubaFracek/byblos-decipherment-lab/actions/workflows/ci.yml) |
| **[Khitan Small Script](https://github.com/KubaFracek/khitan-small-script-decipherment-lab)** | 19 inscriptions · 33,318 graphemes | `exp00`–`exp25` | 31 | [Guide](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/blob/main/assets/khitan_how_to_read_step_by_step.png) · [Study](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/blob/main/experiments/exp24_wsd_and_reader_v3/notes.md) · `khitan_reader.py` | [![CI](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/actions/workflows/ci.yml) |
| **[Linear A](https://github.com/KubaFracek/linear-a-decipherment-lab)** | 1,884 documents · 6,677 signs | `exp00`–`exp05` | 6 | [Guide](https://github.com/KubaFracek/linear-a-decipherment-lab/blob/main/assets/lineara_script_primer_plates.png) · [Study](https://github.com/KubaFracek/linear-a-decipherment-lab/blob/main/experiments/exp02_minoan_morphology_and_libation/notes.md) | [![CI](https://github.com/KubaFracek/linear-a-decipherment-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/KubaFracek/linear-a-decipherment-lab/actions/workflows/ci.yml) |
| **[Meroitic](https://github.com/KubaFracek/meroitic-decipherment-lab)** | 428 inscriptions · 8,110 tokens | `exp00`–`exp32` | 31 | [Guide](https://github.com/KubaFracek/meroitic-decipherment-lab/blob/main/assets/plate1_meroitic_script_primer_and_morphology.png) · [Study](https://github.com/KubaFracek/meroitic-decipherment-lab/blob/main/experiments/exp01_morphology_and_suffix_segmentation/notes.md) · Reader `v5` | [![CI](https://github.com/KubaFracek/meroitic-decipherment-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/KubaFracek/meroitic-decipherment-lab/actions/workflows/ci.yml) |
| **[Rongorongo](https://github.com/KubaFracek/rongorongo-decipherment-lab)** | 25 transcribed tablets · 14,325 glyphs | `exp00`–`exp06` | 6 | [Guide](https://github.com/KubaFracek/rongorongo-decipherment-lab/blob/main/assets/rongorongo_script_primer_plates.png) · [Study](https://github.com/KubaFracek/rongorongo-decipherment-lab/blob/main/experiments/exp02_structural_analysis/notes.md) | [![CI](https://github.com/KubaFracek/rongorongo-decipherment-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/KubaFracek/rongorongo-decipherment-lab/actions/workflows/ci.yml) |

*Total across the ecosystem: **2,399 inscriptions/documents**, **64,157+ sign tokens**, and **81 automated unit tests** verifying corpus integrity, split isolation, and interlinear readers.*

- **Byblos:** Where does the pattern of signs change on tablet *d*?
- **Khitan Small Script:** How do signs combine into blocks on a stone inscription?
- **Linear A:** Does the same formula recur at different sites?
- **Meroitic:** Which word endings recur in funerary and royal texts?
- **Rongorongo:** What changes between parallel passages on tablets H and P?

The five signs on the cover follow the same order as the table. Each is a separate example from the lab’s typeface.

## Quickstart

Clone the collection with all five pinned labs and run the Khitan Small Script Contextual WSD Interlinear Reader in under a minute:

```bash
git clone --recurse-submodules https://github.com/KubaFracek/ancient-scripts-decipherment-lab.git
cd ancient-scripts-decipherment-lab/labs/khitan-small-script
python -m src.khitan_reader --text "𘲇 𘮝 𘱚𘮒𘲦 𘱛𘳑𘰕 𘬝𘱰𘲦" --translate --format markdown
```

Example output (abbreviated):

```markdown
> **Detected Phrases / Anchors:** `大金` (Great Jin (dynasty))
> **SOV Clause Translation:** Great Jin (dynasty) of state / country of blessing / fortune (qudug) of great / grand (pl.)

| # | Unicode (Codepoints) | Kane (2009) | Revised (`/ö,ü/`) | Morphology | Gloss | Tier |
|---:|:---:|:---|:---|:---|:---|:---|
| 1 | 𘲇 `18C87` | `[GREAT]` | `[GREAT]` | `[GREAT]` | Great Jin (dynasty) | A:Confirmed |
| 3 | 𘱚𘮒𘲦 `18C5A 18B92 18CA6` | `g.ur.en` | `g.ür.en` | `g.ür-en` `[GEN]` | state / country | A:Confirmed |
| 4 | 𘱛𘳑𘰕 `18C5B 18CD1 18C15` | `qudug.n` | `qudug.n` | `qudug-n` `[GEN]` | blessing / fortune (qudug) | A:Confirmed |
| 5 | 𘬝𘱰𘲦 `18B1D 18C70 18CA6` | `mo.d.en` | `mö.d.en` | `mö-d-en` `[PL,GEN]` | great / grand | A:Confirmed |
```

## Machine-readable corpora & benchmarks

Every lab exposes normalized, version-tracked corpora alongside **frozen zero-leakage blind-holdout splits** (`splits.json` / `splits_v3.json`) and SHA-256 manifests (`MANIFEST.sha256`), making the collection directly usable as a low-resource computational epigraphy & NLP benchmark:

- **Khitan Small Script** (`labs/khitan-small-script/data/processed/corpus_v5_ceiling.json`, `splits_v3.json`) — 19 Liao/Jin inscriptions, 13,252 word blocks, 33,318 Unicode graphemes (`U+18B00–U+18CFF`), with facsimile-verified phonological audits.
- **Meroitic** (`labs/meroitic/data/processed/`) — 428 funerary and royal inscriptions (8,110 tokens), multi-branch Northern East Sudanic comparanda, and negative-control language suites.
- **Linear A** (`labs/linear-a/data/processed/splits.json`, `src/lineara_corpus.py`) — 1,884 Minoan documents across 59 sites with strict site-level blind holdout (7 entire regional archives held out).
- **Byblos Pseudo-Hieroglyphic** (`labs/byblos/src/ocbi_corpus.py`, `data/processed/splits.json`) — 43 artifact-level inscriptions separating explored bronze tablets (`c`, `d`) from held-out Dunand 1945/1978 canonical tests.
- **Rongorongo** (`labs/rongorongo/src/rongorongo_corpus.py`, `data/processed/splits.json`) — 25 transcribed tablets (`A–Y`, 314 lines, 14,325 Barthel glyphs) with parallel-text clusters (`H–P–Q`, `G–K`) protected from cross-split leakage.

## A first comparison

Start with the [Byblos tablet diagram](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/experiments/exp06_tablet_d_deep_structure/tablet_d_structural_architecture.png). A group of four signs recurs on the reverse of tablet *d*. Its distribution changes near line 31. What could distinguish a closing formula from a change of topic?

Then compare [parallel passages from Rapa Nui](https://github.com/KubaFracek/rongorongo-decipherment-lab/blob/main/experiments/exp02_structural_analysis/structural_analysis_overview.png). The surrounding signs sometimes stay the same while one sign changes. The two examples show how position can help identify a pattern even when its meaning remains open.

## Visual atlas

[![Thirty isolated glyphs arranged in five rows, with Unicode and font-specific labels](assets/specimens.png)](assets/specimens.png)

Each row contains six individual glyphs. The codes under Byblos and Rongorongo identify slots in their respective fonts. Similar shapes across rows do not imply shared sounds or a common origin.

[Original four-script atlas](assets/master_four_scripts_atlas.png) · [Meroitic companion plate](https://github.com/KubaFracek/meroitic-decipherment-lab/blob/main/assets/plate1_meroitic_script_primer_and_morphology.png)

<details>
<summary>View the original illustrated workflow and Khitan example</summary>

![Illustrated workflow with a Khitan example](assets/how_it_works_visual_explainer.png)

</details>

## Reproduce a study

The table above links to the current repositories. The [labs directory](labs/) pins five specific revisions for reference. A recursive clone checks out those versions and lets you verify all 81 unit tests across the ecosystem:

```bash
git clone --recurse-submodules https://github.com/KubaFracek/ancient-scripts-decipherment-lab.git
cd ancient-scripts-decipherment-lab
git submodule status
python -m unittest discover -s labs/linear-a/tests -v
```

Open each lab's README for its environment and experiment commands. Check which inscriptions were used to develop the method and which were held back. A count of signs, a model score, and a proposed translation answer different questions.

### Rebuild the illustrations

On Windows, use Python 3.10 or later with Georgia, Segoe UI, Times New Roman, and the fonts in the submodules. The [cover renderer](src/render_covers.py) writes the six Ancient Scripts covers, the Historical Ciphers cover, matching sharing images, and the five-script plate to the directory you specify. The atlas renderer replaces its original plate, so run it in a clean clone.

```bash
python -m pip install -r requirements.txt
python src/render_covers.py build/covers
python src/render_master_atlas.py
python src/render_github_showcase.py
```

The last command writes the original four-script graphics to `build/legacy/`. The lab repositories use `assets/collection.png` for their individual covers and `.github/social-preview.png` for the corresponding sharing artwork.

## Credits

[Jakub Frąckiewicz](https://github.com/KubaFracek/KubaFracek) · Independent research with AI assistance · [Code licence (MIT)](LICENSE) · [Plates & docs licence (CC BY 4.0)](LICENSE-ASSETS) · [Font credits](NOTICE) · [Contributor guide](CONTRIBUTING.md) · [Agent instructions](AGENTS.md) · [Claude Code guide](CLAUDE.md)

The original plates and documentation are available under [CC BY 4.0](LICENSE-ASSETS). Each lab documents its own corpus, font licences, and attribution requirements.

**Related collection** · [Historical correspondence and ciphers](https://github.com/KubaFracek/historical-cipher-decipherment-lab) has a separate catalogue (73 entries, 1450s–1944).
