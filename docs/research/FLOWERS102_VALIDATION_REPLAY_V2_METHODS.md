# Flowers 102 corrected validation replay: methods and execution record

16 October 2026 · Main Supervisor · Package v2, unchanged scientific protocol v1

## 1. Purpose and scope

The task was to execute the already verified minimal evaluator correction across the full validation gate, preserve its evidence and stop the exact fresh GPU instance. It was not a model-development experiment.

The user supplied fresh SSH and accepted the proposed finite setup/replay/backup/Stop scope. The window remained anchored to the original provider start, with a one-hour total ceiling and a twenty-minute preservation reserve. Protected-test release was explicitly excluded. No further routine approval was requested within that scope.

Main performed this execution; existing A/B/C owners stayed on hold. No replacement agents or independent-person review were used.

## 2. Frozen inputs and minimal correction

The [v2 readiness record](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_EVALUATOR_V2_READINESS.md) documents the completed preparation, 47 distinct generated checks and source difference. Those completed tests were not rerun during this execution.

Only the native evaluator, its regression tests and run guide differ from v1. The other 1,072 payload files are byte-identical, including all twelve checkpoint files, original validation references, image copies, model/preprocessing code and numerical contracts.

V2 removes the evaluator-only all-false flag reset. It captures the constructor's exact `{parameter_name: requires_grad}` map, then verifies it after strict loading, after device transfer, before every forward batch and at completion. It does not force all parameters true. The existing `eval()` and `torch.inference_mode()` contexts remain enabled; preserving parameter metadata does not enable gradient recording or training.

| Pinned item | SHA-256 |
|---|---|
| Package-v2 inventory | 00f4b3643140d4633aaa367fa37a567338e7cb822bb9fd85d7dbbc7a758e4c5f |
| Uploaded v2 archive | 764b192647c146ea4fe4e01daf472b6175af82134f8302cf7acfee71e32eeb9a |
| Corrected native evaluator | b4f59baae2632521824a321c69272c059665055e74808bf85c3a160951765a09 |
| Frozen protocol lock | 4a9e60010acb96a4d8eca8dbab2dc57d9c2eefa2de546562d61620833963998a |
| Frozen protocol document | b6fe7dc6e8de7bfd2295e70809b7e4f4a82a9859499cd699e5aa47bac8da1fb1 |

The upload was 139,594,908 bytes. Remote readback verified all 1,075 payload files / 221,545,671 raw bytes and 1,076 archive members including inventory. It admitted 12 checkpoints and 1,020 validation image files, with zero test images/labels.

Original selected epochs in seed-major A/B/C/D order were: seed17=15/20/18/18; seed29=10/20/20/20; seed43=15/19/20/19. The [unchanged protocol lock](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/flowers102/final_evaluation_flag_repair_20261016/package-v2/protocol-lock.json) supplies every byte hash and path. No checkpoint was reselected or substituted.

## 3. Data and inference procedure

The original official split remains 1,020 training, 1,020 validation and 6,149 protected test images. Only validation image bytes were used here. Training metadata is retained for provenance; no training images were loaded for fitting. No protected test manifest, labels or image bytes were released in this execution.

Each validation photograph uses the archived Compact preprocessing: EXIF correction, RGB conversion, one full overview plus nine half-width/half-height detail crops at offsets {0, 0.25, 0.5}², row-major, floor/ceil bounds, each resized directly to 224×224 using bilinear interpolation and ImageNet normalization.

The recognizer has 1,114,194 parameters. Its final output remains:

    p = 0.5 * (softmax(overview_logits) + softmax(detail_logits))

Predictions are the maximum final probability, with the original tie behavior. No calibration, voting, crop search, mixed precision, augmentation or new teacher execution was added.

Inputs are sorted by image ID; batch size12, four loader workers, two torch CPU threads, no shuffle. Float32, deterministic algorithms, TF32 disabled and cuDNN benchmarking disabled were retained. There are 85 batches per checkpoint. Input hashes are checked before preprocessing; strict checkpoint metadata and model-state matching precede inference.

The scientific procedure and existing attribution remain in the [frozen protocol](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_EVALUATION_PROTOCOL.md) and [original view-transfer methods](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VIEW_TRANSFER_METHODS.md).

## 4. Exact host and runtime

| Identity | Observed value |
|---|---|
| Instance | 56263010 |
| GPU | NVIDIA GeForce RTX4090, 24,564 MiB |
| Disk allocation | 50 GB |
| Hostname | 912c71279399 |
| Boot ID | 7e3553bc-6699-4664-a3f4-271c883f0c49 |
| GPU UUID | GPU-b30a4f42-7367-b43f-35fb-bb7561f7f4e6 |
| Provider host / machine | 55116 / 59301 |
| Driver | 595.104.02 |
| Python / CUDA runtime | 3.11.16 / 12.6 |
| PyTorch / torchvision | 2.11.0+cu126 / 0.26.0+cu126 |
| NumPy / SciPy / Pillow | 1.26.4 / 1.17.1 / 12.2.0 |

Read-only SSH/provider identity checks preceded task-root creation. The isolated pinned environment was installed once; dependency checking and one generated CUDA operation passed. The host driver was not changed. The newer driver was recorded, not assumed compatible: the real full gate supplied the evidence.

Remote root: `/workspace/flowers102_final_evaluation_v2_56263010_20261016`.

## 5. Bounded execution and chronology

All times are 16 October UTC. The original clock was never reset.

| Event | Time |
|---|---|
| Original provider start | 15:22:39.839 |
| Sole guarded setup release | 15:35:18.267 |
| Setup complete | 15:38:53.900 |
| Sole outer parity release | 15:39:13.822 |
| Inner worker release | 15:39:16.281 |
| Native gate complete | 15:41:12.844 |
| Supervisor exit0, wait complete | 15:41:14.499 |
| Remote owned-group custody check | 15:41:35.469 |
| Mac byte-custody verification | 15:48:57.702 |
| Pre-Stop record / notification | 15:49:12 |
| Provider Exited/Stopped observed | 15:50:33 |
| Original research cutoff, not reached | 16:02:39.839 |
| Original compute Stop deadline, not reached | 16:22:39.839 |

Setup used a 900-second GNU timeout with INT/KILL10. The outer parity timeout was PID/PGID/SID1737, startticks13283094. Its inner timeout was PID/PGID/SID1741, startticks13283340, with 1,393 seconds to the original research deadline minus safety margin. The sealed launcher used a persistent one-shot package claim and reaped the worker. There was no restart, duplicate release, hidden retry or source patch during execution.

Setup took215.578s. The inner-worker release-to-supervisor-exit interval was118.218s, including evaluation, JSON sealing/comparison and process exit. No live owned process remained before preservation.

## 6. Verification and numerical readback

The remote native gate required complete input/checkpoint coverage, original predicted labels, correct final fusion, unchanged model-state digests and the original per-scalar rule:

    abs(actual - reference) <= 1e-5 + 1e-5 * abs(reference)

Both branch-logit vectors and final probabilities were compared against the **original saved references**, not newly manufactured v2 references. A discrepancy would terminate the gate without retry or test release.

The native gate passed for all twelve checkpoints and wrote a success receipt. Every named map retained148 entries,65 enabled names, across constructor/post-load/post-device/final snapshots; each checkpoint also recorded85 checked forward batches. Counts summarize the result but did not replace map-by-name equality.

After transfer, a separate local JSON-only audit reopened the sealed output files, verified their hashes, coverage, provenance and probability fusion, and repeated the original-reference comparison. It checked native state/map receipts and counted exact versus nonidentical scalar values. It found12,240 matching labels,3,745,440 compared scalars,zero tolerance violations and zero unequal numerical values.

This local audit used no image decoding, tensor deserialization, feature execution or model inference. It is a separate arithmetic readback by Main, not an independent blinded evaluator.

## 7. Observed resources, not a speed benchmark

| Checkpoint | Validation-pass seconds |
|---|---:|
| A17 | 8.222 |
| B17 | 7.866 |
| C17 | 7.727 |
| D17 | 7.545 |
| A29 | 8.018 |
| B29 | 8.626 |
| C29 | 8.515 |
| D29 | 8.888 |
| A43 | 8.615 |
| B43 | 8.761 |
| C43 | 7.522 |
| D43 | 7.478 |

Mean observed pass interval:8.149s; sum:97.782s. Peak PyTorch allocated GPU memory was353,716,224bytes (337.330MiB) for each pass. These intervals include loader iteration and state readback and exclude portions of loading/setup. Allocated tensor memory is not total GPU/system memory. These are operational observations, not deployment latency or a fair cross-version/model throughput comparison.

## 8. Custody, shutdown and retained evidence

Preservation executed once after clean terminal receipts and owned-group absence. It retained69unique payload files/84,070,311bytes. The archive has70members including inventory,84,082,764unpackedbytes and35,457,554compressedbytes.

All unique predictions, source/operator files, claims, authority, state/map/provenance receipts and logs were copied. Duplicate public images, installed runtime and unchanged original checkpoints were excluded because their sealed source copies already remain on the Mac.

Every destination file count, size and SHA-256 matched. The original archive was retained unchanged; later local audit/reports/shutdown evidence are preserved separately in the local closeout supplement.

The Mac-origin instance-scoped API GET returned401 before any mutation. The existing authenticated Safari page independently matched instance56263010/host55116/machine59301. After verified custody and an explicit inventory/destination notification, Main used the exact Stop control once and accepted its Stop warning. A refreshed provider read transitioned from Running/Stopped to **Exited/Stopped**. No Delete, restart, new rental or other-host action occurred. Stopped storage remains retained; future restart is not guaranteed.

Primary evidence:

- [Input/runtime/operator receipts](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016/retained/parity/operator)
- [Sealed prediction inventory](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016/retained/parity/run/predictions/seal.json)
- [Native maps/state/provenance readbacks](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016/retained/parity/run/native-readbacks.json)
- [Worker exit](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016/retained/parity/run/exit.json) and [clean supervisor completion](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016/retained/parity/completion.json)
- [Remote preservation](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016/preservation-readback.json) and [Mac custody](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016/mac-readback.json)
- [Local numerical audit](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016/local-parity-audit.json) and [provider Stop readback](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016/provider-stop-readback.json)
- [Local verification controls](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/flowers102/final_evaluation_v2_56263010_20261016/verify_mac_custody.py) and [execution checkpoint](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/research_notes/2026-10-16_flowers102_final_evaluation_v2_execution.md)

## 9. Limits, self-review and next handoff

The full gate demonstrates reproducibility on this fixed validation set and admitted runtime. It is not held-test confirmation, additional training, a novel algorithm, a universal kernel guarantee or resolution of the C−D mechanism question. The original failed v1 evidence and earlier controlled diagnosis remain intact. No new profiling campaign was run.

Affected rubric criteria: implementation correctness, reproducibility, methodological validity and critical reporting. Main self-review checks complete queue coverage, original references/tolerance, exact named flags, clean exit, byte custody and provider shutdown. Human research/submission review remains necessary; no institutional approval is asserted.

Files changed are the new exact-host control/authority records, preserved execution evidence, local verification scripts, findings/methods and compact status/contribution/weekly records. The sealed scientific package and protocol/lock were not modified.

Next handoff: [findings](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VALIDATION_REPLAY_V2_FINDINGS.md) and the retained evidence for human review. Protected-test release remains separate. No active compute, automatic restart or further experiment is queued.
