# Ancient Scripts Decipherment Lab

![Ancient Scripts, five writing systems studied by Jakub Frąckiewicz](assets/collection.png)

Two tablets from Rapa Nui share a passage. What changes between the copies? On Crete, do the quantities on a tablet add up? Each lab pairs an illustrated guide with the inscriptions and Python code behind the study.

[Historical Ciphers](https://github.com/KubaFracek/historical-cipher-decipherment-lab#letters) · [Five labs](#ancient-writing-systems) · [Visual atlas](#visual-atlas) · [Reproduce a study](#reproduce-a-study) · [Contribute](CONTRIBUTING.md) · [Cite](CITATION.cff)

## Ancient writing systems

**[Byblos](https://github.com/KubaFracek/byblos-decipherment-lab)** · [Guide](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/assets/byblos_script_primer_plates.png) · [Study](https://github.com/KubaFracek/byblos-decipherment-lab/blob/main/experiments/exp06_tablet_d_deep_structure/notes.md)<br>
Where does the pattern of signs change on tablet d?

**[Khitan Small Script](https://github.com/KubaFracek/khitan-small-script-decipherment-lab)** · [Guide](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/blob/main/assets/khitan_how_to_read_step_by_step.png) · [Study](https://github.com/KubaFracek/khitan-small-script-decipherment-lab/blob/main/experiments/exp24_wsd_and_reader_v3/notes.md)<br>
How do signs combine into blocks on a stone inscription?

**[Linear A](https://github.com/KubaFracek/linear-a-decipherment-lab)** · [Guide](https://github.com/KubaFracek/linear-a-decipherment-lab/blob/main/assets/lineara_script_primer_plates.png) · [Study](https://github.com/KubaFracek/linear-a-decipherment-lab/blob/main/experiments/exp02_minoan_morphology_and_libation/notes.md)<br>
Does the same formula recur at different sites?

**[Meroitic](https://github.com/KubaFracek/meroitic-decipherment-lab)** · [Guide](https://github.com/KubaFracek/meroitic-decipherment-lab/blob/main/assets/plate1_meroitic_script_primer_and_morphology.png) · [Study](https://github.com/KubaFracek/meroitic-decipherment-lab/blob/main/experiments/exp01_morphology_and_suffix_segmentation/notes.md)<br>
Which word endings recur in funerary and royal texts?

**[Rongorongo](https://github.com/KubaFracek/rongorongo-decipherment-lab)** · [Guide](https://github.com/KubaFracek/rongorongo-decipherment-lab/blob/main/assets/rongorongo_script_primer_plates.png) · [Study](https://github.com/KubaFracek/rongorongo-decipherment-lab/blob/main/experiments/exp02_structural_analysis/notes.md)<br>
What changes between parallel passages on tablets H and P?

The five signs on the cover follow the same order as the list. Each is a separate example from the lab’s typeface.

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

The table links to the current repositories. The [labs directory](labs/) pins five specific revisions for reference. A recursive clone checks out those versions.

```bash
git clone --recurse-submodules https://github.com/KubaFracek/ancient-scripts-decipherment-lab.git
cd ancient-scripts-decipherment-lab
git submodule status
```

Open the selected lab's README for its environment and commands. Check which inscriptions were used to develop the method and which were held back. A count of signs, a model score and a proposed translation answer different questions.

### Rebuild the illustrations

On Windows, use Python 3.10 or later with Georgia, Segoe UI, Times New Roman and the fonts in the submodules. The [cover renderer](src/render_covers.py) writes the six Ancient Scripts covers, the Historical Ciphers cover, matching sharing images and the five-script plate to the directory you specify. The atlas renderer replaces its original plate, so run it in a clean clone.

```bash
python -m pip install -r requirements.txt
python src/render_covers.py build/covers
python src/render_master_atlas.py
python src/render_github_showcase.py
```

The last command writes the original four-script graphics to `build/legacy/`. The lab repositories use `assets/collection.png` for their individual covers and `.github/social-preview.png` for the corresponding sharing artwork.

## Credits

[Jakub Frąckiewicz](https://github.com/KubaFracek/KubaFracek) · Independent research with AI assistance · [Code licence](LICENSE) · [Font credits](NOTICE) · [Contributor guide](CONTRIBUTING.md) · [Agent instructions](AGENTS.md)

The original plates and documentation are available under CC BY 4.0. Each lab documents its own corpus, font licences and attribution requirements.

**Related collection** · [Historical correspondence and ciphers](https://github.com/KubaFracek/historical-cipher-decipherment-lab) has a separate catalogue.
