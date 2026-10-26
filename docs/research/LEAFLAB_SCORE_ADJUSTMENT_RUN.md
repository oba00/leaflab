# LeafLab score-adjustment comparison

**Source preparation only. Do not start a GPU from this file.** No retraining,
model promotion, downloads or held-test access. Use the six existing
equal-uniform / balanced-uniform checkpoints (seeds17,29,43), not guided v3.

| Use | Existing images | Early / Late / Mold |
|---|---:|---:|
| Fit the score offsets |119 PlantVillage calibration|9 /98 /12|
| Evaluate separately |19 PlantSeg audit|5 /3 /11|
| Exclude from scoring |580 training images|102 /373 /105|

These are **previously exposed development sets**, not a new held-out test.
Known groups and original/prepared image hashes do not overlap across roles.
Physical-leaf independence is unknown. The evaluation set is tiny and from a
different source; report all-class trade-offs, not confirmed superiority.

## What runs

1. Load the existing frozen Qwen/scorer once; restore six pinned checkpoints.
2. Score all three complete disease answers plus EOS for each photo, in one
   three-candidate batch. Sum token log likelihoods; no length normalization.
3. Fit two class offsets on the119calibration photos only. Late offset stays0;
   Early/Mold use the fixed[-4,4]/0.25grid, class-balanced NLL plus0.01ridge.
4. Freeze offsets, then evaluate on the separate19photos. Report unadjusted,
   adjusted and archived greedy results, including all diseases, macro recall,
   macro F1, accuracy, confusions and paired fixes/regressions for every seed.
5. Verify outputs, back up the small results archive, then notify and Stop the
   exact authorized instance after independent destination readback.

Exactly2,484candidate sequences; zero training updates and zero new greedy calls.
The main contrast is adjusted equal-uniform vs unadjusted balanced-uniform;
both-adjusted is also reported. No inference result or speed is known yet.

## Prepared local package

Repository:
`/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification`

New source (existing attached worktree):
`/Users/virayatta/.codex/worktrees/leaf-reference-preparation/vlm_vs_specialized_image_classification/experiments/leaf_score_adjustment`

Kit and disabled request:
`outputs/leaf_recognition/score_adjustment_20261014/score-adjustment-kit.tar.gz`
and `prepared/request-template.json`. The adjacent `.readback.json` binds every
kit member and its source-inventory SHA. No images, models or checkpoint tensors
are included. Existing model/recognizer source is copied unchanged into the kit.

## Future Main-operated launch, only after fresh authority

The last verified state of55581615is Stopped. Current source preparation does
not authorize Start, SSH, spending or a new rental. Historical retained paths
in the template are pointers, not fresh accessibility claims. If access/assets
are missing, stop before model entry; do not download/retrain silently.

On a separately authorized run, Main verifies exact provider/host/boot/GPU and
existing retained assets/runtime, stages the small kit in a new directory, and
fills the request once. Bind the kit-inventory SHA, actual original window start,
fresh issuance, current quote/cost ceiling and exact resource identity. Proposed
bound: at most1hour inference plus20minutes preservation, at most$5incremental;
neither is active authority now. A100 availability and actual throughput remain
unverified. Do not reset the clock or recycle an old request.

Retained Python, if still present:
`/workspace/spatial_55581615_runtime_20261013/teacher/bin/python`

Single remote execution command after the request is admitted:

```sh
cd /workspace/leaflab_score_adjustment_20261014/kit
PYTHONPATH="$PWD/src:$PWD" /workspace/spatial_55581615_runtime_20261013/teacher/bin/python -u -B -m experiments.leaf_score_adjustment.release --request /workspace/leaflab_score_adjustment_20261014/request.json
```

Run in a persistent supervised remote session. This command performs no provider
actions. It writes an exclusive launch marker, starts an independent GNU timeout
process group, exports/calibrates/evaluates, reaps the child and writes an exit
receipt. The bounded worker remains guarded if the SSH/control plane disconnects.
Main must still monitor actual finite progress and Stop paid compute; timeout
terminates research, not provider billing. No hidden retry/resume or partial
checkpoint stitching. On failure inspect retained traceback/log/markers first.

Do not rerun a launch merely because the SSH command returned no response.

## Output and verified preservation

Each checkpoint has raw score/token-count JSONL. The run also writes separate
calibration/evaluation score files, frozen `offsets.json`, `comparison.json`,
protocol, completion and full inventory. Check `RUN.exit.json` says completed
and child reaped, and independently confirm owned processes are absent.
The analysis path is stdlib/JSON only; no model is needed to review results.

Remote archive command, replacing absolute `RUN`/`ARCHIVE`/`RECEIPT` with this
actual attempt's paths:

```sh
PYTHONPATH="$PWD/src:$PWD" /workspace/spatial_55581615_runtime_20261013/teacher/bin/python -B -m experiments.leaf_score_adjustment.custody --output RUN --archive ARCHIVE --receipt RECEIPT
```

The archive includes output files and actual launch/process/preflight/exit/log
controls. Failed terminal attempts can be retained honestly, never published as
complete. Preserve pre-entry failures' sibling controls even if no run directory
was created. The source kit is already retained on Mac; keep it with the results.

Copy only that modest inventoried archive to the approved local preservation
folder. Verify the copied archive with the existing Mac Python and this package:
`python -B -m experiments.leaf_score_adjustment.custody --verify ARCHIVE --receipt MAC_RECEIPT`.
Every member's count, size and SHA must pass; compare archive SHA with remote
receipt. This is byte-only storage/readback, not permission for Mac image/model
execution. Notify exact instance, inventory, destination and readback before
one authorized Stop, then independently verify provider stopped state. Never
Destroy or assume stopped overlay is permanent backup.

## Interpretation / handoff

No offset is fitted on evaluation labels. Calibration and evaluation use the
same canonical answer-scoring rule. Archived greedy generation may differ from
zero-offset argmax; report that difference rather than crediting it to offsets.
Report boundary fits without expanding the grid. Seed ranges are not confidence
intervals; the same19photos occur at all seeds. Keep original v2 results and demo
unchanged; this comparison cannot by itself establish a novel superior model.

Rubric: matched controls, implementation, critical analysis, reproducibility.
Source tests and self-review establish preparation, not GPU efficacy. Class-score
adjustment has prior art (see frozen design); it is a diagnostic here. Main is
the next operator; A/B/C remain on hold. No Git push is included.
