# Team refresh verification — 5 October 2026

This note supplements, and does not replace, the original
[baseline verification](../VERIFICATION.json). Main performed these checks in
the separate curated Git checkout, using an existing Python 3.11.15 interpreter
on macOS. This is not a fresh-machine installation or native-model certificate.

## Observed checks

- 60 focused generated second-opinion checks passed in 5.45s: contracts,
  features, selector, evaluation/cost replay, source-package closure and CLI
  refusal without authority. NumPy 1.26.4, SciPy 1.17.1, scikit-learn 1.7.1,
  pytest 8.4.1 and Pillow 12.2.0 were already installed; no installation occurred.
- 75 generated retrospective-accounting checks passed in 0.29s. These test
  synthetic fixtures, not a replay of the actual scientific study.
- The retained isolated HTTP acceptance harness passed against this checkout:
  all 940 included comparison rows (842/39/59), 24 static routes, authentication,
  save/idempotent reopen, restart and JSON/CSV/HTML export. The CSV contained
  940 data rows. Missing historical previews stayed explicitly unavailable.
- A generated PNG could be imported, previewed and reopened. Unavailable
  Compact/Qwen requests refused without launching model workers; zero runs
  were created. No Torch, Transformers, NumPy or OpenCLIP was imported by this
  HTTP harness. Pillow handled the generated image.
- The HTTP harness blocked reads of the owner's original source/evidence/
  catalog/experiment directories and live app store. Only its own temporary
  workspace/server was created and removed; the live app was not restarted.

Existing app and historical experiment source bytes were unchanged; their
full suites were not repeated for an additive source/documentation handoff.
The new research modules/scripts/tests and historical campaign guide were
copied byte-for-byte from accepted local work, not redesigned for sharing.

## Evidence scope

The [paper](research/SECOND_OPINION_PAPER.md) preserves the accepted draft body,
tables and references; its appendix is adapted for team access. The
[CSV](research/all_arms_by_panel.csv) is copied unchanged. The
[aggregate JSON](research/second_opinion_summary.json) selects existing numeric
fields and labels its derivation; it omits machine/execution identities.
These are retained results, not new fitted models or a new source analysis.

No datasets, weights, native model operations, real study reruns, private
workspaces or provider calls were needed for these checks. Full historical
reproduction requires the separately requested original evidence and assets;
native Windows/WSL, fresh dependency resolution and other machines remain
unverified. A private repository is not a redistribution-rights certificate.

The maintainer checks the exact changed-path allowlist, small regular text
files, documentation links/shell syntax, recognizable credential patterns,
frozen baseline/source equality and remote privacy before publishing. That
bounded scan cannot guarantee detection of every possible secret. Publication
identity is recorded by Git; this note does not manufacture a future commit,
independent review or remote success claim.
