# Mānoa Engineering Planner overnight report

Branch `overnight/fix-ansc-fixture` starts at `2edf37e`, the local `origin/master` ref. The audit lists `bf072fe` as its baseline.

- `7d6a14d` updates the ANSC 687 golden tree to require both MBBE 402 and MBBE 402L. It also adds seven reduced catalog HTML fixtures so all 11 course golden cases and the coverage and required-field checks run on a clean checkout.
- `1b0b3c7` adds a root README with local planner, visualizer, analyzer, and test instructions.

`python -m pytest -q tests` went from 93 passed, 13 skipped, and one failed to **119 passed with zero skips**. Git whitespace checks passed. Browser behavior was outside the verification scope.

The commits touch test files and root documentation only. No overlap is expected with the audited changes in `web/app.js`, `visualizer/`, `scripts/build_star_offerings.py`, generated prerequisite graphs, or `share/`. The main checkout was left alone, so changes made there after the audit remain unverified. No build scripts ran and no changes were pushed, merged, or deployed.
