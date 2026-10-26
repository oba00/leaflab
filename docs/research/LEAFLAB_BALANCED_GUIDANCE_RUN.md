# LeafLab guidance v2 — source-ready run guide

This is a new experiment candidate, not a corrected accuracy result. A100
55581615 remains last verified stopped. Do not execute an old launcher or start
compute from this document. Obtain a fresh finite resource window first.

## What changes

Class-balanced answer loss; whole-photo image tokens weighted 1; detail weights
centered around 1 with a fixed bounded spatial residual. Uniform and shuffled
controls distinguish class balancing and meaningful region placement. Three
fixed adapter seeds, five conditions, one frozen backbone/scorer. Existing
classifiers and v1 demo results stay intact. No manual review at inference.

## Before starting paid compute

Generated/compatibility checks passed: 70 in 5.86 seconds. The source-kit member
readback is recorded beside `outputs/leaf_recognition/balanced_20261014/source-kit.tar.gz`.
Confirm a
fresh host offer/availability, spending limit, fixed research/compute deadlines
and backup destination. No installation, model acquisition or scientific design
is deferred to idle paid time. If retained assets are inaccessible, report that
before renting; do not assume Stop/Start guarantees access.

The source kit contains code, generated tests, design/plan and this guide, with
no real images or model weights. Reuse the following retained
remote inputs; these are historical paths, not claims of current access:

- Root: `/workspace/leaflab_recognition_20261013_1418`.
- Manifest: `run7/manifest.json`, SHA
  `bd43a01b35807f5937bd360eb3989a5b1b072a0a36fc4a0080b8740fded45089`.
- Images: `package-v4/assets/source` and `package-v4/assets/native`.
- Frozen scorer from `run7/whole_lora.pt`, 2,182,133 bytes, SHA
  `cc18749fea23b02d8c3cdbc694bb617f6934ab2cb15769bba0ed0112b7548b42`.
  The old adapters are **not** used as v2 initialization. All new arms reset
  adapters and optimizer; only the verified scorer is reused.
- Qwen snapshot:
  `/workspace/spatial_55581615_teacher_assets_20261013/verified/qwen/ebb281ec70b05090aa6165b016eac8ec08e71b17`.
- Existing Python:
  `/workspace/spatial_55581615_runtime_20261013/teacher/bin/python`.

The small manifest/checkpoint are also in the independently verified Mac archive
`outputs/preservation/leaflab_recognition_55581615_20261014/leaflab-recognition-final7-20261014.tar`.
Only extract/copy those exact members if needed. Public model/dataset bytes are
not claimed to have permanent Mac custody. No new whole-instance copy.

## One future command, after explicit resource approval

Extract the verified source kit into a **new** code directory. Set `PYTHONPATH`
to its `src` directory and root; use the existing Python. Prepare a small request
JSON with these exact keys:

```json
{
  "schema": "leaflab_balanced_run_request_v2",
  "execute": false,
  "issued_epoch": null,
  "research_end_epoch": null,
  "compute_end_epoch": null,
  "host": {"hostname": null, "boot_id": null, "gpu_uuid": null},
  "instance_id": null,
  "manifest": null,
  "source_root": null,
  "native_root": null,
  "snapshot": null,
  "scorer_checkpoint": null,
  "output": null
}
```

This example is intentionally inactive and rejected by the runner. Main fills
it from fresh observed identity and the new human-authorized window, sets
`execute` true and chooses a new absolute output path. Request age must be under
ten minutes at launch; research window cannot exceed eight hours and must leave
at least twenty minutes before the separately enforced compute Stop. Do not
renew the clock after entry. A shorter measured window is preferred.

```sh
python -u -B -m leaflab.recognition.balanced_run --request /absolute/fresh-request.json
```

The launcher refuses Mac native work, mismatched host/boot/GPU, reused output,
missing GNU timeout, stale requests, changed original manifest/scorer or missing
offline model assets. A one-shot release marker prevents duplicate launch. GNU
timeout owns the worker group; exceptions preserve logs and do not retry. This
command has no provider Start/Stop/Destroy or purchase API. Main must separately
monitor the paid instance and perform the authorized verified Stop; a killed
worker does not stop GPU billing.

## Outputs and closeout

The fixed queue produces fifteen fresh adapters and development prediction sets:
equal/uniform, balanced/uniform, equal/guided, balanced/guided, balanced/shuffled
for seeds17/29/43. Scorer is not retrained. No held test is opened. Earlier v1
baseline/results are preserved separately, not relabeled as a matched v2 seed.

Read `progress.json`, the per-arm files, `completed.json`, `inventory.json` and
the parent `.exit.json`. Completion requires all15, not a surviving best arm.
Report macro recall/F1, every class, early-blight errors, overall accuracy,
invalids, paired corrections/regressions, source/role and actual resource cost.
Every saved checkpoint is deserialized and checked tensor-for-tensor and
field-for-field before its evaluation is published.
Do not pool seeds as independent photos or select a new method on accuracy alone.
Source tests and old timing are not proof of v2 performance or runtime.

Preserve every new checkpoint/prediction/source/receipt and failure off-instance;
verify every count, size and SHA. Notify the exact instance, inventory and verified
destination before one authorized compute Stop, then independently confirm it.
Keep disk; do not Destroy. Stop sooner if complete or blocked; no filler runs.

The current demo continues to show the actual v1 results. Only integrate new
results after full native readback. Improved early-blight/generalization claims
require actual evidence and a separately frozen untouched confirmation cohort.
