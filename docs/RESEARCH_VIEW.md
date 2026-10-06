# Research: use the retained results

Start the app using [SETUP](SETUP.md), then choose **Research** in the sidebar.
This page reads bundled small evidence. It needs no weights, GPU or dataset
download, and creates no inference job or report merely by opening it.

## Model comparisons

Choose PlantCity (842 images), PlantSeg (39) or Imtiaz (59). Each table shows
fifteen recorded conditions, including specialists and VLMs. Expand **Evidence**
for the relative record path and pointer. Sources are separate: no pooled
headline or universal winner. Imtiaz has only one leaf-mold image.

Accuracy and Macro-F1 display percentages. Some rows are three-training-seed
means with sample SD; others are single conditions. SD is not a confidence
interval, and missing SD is not zero. Architectures, recipes and training
budgets differ. These examined panels are not fresh field validation.

Selected checkpoints are separate from the seed means. Their checkpoint byte
size is not RAM usage; historical retained evidence does not prove local model
readiness. **Inspect Qwen 4B changes** opens the 940-image Model Change Inspector.
It compares the one retained pretrained/LoRA pair, not every table condition.
Saved reports and selected report exports remain available without inference.
Dataset image previews are omitted from this source/metadata repository.

## Runtime and development

Measured runtime retains the recorded hardware, precision, units and measurement
scope for DINO B, Compact classifier and Compact application. The different
operations are not an equal-task speed ranking. Missing timings stay unmeasured.

Development studies retain Anchored DINO, Geometry, Patch and source-only second
opinion. Expand their recorded metrics/rules. A completed source no-go is a
scientific negative result, not a crashed job or promoted model. Geometry/Patch
six-cell weighting differs from second-opinion group-within-source weighting.
Cached ancestry, exposed data, uncertainty and incomplete replay-cost caveats
remain visible. No healthy/unknown screening or treatment claim is supported.

## Small document exports

Explicit buttons download only the core narrative, accepted second-opinion
narrative or all-arm CSV. No model, dataset or raw result archive is included.
These fixed documents are also directly readable under the paths in
[the catalog](../src/leaflab/research/catalog.py). Use an ordinary browser if
an embedded browser cancels a download; the local UI acceptance observed that
limitation, without establishing its cause.

**Refresh evidence** reads again; it does not rerun or repair research. Missing,
unsafe or conflicting evidence makes only its dependent card unavailable. Do
not invent replacement values or weaken the checks. This checkout includes
the eighteen JSON dependencies and three documents; three JSON files are
clearly labeled sharing projections, not original verification receipts.
Read [RESEARCH_EVIDENCE](RESEARCH_EVIDENCE.md) for exact provenance and limits.

For a new photo use [Describe image](IMAGE_DESCRIPTIONS.md), a separate explicit
local Qwen task requiring its own assets/runtime. Research results are not
automatically passed to Qwen. This feature improves evidence usability, not
scientific novelty, accuracy, general-domain diagnosis or deployment validity.
