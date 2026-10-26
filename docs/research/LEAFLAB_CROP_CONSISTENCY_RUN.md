# Crop-supervised continuation — run guide

Purpose: train a recognizer that handles crop variation, while keeping LeafLab's
normal whole-photo + two selected crops unchanged. This is a new training study,
not a repeat of the completed score/crop diagnostics.

## Fixed run

| Arm | Training presentations per photo | Loss |
| --- | --- | --- |
| A: continuation | Original pair twice | Supervised disease CE |
| B: crop_augmented | Original + sampled alternative | Supervised disease CE |
| C: crop_consistent | Same original + alternative as B | Supervised CE + 0.1 JS |

Three retained `equal_uniform` seeds: 17, 29, 43. Every arm restores its seed's
original checkpoint, then uses a fresh AdamW optimizer. One extra epoch over
580 Fit photos; effective batch 8; learning rate 0.0001; clip 1; no class weights.
Each arm: 73 updates, 580 photo events, 1,160 configurations, 3,480 complete-answer
sequences. Nine arms total. All arms use the same six-answer forward budget per
photo; C alone adds the consistency gradient. These defaults are prospective,
not tuned on the exposed development results.

Only the existing value adapters learn. The Qwen backbone and learned crop
scorer remain frozen. Alternative pairs are chosen by photo ID/seed/epoch from
the unchanged candidate pool, with no labels or oracle answers in the sampler.
The correct label supervises both configurations; consistency cannot replace it.
Three-disease normalized scores are loss inputs, not app confidence percentages.

## Before any paid run

Source preparation does not authorize Start or spending. Obtain a fresh explicit
training window/resource approval, then inspect the intended GPU identity and
available assets. Do not renew the expired diagnostic window or reuse its request.
Use an 80GB-class BF16 CUDA device and at least 10GiB working headroom; actual
six-sequence memory/throughput remains to be measured on this training path.

Prepared folder: `outputs/leaf_recognition/crop_consistency_20261014/prepared`.
`metadata/input-plan.json` maps only the 718 required photographs and three
retained adapter checkpoints to verified existing Mac custody. Masks, alternative
models, old diagnostic predictions and full public datasets are not required.
The scorer is already inside each retained checkpoint. Public Qwen weights are
separate pinned assets; reuse the Taiwan snapshot if it is still available.

To create a byte-only input transport from existing custody, without decoding:

```sh
PYTHONPATH="$LEAFLAB_REPO/src:$LEAFLAB_WORKTREE" "$LEAFLAB_PYTHON" -B -m experiments.leaf_crop_consistency.prepare \
  --repo "$LEAFLAB_REPO" \
  --transport-plan "$LEAFLAB_PREPARED/metadata/input-plan.json" \
  --output "$LEAFLAB_TRANSPORT"
```

These variables refer respectively to the existing primary repository, worktree,
generated-test Python, prepared folder and a new archive path. This command only
copies already-preserved bytes. Transfer only missing required payloads when the
remote host already has verified matching files; do not reacquire the dataset.
Never execute a real model or decode the archived photographs on the Mac.

## One Linux training command after authorization

Stage the source kit in a fresh directory and verify its inventory hash. Restore
the required inputs and retained parents, preserving exact paths and hashes.
The inactive `request-template.json` deliberately has `execute: false` and null
resource fields. Main fills a separate request with fresh instance/host/boot/GPU,
the approved original window, absolute research/compute deadlines, observed rate,
usage cap, staged kit inventory and absolute asset/output paths. Leave at least
20 minutes after research for verified off-instance preservation. Account for
bandwidth separately from the guard's conservative base-compute calculation.

From the extracted kit directory, using the host's existing compatible Python:

```sh
PYTHONPATH="$PWD/src:$PWD" python -u -B -m experiments.leaf_crop_consistency.release \
  --request /absolute/path/to/new-authorized-request.json
```

The supervisor owns an independent GNU timeout/process group. An exclusive
launch marker prevents duplicate release. It loads the backbone once, restores
each parent before each arm, records progress and retains failures without retry.
No downloads, Start, Stop or provider mutations are built into this command.
Run the supervisor detached only through the normal Main operator, retaining its
PID/birth and log; do not launch a second copy after an uncertain connection.

Inspect the real first sustained training cadence and projected remaining queue.
Do not silently change epochs, loss, seeds or conditions to make a deadline fit.
If an actual engineering failure occurs, preserve its traceback and partial
outputs; do not automatically repeat entered training.

## Outputs and interpretation

Each arm saves a new distinctly identified checkpoint, a training journal,
138 original-input greedy predictions, per-disease/source/role metrics, timing,
memory and parent provenance. The full report contains B−A, C−A and C−B deltas,
paired fixes/harms and all three seeds. Saved checkpoints receive a full tensor
readback on the GPU host; JSON metrics and file hashes can be audited on Mac:

```sh
PYTHONPATH="$PWD/src:$PWD" python -B -c \
  'from experiments.leaf_crop_consistency.run import audit_results; print(audit_results("/absolute/copied/run"))'
```

Require a clean supervisor exit and owned-process reaping as well as the result
audit. Back up the entire unique run, source kit, request, launch/process/exit
records and log to an inventoried Mac archive; verify every member size/hash/count.
Notify the instance, inventory, destination and readback outcome before a later
authorized exact compute Stop. Stopped disks are not the backup. Do not Delete.

Primary question: does C improve accuracy over matched A without reducing macro
recall across seeds? B−A tests crop diversity; C−B tests the extra consistency
term. If B helps and C adds no benefit, retain the simpler interpretation. Do not
claim a win against only the old checkpoint or choose a favorable seed.

The 138 photos are exposed development evidence, not independent confirmation.
No independent-photo cohort is admitted yet. A positive development candidate
still needs separately approved, provenance-checked independent photographs
before a confirmed-superiority claim. No automatic demo model promotion occurs.
