# Current team handoff — 6 October 2026

This is the small private collaboration repository, not a copy of the owner's
whole research workspace. Start with [README](../README.md) and [SETUP](SETUP.md).
The [latest app verification](VERIFICATION_20261006.md) records the actual checks
and separates them from the older baseline receipts.

## What teammates can do now

| Task | Included / required |
|---|---|
| Read all retained model comparisons, runtime and development studies | Research: 15 conditions × 3 separate dataset panels, small bundled evidence; no model run |
| Describe an ordinary photo | Upload/preview/history code included; new text generation requires pinned Qwen base and compatible local Mac runtime, not bundled |
| Inspect model changes, save/reopen reports, export HTML/CSV/JSON | Included 940-row historical comparison; no weights or GPU needed; previews omitted |
| Work on the browser UI, persistence, APIs and tests | App source plus generated fixtures; use your own local workspace |
| Import and preview a new image | Pillow and your image; this alone does not classify it |
| Classify a new image with the trained specialist or Qwen | Request exact project states/admission metadata; obtain permitted public bases separately; native setup is not bundled |
| Read the latest academic findings | [Paper](research/SECOND_OPINION_PAPER.md), [aggregate summary](research/second_opinion_summary.json), [all-arm table](research/all_arms_by_panel.csv) |
| Develop second-opinion research code without a GPU | Retained implementation and generated tests below; no real study is run |
| Reproduce or fine-tune models | Source is included, but ask the owner for exact preparation/checkpoint/provenance inputs and agree a separate bounded run; not turnkey |

The October 6 refresh adds the accepted upload-first Describe image and read-only
Research pages. [Describe image](IMAGE_DESCRIPTIONS.md) remains distinct from
Leaf comparison and [Research](RESEARCH_VIEW.md). No app router was promoted;
opening the app does not download assets or run a model. The October 5 research
implementation, paper and selected results remain unchanged.

## Latest scientific result

The fixed source-only study completed: 580 images / 452 groups, 16 model loads,
6,389 prediction attempts and 252 CPU selector fits. These are not 252 newly
trained vision models. The excluded 138 validation and 940 comparison images
were not part of this source study; the app's older 940-row comparison is a
separate evidence population.

Compact classified 535/580 correctly; the fixed pretrained Qwen condition
classified 105/580 correctly. At the 20% per-fold ceiling, full benefit routing
used 10 calls, corrected 2 errors and introduced 5 harms. No nonzero-budget arm
improved overall correctness. The specialist remains the default; automatic
Qwen override was not promoted. Qwen's concentrated outputs are observed,
not a diagnosed universal model defect.

This is exploratory source-development evidence: cached expert-training
ancestry and exposure limit generalization, no bootstrap is reported, and
component cost replay is incomplete—not measured total routed latency. The
paper is an AI-assisted draft for human review, not a novelty or submission
certificate. Read all limitations before quoting results.

## Generated research checks

Optional environment, separate from ordinary app use; these commands install
small scientific/development dependencies from your configured package index,
not models or datasets. Use Python 3.11:

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements-research.txt
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD:$PWD/src" .venv/bin/python -B -m pytest -q \
  tests/leaf_second_opinion/test_contracts_admission.py \
  tests/leaf_second_opinion/test_features.py \
  tests/leaf_second_opinion/test_selector.py \
  tests/leaf_second_opinion/test_evaluation_replay.py \
  tests/leaf_second_opinion/test_source_package.py \
  tests/leaf_second_opinion/test_source_campaign_cli.py \
  -p no:cacheprovider
```

These exercise generated rows/fake interfaces, source-package closure and
missing-authority refusal. They do not access real image/model payloads or
reproduce accuracy. Older/full test trees can require optional assets or native
dependencies; they are not the onboarding command. No active run approval or
model runtime is shipped. Do not run native collect/train/inference merely to
check setup. The [historical campaign guide](guides/2026-10-04_second_opinion_source_campaign.md)
describes a gated package format; its preparation-time statements are dated
context, not a claim that the recorded study remains unfinished.

## Files deliberately kept out

Datasets/images, pretrained weights, trained checkpoints/adapters, raw result
archives, virtual environments, caches, private SQLite stores, sessions,
credentials and active rental/operator state remain outside Git. Only selected
historical completion facts appear in explicitly labeled display projections;
see [Research evidence packaging](RESEARCH_EVIDENCE.md). Obtain publicly
downloadable assets using [TEAM_ASSET_SETUP](TEAM_ASSET_SETUP.md); request only
the necessary project-specific artifacts from the owner. A private repository
does not itself grant dataset/model redistribution rights.

The aggregate JSON is a clearly labeled selection of existing summary fields,
not a replacement for original receipts. The CSV is byte-preserved. The paper
body/tables/references are unchanged; its access appendix is adapted for this
checkout. Original full evidence, reviews and source-of-truth records remain
with the owner. Frozen historical evidence and the initial
[manifest](../HANDOFF_MANIFEST.json)/[verification](../VERIFICATION.json) are
preserved; they describe the original baseline, not this later revision.

## Collaboration and remaining human actions

Follow [CONTRIBUTING](CONTRIBUTING.md): one focused branch and pull request,
relevant tests, exact changed files and honest limitations. Preserve scientific
identities and protocol decisions; do not force-add ignored assets. Repository
access is owner-managed. The owner needs each teammate's GitHub username before
inviting them; no invitations or public release are implied by this handoff.

The next useful work is a teammate clone/start/test walkthrough and an assigned
code or writing contribution. Additional rentals, experiments or an automatic
training bootstrap are not prerequisites for sharing this version.
