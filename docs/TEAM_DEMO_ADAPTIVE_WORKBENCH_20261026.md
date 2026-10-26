# Adaptive experiment workbench: delivered change

26 October 2026. Baseline `d9c3363f9f0416b17b4b1472c6905948cf8cea70`.
This is a functional addition to the same full app, not another standalone
prototype or a claim that an experiment became positive.

## What is now different

Flowers → Adaptive opens an inspectable comparison before the old criteria panel:

- All twelve saved R/A/N/C × seed 17/29/43 endpoints on a common labelled ruler.
- Endpoint scores or descriptive same-seed differences against Random.
- Separate accuracy/macro-recall fields, individual seed/all-three selection,
  pinned recipe details and exact paired table values.
- Clicking a plotted run or pressing Enter/Space pins that exact method and seed.
  Hover/focus preview is separate from committed URL selection.
- Receipt/Back preserves all four `bench_*` selectors. Missing, duplicate,
  wrong-identity and nonfinite values remain unavailable, never zero/partial means.
- A source-bound “Why nearly zero?” disclosure separates feedback qualification
  from recognition accuracy and explains the newly checked assay limitations.

Tomato remains the default. The Flowers theme, existing tools, separate study
populations, 12 endpoints, continuations, nine time brackets, original criteria,
uncertainty and four negative requirements remain intact. No dataset, dependency,
model, inference or training setup was added.

## Verification actually performed

Main's final complete frontend run: **796 passed, 0 failed/skipped/cancelled**,
4.010 seconds. Typecheck and build exited 0. The new workbench has 16 focused
tests, with test-first failures for missing functionality and subsequent fixes.
Main's selector integration was RED 2/22 → GREEN 24/24; scene integration,
compact copy and source-bound diagnostic also had observed RED/GREEN checks.

Actual Python-backed Chromium browser checks on the served build:

- Endpoint → paired switches real values and axis; all 12 run identities remain.
- Additive hover previews without changing pinned Nested; click commits.
- Metric/seed selectors change the exact displayed source pair.
- Clicking Cubic seed 43 pins `flowers_adaptive:C:43` against Random seed 43;
  Space on Nested seed 43 pins its exact point and retains keyboard focus.
- Receipt URL and Return restore paired/accuracy/seed43/N, not a default view.
- The assay diagnosis opens with its training-probe explanation.
- Fresh `/contact/` starts `#/tomato/live`, with no inference action.
- At 390 and 320 CSS px, body width equals viewport width; reduced-motion
  readback is true. The plot and wide tables use labelled local horizontal
  scrolling, not whole-page overflow. Selected source points and table rows stay.

Main inspected actual desktop and narrow screenshots. Proof is outside Git in
the canonical project's `outputs/adaptive_workbench/20261026/acceptance/`.
Human/projector/native Safari/full assistive-technology acceptance is not claimed.
Unchanged export/other-surface checks from earlier versions are historical, not
newly claimed complete end-to-end repetitions.

Member C's final code/scientific review: internal **ACCEPT C0/I0/M0**; no files
changed by that review. This is not independent human scientific approval.

## The result investigation

The [saved-data diagnosis](research/ADAPTIVE_MEASUREMENT_DIAGNOSIS_20261026.md)
records the new audit. Main independently reran the 2,796-episode recomputation
and verified exact agreement with its frozen JSON and original assessment.
No saved-data arithmetic/denominator repair was found. Training-probe saturation
and the small, one-update auxiliary intervention are measurement-design limits.
Any different probe/objective pilot is a new experiment, not an improved result
that can be reconstructed from these logs. No pilot or GPU rental was started.

## Delivery/storage boundary

Useful preview: port 64994, separate `LeafLab-Adaptive-Workbench-20261026`
application-support build/workspace; original 64993/58815/51599 sessions untouched.
Entry `index-Cdb3DXLq.js`, style `style-CVTMJ3Dz.css`. All 16 served assets,
10,286,891 bytes, matched manifest size and SHA-256 over actual HTTP requests.
Existing Vite large-chunk/runtime-font warnings remain; successful delivery is
not a bundle-optimization claim.

Only source/tests and small Markdown records belong in Git. Temporary 76 private
fixture copies, the dependency symlink and duplicate checkout build are cleaned
after verification, with archive recoverability checked. The useful preview,
canonical evidence/dependencies, reproducible audit and existing user work stay.
The same private teammate sidecar suffices; the deeper raw audit is explicitly
separate retained evidence, not a newly required app dependency.
