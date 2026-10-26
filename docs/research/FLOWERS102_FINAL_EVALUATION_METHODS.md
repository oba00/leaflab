# Flowers 102 final evaluation — methods and execution record

16 October 2026 · Main Supervisor · Attempt 1 on instance 56251240

## Scope and actual outcome

This was an evaluation-only attempt using twelve already-trained Compact checkpoints. **Setup succeeded; all validation forward passes completed; numerical parity failed; the protected test was never released.** No new model was trained. The GPU is now verified stopped, with all unique remote evidence in Mac custody.

Read [findings](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_EVALUATION_FINDINGS.md) for the numerical failure and all-seed outcomes. This record distinguishes executed steps from the unexecuted final-test plan.

## 1. Authorization and safeguards

The Initiator’s “ok” approved the explicit bounded sequence: pinned-runtime setup, validation first, conditional protected-test evaluation only after validation passed, verified Mac preservation, and Stop—not Delete. The resource window was anchored to the original provider start, not to upload or inference time. No retry, new training, tuning, replacement models, new rental, old-host action or demo change was included.

Main alone operated this attempt; A/B/C remained on hold. No independent-person review or approval is fabricated. Source and package hashes protected scientific identity; single-use phase claims prevented accidental duplicate execution. Independent operating-system timeouts bounded setup and worker execution, with interrupt/kill escalation. Identity and process-birth records were checked before process actions; owned live process groups were absent before preservation.

Original provider start: **2026-10-16 13:28:41.756 UTC**. The original research and compute-Stop bounds were 17:08:41.756 and 17:28:41.756 UTC. The actual failure was closed and provider Stop verified by the 13:43 UTC observation, well before either deadline.

## 2. Hardware and pinned runtime actually used

| Property | Observed value |
|---|---|
| Instance / provider host / machine | 56251240 / 102063 / 18166 |
| GPU | NVIDIA RTX 4090, 24,564 MiB |
| RAM / effective CPU cores / allocated disk | 32,071 MiB / 10 / 50 GB |
| Hostname | b51fdff2e4c2 |
| Boot ID | 7176e6e0-7406-497f-9d09-78614b51417d |
| GPU UUID | GPU-d4264995-9dfe-138e-4277-14979ed2a5f3 |
| Driver observed during admission | 550.120 |
| Python / CUDA runtime | 3.11.16 / 12.6 |
| PyTorch / torchvision | 2.11.0+cu126 / 0.26.0+cu126 |
| NumPy / SciPy / Pillow | 1.26.4 / 1.17.1 / 12.2.0 |

A separate run environment was installed once. Runtime versions and a generated CUDA operation were checked. The host driver was not modified. Runtime success is distinct from the later failed real-data parity gate.

Remote execution root:

    /workspace/flowers102_final_evaluation_56251240_20261016

Local operator source: [controls](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/flowers102/final_evaluation_56251240_20261016).

## 3. Frozen inputs and provenance

The [original protocol](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_EVALUATION_PROTOCOL.md) and [protocol lock](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/flowers102/final_evaluation_preparation_20261016/protocol-lock-v1.json) fix the twelve selected checkpoints, conditions, seeds, selected epochs, input recipe, numerical gate, test populations and future scoring rules.

| Identity | SHA256 |
|---|---|
| Protocol v1 | b6fe7dc6e8de7bfd2295e70809b7e4f4a82a9859499cd699e5aa47bac8da1fb1 |
| Lock v1 | 4a9e60010acb96a4d8eca8dbab2dc57d9c2eefa2de546562d61620833963998a |
| Package inventory | 9f90a935b7a8e24dcc73cdff45fd6be3e8500bb6e6a902ab223bf505474d690a |
| Uploaded package archive | 6d9ca57d6b1841f257412054df92b1d1e4af3c8ecccffb23a18b454599859737 |

The single upload contained **1,075 inventoried payloads / 221,541,490 bytes**; its compressed archive was 139,593,967 bytes. All destination payload identities were verified before inference. The twelve selected checkpoint files total 54,996,612 bytes. They are original selected checkpoints, not last checkpoints or newly chosen epochs.

The package included 1,020 validation images and twelve saved validation-output references. It contained **zero protected-test images or test-label rows**. Development metadata was retained for identity/split checks; no training image bytes or teacher cache were required. Neither the original full Flowers image archive, held-test inventory, nor protected MAT files were opened or transferred in this attempt.

Earlier preparation’s 46 generated checks are recorded in [readiness](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_EVALUATION_READINESS.md); they were not rerun here and do not constitute real-data parity acceptance.

## 4. Native validation procedure

The fixed queue was A/B/C/D for seed 17, then 29, then 43. A=ordinary, B=view_matched, C=relative, D=disrupted. Every selected checkpoint underwent byte verification, strict state-dictionary loading, metadata/provenance checks, and verification of the 1,114,194-parameter architecture. The selected epoch for every arm/seed appears in the findings.

The model and preprocessing came from the unchanged archived Compact source:

- MobileNetV3-small visual encoder.
- One complete overview and nine half-width/half-height crops at offsets {0, 0.25, 0.5}², row-major.
- EXIF correction, RGB conversion, fixed floor/ceil crop bounds, bilinear resize to 224×224.
- ImageNet mean/standard-deviation normalization.
- Overview classifier plus class-specific attention-pooled detail classifier.
- Final probability = 0.5 × [softmax(overview logits) + softmax(detail logits)].
- Maximum final probability supplies the predicted class; equal values choose the first zero-based index.

The native worker used float32, inference mode, evaluation mode, disabled gradients, no optimizer, deterministic algorithms, no mixed precision or TF32, and disabled cuDNN benchmarking. Batch size was 12, workers 4, torch CPU threads 2, sorted ascending image IDs, no shuffle or augmentation. Each validation image’s bytes and SHA were checked before decoding. The forward inputs had IDs and image identities, not labels.

For each checkpoint the worker retained all 1,020 rows with image/checkpoint hashes, both 102-class logit vectors, final probabilities and argmax. It also retained before/after model-state digests, selected epoch, checkpoint hash, measured elapsed time and peak GPU allocation. All twelve state digests were unchanged.

After all forward files were complete and sealed, the comparator required exact argmax identity and this scalar rule for all three vectors:

    |actual − saved| <= 0.00001 + 0.00001 × |saved|

The native comparator raised ValueError: “validation numeric parity failed.” A success receipt was not written, so conditional test admission could not proceed.

## 5. Timeline and process ownership

All times are UTC on 16 October 2026; add eight hours for Shanghai.

| Time | Evidence-backed event |
|---|---|
| 13:28:41.756 | Original provider start |
| 13:35:08.754 | Sole bounded setup issued |
| 13:37:10.948 | Setup clean exit 0; runtime/input/package checks complete |
| 13:37:46.408 | Sole parity release |
| 13:37:48.662 | Worker timeout issued |
| 13:39:42.466 | Parity worker failure recorded after complete twelve-file forward seal |
| 13:39:43.554 | Supervisor failure/wait record; worker exit 1 |
| 13:41:23.515 | Mac archive and every extracted payload verified |
| 13:43, minute-resolution observation | Fresh provider UI confirms Exited / intended Stopped |

Setup timeout: PID/PGID/SID 1107, birth ticks 154604788, 900-second independent limit. Parity outer timeout: PID/PGID/SID 1272, birth ticks 154620553. Worker timeout: PID/PGID/SID 1286, birth ticks 154620778. Exact birth records and logs are retained; these historical PID values must not be reused to act on a later process.

Preservation ran once after terminal failure and absence of owned live process groups. There was no restart, reissued parity phase or patched scientific source.

## 6. Observed resources, not a speed comparison

Each row below is the retained elapsed interval for a 1,020-image validation pass, including loader iteration and the worker’s post-pass state readback. It is not a standalone deployment-latency measurement.

| Checkpoint | Observed pass seconds |
|---|---:|
| A17 | 8.700 |
| B17 | 8.041 |
| C17 | 7.926 |
| D17 | 8.208 |
| A29 | 8.250 |
| B29 | 8.036 |
| C29 | 8.581 |
| D29 | 8.563 |
| A43 | 8.493 |
| B43 | 8.029 |
| C43 | 7.814 |
| D43 | 7.961 |

Peak PyTorch allocated GPU bytes were 353,716,224 for each pass (about 337.3 MiB). This is not total device memory consumption, reserved memory, or a complete serving footprint. The interval and allocation are observations of this evaluator only; they do not demonstrate speed or memory superiority over earlier runs on other hosts or code paths.

## 7. Post-Stop diagnostic: JSON only

After verified Stop, [diagnose_parity.py](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/flowers102/final_evaluation_56251240_20261016/diagnose_parity.py) checked the retained seal and prediction hashes, joined validation references by image ID, and compared the three score fields, label choices and state receipts. The further [closeout analysis](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/closeout-analysis.json) reconstructs correct counts, all classes, paired changes and the exact violating coordinates.

No checkpoint was deserialized, no real photograph was decoded, and no image/model/tensor/feature computation ran on the Mac. Local work used JSON arithmetic, source inspection and byte verification only.

The diagnostic found two detail-logit violations, zero probability violations, exact overview-logit agreement, and zero changes to any class prediction. This local analysis does not convert the native failure into a pass.

Source inspection identifies possible execution differences to investigate, not a verified cause. No controlled native experiment was performed to isolate arithmetic, driver/kernel, batch-layout or configuration effects. A recovery decision must address compatibility without exploiting held-test outcomes or quietly weakening the frozen rule.

## 8. Test plan deliberately not executed

The immutable protocol intended a single twelve-checkpoint evaluation on 6,149 official test images, followed by canonical and fixed 6,145/6,111 overlap sensitivities. It fixes mean three-seed macro recall as primary, micro accuracy as secondary, and B−A/C−A/C−B/C−D contrasts. It also fixes 20,000 paired within-class cluster-bootstrap repetitions, PCG64 draws, 98.75% primary-family intervals and 95% descriptive intervals.

**None of those test results or intervals was produced here.** Protected admission, label-blind test inference, test scoring and bootstrap replay were not started. The absence of final-result files means “not run,” not zero accuracy or zero effect. The class appendix is explicitly validation-only.

The test remains outcome-held under the project’s documented history, not guaranteed physically independent or pretraining-free. Existing exact/candidate duplicate and broad-pretraining limitations remain in the original protocol; this attempt did not resolve or alter them.

## 9. Verified preservation and exact Stop

Destination: [Mac archive](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016).

The remote archive contains 68 unique payloads / 83,418,796 bytes, plus its inventory as the 69th member. The compressed archive is 35,447,284 bytes, SHA256:

    8539dea2cc96a394a869691f2fed71c45dd4b5f4b6f4198b3f467b78e690865e

Payload inventory SHA256:

    85d07f4a423dd2492b8e3dd91b0618292f7ee33029e8794d896c506c8a47e4ba

The [Mac readback](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/mac-readback.json) confirms every payload count/size/hash, archive membership and safe extraction. Checkpoint bytes were already preserved locally in the sealed kit; public image/runtime assets were not redundantly archived. A separate supplement inventories local operators, diagnostics, Stop evidence and these reports without rewriting the original remote archive.

Main notified the Initiator of the exact instance, inventory, destination and passed readback before Stop. One confirmed Stop was issued through the existing authenticated provider UI. A fresh page reload and exact-instance expanded details independently showed Current Exited and Intended Stopped. No Delete was used. A read-only local API attempt had returned HTTP401 before any write; no API Stop was issued. No credentials were saved in these artifacts.

The [provider receipt](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/provider-stop-readback.json) records the observed UI outcome and its minute-level timestamp. GPU shutdown did not depend on finishing local prose. No new monitor, restart or recurring follow-up was created for this completed closeout.

## 10. Source map, verification and handoff

The immutable [native evaluator](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/retained/parity/operator/source/experiments/flowers102_final_eval/native.py) owns remote inference and state verification. [contracts.py](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/retained/parity/operator/source/experiments/flowers102_final_eval/contracts.py) defines the unchanged numerical comparison. The sealed source tree also retains launch, workflow, admission, scoring, statistics, package and preservation modules; the last three test-analysis stages were not executed.

Executed-result evidence includes the [seal](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/retained/parity/run/predictions/seal.json), [native readbacks](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/retained/parity/run/native-readbacks.json), [failed worker exit](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/retained/parity/run/exit.json), [preservation readback](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/preservation-readback.json) and local custody/Stop records. Historical attribution is retained in [view-transfer methods](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VIEW_TRANSFER_METHODS.md); ordinary KD and view-matched distillation are not renamed as new algorithms.

Affected rubric criteria: experimental control, implementation depth, reproducibility, integrity and critical discussion. Self-review reconciled all-seed/class counts, every violating coordinate, source identity, failure status and custody; it is not independent-person review, novelty proof or final-test confirmation. No submission, grade or institutional approval is claimed.

Files changed for this attempt were exact-host operator/control files, local analysis and closeout reports, and additive project records. Frozen scientific source/protocol/checkpoints and prior reports remain unchanged. Next handoff is Initiator review of this failed-gate report and any separately authorized compatibility investigation—not automatic retry.
