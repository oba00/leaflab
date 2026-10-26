# Flowers 102 — initial GPU run

**15 October: this initial run is complete; do not relaunch it.** All six fits
and the remote tensor/metric audit passed. Mean validation accuracy: full
Compact87.12%, overview-only82.09%, with Compact ahead in all three seeds.
[Actual execution, results and custody status](../../outputs/research_notes/2026-10-15_leaflab_flowers102_execution.md).
The instructions below describe the original package, not renewed run authority.

**Purpose:** establish the full Compact baseline on the new main benchmark,
with an overview-only ablation. No refinement, Qwen training, final test or
tomato demo change is included in this first run.

Official splits: 1,020 train / 1,020 validation / 6,149 test, 102 categories.
Only train and validation enter the run package. Three seeds, twenty epochs;
same ImageNet initialization, train images, optimizer settings and update count.
Full Compact sees one overview and nine fixed detail tiles; the ablation sees
the overview. Their compute is measured separately, not claimed equal.

The complete portable commands and runtime/backup rules are in
[RUN_GUIDE.md](/Users/virayatta/.codex/worktrees/leaf-reference-preparation/vlm_vs_specialized_image_classification/experiments/flowers102/RUN_GUIDE.md).
Current physical data/package verification and archive identity are recorded in
[the preparation checkpoint](../../outputs/research_notes/2026-10-15_leaflab_flowers102_preparation.md).

Any future GPU phase requires a fresh explicit bounded resource decision, actual host
identity and compatible CUDA environment. Use the included one-shot launcher;
do not start paid compute while data preparation is incomplete. Final validation
results may guide one refinement and its matched control; they do not prove a
contribution in advance. The official test phase remains separately closed.
