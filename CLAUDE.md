# CLAUDE.md — Ancient Scripts Decipherment Lab

## Architecture

This repository is the top-level index, visual atlas, and CI umbrella for five independent computational-epigraphy laboratories pinned as Git submodules under `labs/`:

- `labs/byblos` — Byblos Pseudo-Hieroglyphic (43 inscriptions, `exp00`–`exp07`)
- `labs/khitan-small-script` — Khitan Small Script (19 inscriptions / 33,318 graphemes, `exp00`–`exp25`, `src/khitan_reader.py`)
- `labs/linear-a` — Minoan Linear A (1,884 documents across 59 sites, `exp00`–`exp05`)
- `labs/meroitic` — Meroitic (428 inscriptions / 8,110 tokens, `exp00`–`exp32`, Reader `v5`)
- `labs/rongorongo` — Rapa Nui Rongorongo (25 transcribed tablets `A–Y`, `exp00`–`exp06`)

Root `src/` contains the Python/Pillow renderers for collection covers, specimen plates, and the master atlas.

## Verification Commands

```bash
# Syntax check for root renderers
python -m compileall -q src

# Whitespace and diff hygiene
git diff --check

# Run all 81 unit tests across all five pinned labs (requires --recurse-submodules)
python -m unittest discover -s labs/byblos/tests -v
python -m unittest discover -s labs/khitan-small-script/tests -v
python -m unittest discover -s labs/linear-a/tests -v
python -m unittest discover -s labs/meroitic/tests -v
python -m unittest discover -s labs/rongorongo/tests -v
```

## Methodological Rules (Non-Negotiable)

1. **Zero-leakage blind holdouts:** Never tune parameters, keys, lexicons, or heuristics on frozen blind-holdout splits (`data/processed/splits*.json`) in any lab.
2. **Separate observation from hypothesis:** Always distinguish attested sign patterns, facsimile evidence, and published scholarly readings from speculative or model-proposed readings.
3. **Submodule discipline:** Keep submodule pins under `labs/` unchanged unless explicitly updating them after verifying each lab's test suite.
4. **No silent overwrites of tracked plates:** `src/render_master_atlas.py` writes directly to tracked PNGs; render into a temporary directory or clean clone when comparing visual diffs.
5. **Attribution:** Every quantitative claim must cite the specific lab, experiment folder (`experiments/expXX_...`), and its control/null result.
