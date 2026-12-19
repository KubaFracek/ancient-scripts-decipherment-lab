# Contributing to Ancient Scripts

This repository holds the collection index and illustrations. Each of the [five labs](README.md#ancient-writing-systems) maintains its own corpus, code and reports.

## Where to contribute

- For a broken link, a credit correction or a problem with an illustration, open an issue here. Include the page, the affected section and a source for any correction.
- For a sign, reading or experiment, open an issue in the relevant lab. Cite the object, line and edition. Explain what you observed and which parts of the interpretation remain uncertain.
- For a new experiment, follow the lab's own contributor guide. Describe the data split, baseline and controls. Keep the held-out material separate from model development.

## Check a collection change

1. Follow the [setup instructions](README.md#reproduce-a-study) to get the pinned lab revisions.
2. Check local links and images. Confirm that each external link still reaches the intended lab.
3. For renderer changes, inspect the output at full width and at phone width. Use a clean clone when regenerating tracked plates.
4. Run `git diff --check` and `python -m compileall -q src`. Keep submodule revisions unchanged unless the pull request explicitly updates the pins.

See the [code of conduct](CODE_OF_CONDUCT.md) and [security policy](SECURITY.md).
