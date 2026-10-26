# Flowers 102 two-batch compatibility diagnostic: methods and provenance

16 October 2026 · Main Supervisor · Completed on instance 56255665

## 1. Purpose, authority and exclusions

This diagnostic investigated the two numerical violations in the preserved first final-evaluation attempt. It was not a repeat of the full experiment. The Initiator approved the finite two-batch diagnostic, supplied a fresh SSH endpoint, and then answered “yeah” to the explicitly bounded setup/diagnostic/verified-backup/Stop request. Resource limits are retained in the operational authority record; this research report contains no rental prices.

The scope admitted only the A17 and A43 selected ordinary-distillation checkpoints and their original twelve-image validation batches. It excluded training, new parameter settings, tolerance changes, the full twelve-checkpoint replay, protected-test access, demo changes, new rentals and old-host operations. Main operated this milestone; A/B/C remained on hold.

The [original failed-attempt findings](FLOWERS102_FINAL_EVALUATION_FINDINGS.md), [source-only diagnosis](FLOWERS102_PARITY_SOURCE_DIAGNOSIS.md) and [frozen protocol](FLOWERS102_FINAL_EVALUATION_PROTOCOL.md) remain historical evidence. The present diagnostic does not replace their recorded outcomes.

## 2. Inputs and exact batches

Both selected checkpoints were epoch 15, from the retained ordinary-distillation condition. No reselection was performed.

| Checkpoint | SHA-256 |
|---|---|
| A17 | `4567916acdc75fb71ab650c79a5c12a4d83fd786c342664f59e88c40b548d41e` |
| A43 | `4aa5acd2e21225077395e2d10c2815f106e52a1dcbc4589e2ef9d93ca5b414b4` |

| Checkpoint | Original batch, one-based | Ordered image IDs |
|---|---:|---|
| A17 | 16 | 2678, 2694, 2696, 2709, 2720, 2730, 2738, 2745, 2753, 2782, 2802, 2803 |
| A43 | 85 | 8119, 8121, 8133, 8138, 8157, 8173, 8174, 8176, 8179, 8182, 8185, 8187 |

These are validation rows from the unchanged development manifest. The failing records occupy positions 10 and 8 respectively, zero-based. The full batches were retained because single-image replay would change matrix dimensions. No held-test or training photograph was included in the kit.

The minimal kit contained 53 payload files / 20,674,457 bytes: 24 original image files, two selected checkpoints, the original MobileNet initializer, original source and necessary JSON/provenance. Source/checkpoint/image copies were checked against their existing inventories before and after byte copying. Reference JSON was a recorded subset in original order, not a replacement reference.

Kit archive: 18,875,099 bytes; SHA-256 `2346cebf8dc12a713f75644f87523f32a0fed2784e6b760f67397cfa2655ebe7`. Inventory SHA-256: `f24842e1b8e51ed8eb361a091ea183036fcf2a71b3313fb5f7d563b03e3172c8`.

Mac assembly and all post-run work used only code, JSON and opaque byte storage. Photograph decoding, model execution and tensor deserialization occurred only on the authorized remote host.

## 3. Unchanged recognizer and controlled paths

The archived Compact model constructs ten fixed 224 × 224 views: one overview and nine detail views. Shared encoder outputs are reshaped to `[batch,10,576]`. The overview head consumes the first view; the detail branch consumes the remaining nine. Its projection is 576→128, followed by class-specific attention and 102-class region scores. Attention-weighted region scores form the detail logits. The final prediction uses the original equal mixture of overview and detail class probabilities.

The model/preprocessing source SHA-256 is `d588159d1336d098ec6e0c39fc58575937cb7c5a82a7e9b6e010ca22607dcad1`. The failed evaluator source SHA-256 is `45c5ce8fb1eb0abd6343ad15ab129fc4ffdfd9d65a8edd8bce1a0421cdd18b8a`. Both files were copied unchanged; the diagnostic wrapped their calls at runtime.

### Parent path

Use the archived constructor, strict selected-state load, then archived `experiments.flowers102.run.evaluate_model`. Preserve its original partially enabled parameter flags. Use its `Images` dataset, batch 12, shuffle false, four persistent workers and seed-specific loader generator. This reconstructs the parent evaluation path; it does not invoke the training loop.

### Failed evaluator path

Use archived `experiments.flowers102_final_eval.native.run_forward` and its original restore routine. That routine clears every parameter flag after loading. Its loader and sealed-prediction workflow are preserved. Record its own native checkpoint/state readback.

### Restored evaluator path

Call the same failed evaluator and restore routine, but record the constructor’s per-name flag map and restore that map immediately after original restore. This is the only change relative to the failed evaluator. Do not modify tensor values, contiguous layouts, batches, pooling, precision, environment, tolerance or decoder.

The parent and evaluator loader implementations differ; that difference was not removed. Causal isolation is provided by **failed versus restored evaluator**, which retain the same evaluator loader and differ only in the flag restoration. Their matching parent result supplies the reference check.

Restored execution was conditional: parent within tolerance, failed evaluator outside tolerance, both uninstrumented repetitions exact, and tracing output identical. Those prerequisites passed for each checkpoint.

## 4. Repetitions and instrumentation

For each checkpoint, run parent 1/2/3, failed 1/2/3, then conditionally restored 1/2/3. Runs 1 and 2 have no forward hooks or profiler. Run 3 uses read-only pre/post hooks and a single-cycle CPU operator profiler. Compare run 2 against run 1, and run 3 against run 1. No discarded repetition or hidden native retry occurred.

The instrumented call records exact named-parameter shapes/flags at construction, restore and forward; actual inference/gradient/training state; all-BatchNorm-eval status; tensor shapes, strides, offsets and value hashes; and detail-projection operator names/shapes/parent chains.

Captured boundaries:

1. Rendered `[12,10,3,224,224]` model input, retained as metadata/value hash only.
2. Pooled encoder output `[120,576]`.
3. Detail slice `[12,9,576]`.
4. Detail projection `[12,9,128]`.
5. Overview logits `[12,102]`.
6. Attention `[12,9,102]`.
7. Region logits `[12,9,102]`.
8. Pooled detail logits `[12,102]`.
9. Final probabilities `[12,102]`.

The eight intermediate/output tensors other than the large rendered input were saved natively for each instrumented path. That avoids storing duplicate rendered image tensors while preserving unique intermediate evidence. Hooks capture existing values; they do not replace the projection with a recomputed equivalent. The comparison reports the first non-exact recorded boundary, not every possible internal operation.

The profiler emitted its standard single-cycle event-clearing warning. Each invocation used one cycle, and actual event records were present and audited; the warning is retained in the logs. CPU dispatch identifies `aten::mm` versus `aten::bmm`, not individual GPU kernel internals.

## 5. Runtime and independent guards

| Item | Recorded value |
|---|---|
| Instance / provider host / machine | 56255665 / 566749 / 137510 |
| Hostname | 976a3b4f2205 |
| Boot ID | 6f01bd39-36b3-4018-ba9e-20d26ff61d2e |
| GPU UUID | GPU-c9a171e3-9fc0-78cb-e625-fa20aefff701 |
| Hardware | RTX 4090, 24,564 MiB; 50 GB disk |
| Python | 3.11.16 |
| Torch / torchvision | 2.11.0+cu126 / 0.26.0+cu126 |
| NumPy / SciPy / Pillow | 1.26.4 / 1.17.1 / 12.2.0 |
| CUDA runtime / driver | 12.6 / 570.172.08 |
| cuDNN version API result | 91002 |
| TF32 / cuDNN benchmarking | Disabled / disabled |
| Deterministic algorithms | Enabled |
| CPU thread settings | 2 |
| CUBLAS_WORKSPACE_CONFIG | `:4096:8` |
| TORCH_LINEAR_FLATTEN_3D / NVIDIA_TF32_OVERRIDE | Unset / unset |

Hostname, boot, instance ID, GPU and original deadline were checked before native work. The original provider start was **14:13:13.479913 UTC**; research cutoff **14:53:13.479913 UTC**, absolute Stop **15:13:13.479913 UTC**. These clocks were not reset at release.

Setup ran once under an independent timeout, completing in about 77.27 seconds. Diagnostic release was at 14:26:32.995 UTC; its inner timeout started at 14:26:33.134, with a 300-second INT limit and KILL after 10 seconds, inside a separate 340-second outer limit. Worker results completed at 14:27:08.747; the supervisor reaped its child with exit zero at 14:27:10.649. No heartbeat was needed to enforce those bounds.

Owned process records: setup outer 1428/SID1428/startticks147867873 and child 1432/SID1432/startticks147867888; diagnostic outer 1570/SID1570/startticks147885601 and child 1574/SID1574/startticks147885615. Preservation later verified those owned groups had no live non-zombie processes.

The entire native diagnostic took roughly 36 seconds after worker release, including model construction, repeated loading, rendering, execution, tracing and output writes. Individual invocation times are retained in `postrun-json-audit.json`. These are diagnostic timings with cold-start and instrumentation effects, **not a fair latency or cross-version performance benchmark**.

## 6. Numerical audit and unchanged protocol

The scalar rule remained `abs(actual − reference) ≤ 1e-5 + 1e-5 × abs(reference)`. Array sizes, finite values, record ordering and class decisions were checked before interpretation. Both detail-score failures were reproduced without relaxing that rule. Restored outputs were exact, not merely just inside the threshold.

Remote audit reopened all six native trace files using the installed runtime. It checked 48 tensors against captured shapes, finite-value checks and contiguous-value SHA-256s. Model state digests before/after all 18 forwards matched. Audit made no additional model forward.

After Stop, a separate standard-library-only local checker recomputed output/reference comparisons, repetition equality, flag counts and operator selections from retained JSON; verified all opaque payloads again; checked native-readback receipts, trace byte equality and original protocol/source pins. Two initial checker invocations stopped on incorrect local source-path assumptions; correcting those paths to the original sealed package completed the audit. This changed no evidence and reran no native computation.

Unchanged protocol SHA-256: `b6fe7dc6e8de7bfd2295e70809b7e4f4a82a9859499cd699e5aa47bac8da1fb1`.

Unchanged protocol-lock SHA-256: `4a9e60010acb96a4d8eca8dbab2dc57d9c2eefa2de546562d61620833963998a`.

Nine generated control tests passed before native release, after observed test-first failures. They cover identity/deadline/scope, exact batches, comparison validity, conditional restored-path admission, Mac native-execution rejection and absence of forward hooks in ordinary passes. They do not substitute for native evidence or independent-person review.

## 7. Source rationale and attribution

PyTorch’s pinned linear code distinguishes matrix input layouts and can route higher-dimensional inputs to `matmul`. Its matrix code can fold a higher-dimensional operand based on the other operand’s gradient flag or layout. The observed noncontiguous slice and weight metadata explain why these two paths dispatched differently in this runtime. [Linear.cpp v2.11.0](https://github.com/pytorch/pytorch/blob/v2.11.0/aten/src/ATen/native/Linear.cpp) · [LinearAlgebra.cpp v2.11.0](https://github.com/pytorch/pytorch/blob/v2.11.0/aten/src/ATen/native/LinearAlgebra.cpp).

PyTorch explicitly distinguishes mathematical equivalence from bitwise equality in floating-point batched calculations. This diagnostic checks a specific application of that issue; it is not a newly invented numerical algorithm. [Numerical accuracy documentation](https://docs.pytorch.org/docs/2.11/notes/numerical_accuracy.html).

## 8. Custody, Stop and evidence locations

Remote root: `/workspace/flowers102_compatibility_56255665_20261016`.

Local controls: [compatibility control directory](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/flowers102/compatibility_56255665_20261016).

Off-instance custody for this task: [Mac preservation directory](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_compatibility_56255665_20261016). This is a verified local archive, not a claim of cloud redundancy or guaranteed future access to the stopped disk.

The preserved 230 payloads total 10,481,901 bytes. Archive SHA-256 is `d112757cc4802932dc7675b4ad5cdd027f0cd94a97af3927badd189d982efe54`; inventory SHA-256 is `c2660d6ee5869798b8919bcd2533bfb61d50bc4667e96317e8b9a4728ac48fe9`. Every payload size/hash and archive membership passed Mac readback before Stop. Duplicate public inputs, runtime and already-preserved checkpoints were excluded from the return transfer.

Main notified the Initiator of the exact instance, inventory, destination and passed readback. Mac-side API inspection was refused with HTTP 401; no API Stop was attempted. The authenticated provider UI issued one Stop and its confirmation. A fresh provider page subsequently showed instance 56255665, host566749/machine137510, Current Exited and Intended Stopped at 14:31:40 UTC. No Delete, Start or restart was issued. Reports and the local-only supplemental inventory were completed after verified Stop.

Key retained files, relative to the preservation directory:

- `mac-readback.json`, `preservation-readback.json`, `retained/inventory.json`.
- `retained/results/summary.json`, `comparison-17.json`, `comparison-43.json`.
- `retained/results/{parent,failed,restored}-{17,43}-{1,2,3}/`: predictions, flags, timings and state receipts.
- The six `*-3/` folders additionally contain `tensor-metadata.json`, `detail-operator-events.json`, and opaque `intermediates.pt` files.
- `retained/operator/audit.json`, `preserve-claim.json`, both supervisor exit records and logs.
- `retained/operator/diagnostic.py` and other executed controls; `retained/kit-evidence/code/` contains the unchanged scientific sources.
- `local-closeout/` retains local-only build/tests/verification/Stop/report evidence with a separate byte inventory.

## 9. Review and next handoff

Affected rubric criteria: implementation quality, controlled experimental reasoning, reproducibility, verification, critical discussion and academic integrity. Main self-review checked scope, original references, two independent repetitions, instrumentation equivalence, state invariance, trace evidence, custody and shutdown. No separate person/team performed independent review; no novelty or institution-level approval is asserted.

Files changed are confined to the diagnostic controls/evidence, these two Markdown reports, plan completion and compact project records. Original model/evaluator/protocol/result archives are unchanged. Assumptions and limits are explicit: two selected development batches, one current runtime, ATen-level traces, no test evaluation and no general hardware guarantee.

Next handoff is human review of the [findings](FLOWERS102_PARITY_COMPATIBILITY_FINDINGS.md), then a separately scoped minimal evaluator-package correction and full validation gate. The diagnostic success itself neither authorizes that execution nor opens the protected test set.
