# Ancient Scripts collection

This repository indexes five independent labs. Read README.md and .gitmodules to distinguish links to current branches from pinned revisions under labs/.

- For documentation changes, check relative links, image paths and the target repositories in the list of research questions. Run `git diff --check`.
- Keep submodule revisions unchanged unless the task calls for updating them. Check `git submodule status` before using their files.
- For atlas work, inspect src/render_master_atlas.py and its Windows font paths. Render in a temporary checkout when comparing output because the script writes directly to the tracked PNG.
- Attribute findings to a specific lab and experiment. Separate observed sign patterns from proposed readings.
