# Flowers 102 parity source diagnosis: evaluator flags differ from parent validation

16 October 2026 · Main Supervisor · Source/JSON-only investigation

**Later evidence:** the separately approved [two-batch native diagnostic](FLOWERS102_PARITY_COMPATIBILITY_FINDINGS.md)
has now reproduced both violations and restored exact outputs by restoring only
the constructor flags. GPU56255665 is stopped and test remains closed. The source-only
statements below describe this earlier investigation, not the later native result;
they are preserved as the pre-execution reasoning record.

## Conclusion

**The proposed parameter-flag mismatch is confirmed in the retained code.** The parent validation path kept the constructor’s partially trainable parameter flags. My final evaluator added `model.requires_grad_(False)` immediately after loading each selected checkpoint.

Both paths used `model.eval()` and `torch.inference_mode()`. The mismatch is therefore in parameter metadata, not a missing inference-mode context or an intentional change to the recognition formula.

This is a concrete execution-path difference to isolate first. **It is not yet a demonstrated explanation of the two numerical violations or a verified fix.** No model was run, checkpoint deserialized, photograph decoded, GPU contacted/restarted, protected test opened, or tolerance changed for this investigation. The failed attempt and its preserved reports remain unchanged.

## 1. Scope and evidence

The Initiator supplied the numerical-reproduction note and requested the parent-versus-evaluator inspection it describes. This investigation used only the archived Python sources, development manifests, saved validation JSON and runtime records, plus official PyTorch v2.11.0 source. It did not infer new native-execution authority.

Eleven selected source/runtime/manifest files were checked against their original custody inventories by count entry, size and SHA256. The [machine-readable comparison](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/flowers102/final_evaluation_compatibility_20261016/source-comparison.json) records their identities, all twelve original/reference comparisons, and both failure batches. A fresh [source/JSON verification receipt](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/flowers102/final_evaluation_compatibility_20261016/source-verification.json) confirms those checks and unchanged original protocol/lock identities; it is not a native compatibility result.

Relevant archived files:

- [Parent model, preprocessing, parameter flags and pooling](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_view_transfer_56207047_20261016/retained/source/experiments/flowers102/model.py:52).
- [Parent view-transfer construction and validation loader](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_view_transfer_56207047_20261016/retained/source/experiments/flowers102_view_transfer/run.py:51).
- [Parent validation function](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_view_transfer_56207047_20261016/retained/source/experiments/flowers102/run.py:186).
- [Failed evaluator restore](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/retained/parity/operator/source/experiments/flowers102_final_eval/native.py:53).
- [Failed evaluator forward loop](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/retained/parity/operator/source/experiments/flowers102_final_eval/native.py:78).

The model/preprocessing source is **byte-identical** between parent and evaluator, SHA256:

    d588159d1336d098ec6e0c39fc58575937cb7c5a82a7e9b6e010ca22607dcad1

## 2. Parameter flags: confirmed source difference

The parent constructs the Compact model, freezes the encoder, then enables encoder blocks 8 onward. Its heads retain the normal trainable flag. Training and validation do not reset that map. The selected state dictionary contains tensor values, while the constructor establishes the flags.

The evaluator calls the same constructor, loads the selected state strictly, and then explicitly resets every parameter flag to false. Loading values does not itself justify that reset: PyTorch preserves the module’s parameter `requires_grad` properties during state loading. [PyTorch v2.11.0 module implementation](https://github.com/pytorch/pytorch/blob/v2.11.0/torch/nn/modules/module.py).

The exhaustive **source-derived rule for existing named parameters** is:

| Name or name family | Parent validation | Failed evaluator |
|---|---|---|
| `encoder.0.<block>.*`, block below 8 | false | false |
| `encoder.0.<block>.*`, block 8 onward | true | false |
| `preview_head.0.weight`, `preview_head.0.bias` | true | false |
| `preview_head.2.weight`, `preview_head.2.bias` | true | false |
| `detail_features.0.weight`, `detail_features.0.bias` | true | false |
| `detail_classifier.weight`, `detail_classifier.bias` | true | false |
| `detail_attention.weight`, `detail_attention.bias` | true | false |

Pooling/flattening modules have no learned parameters. BatchNorm buffers are not parameter flags. All twelve parent result records report 953,474 trainable scalar parameters out of 1,114,194 total, consistent with this constructor rule. The evaluator makes the trainable-flag count zero by source construction.

**Evidence limit:** neither run retained a complete live `named_parameters()` flag dump at the precise validation call. The table is derived from the verified constructor and call path, not a fabricated runtime trace. A future compatibility check should record every exact name, shape and flag before and after loading and device transfer.

Keeping the parent flags does not require training: validation still runs in inference mode without backward or optimizer steps. State-value digests alone do not test flag equivalence.

## 3. The detail slice exists; its historical strides were not recorded

The actual retained model performs:

    encoder(input.flatten(0, 1)).reshape(batch, 10, 576)
    overview = preview_head(x[:, 0])
    features = detail_features(x[:, 1:])
    attention = detail_attention(features).softmax(1)
    region_logits = detail_classifier(features)
    detail = (attention * region_logits).sum(1)

For both failing original batches, batch size is 12. The source therefore specifies pooled features of shape **[12,10,576]**, an overview input **[12,576]**, and a detail input **[12,9,576]**. Detail projection is 576→128; attention and region classifiers are 128→102. There is no explicit contiguous copy between the nine-view slice and its first linear layer.

If the pooled feature tensor is standard contiguous, its strides are [5760,576,1]. The detail slice retains those strides with storage offset 576, so its leading dimensions do not flatten as a view: 5760 differs from 9×576=5184. These stride values are a **conditional layout derivation**, not measured historical values. The actual stride/contiguity and operator trace are missing from both archives.

The overview input is two-dimensional even if its row stride contains gaps. The detail input is three-dimensional. PyTorch v2.11.0’s linear implementation sends biased 2-D inputs through `addmm`, uses a fused flattened path for eligible contiguous higher-dimensional inputs, and otherwise reaches `matmul` unless a force-flatten environment option applies. [Pinned Linear.cpp](https://github.com/pytorch/pytorch/blob/v2.11.0/aten/src/ATen/native/Linear.cpp).

Within `matmul`, `should_fold` examines the smaller operand’s `requires_grad` flag and returns a flattened matrix path when that flag is true and no output argument is supplied. That branch is not guarded by GradMode. Otherwise stride conditions can prevent folding and lead to batched multiplication. This supports a specific hypothesis at the first detail linear layer, conditional on the actual operand flags/layout and dispatch. [Pinned LinearAlgebra.cpp](https://github.com/pytorch/pytorch/blob/v2.11.0/aten/src/ATen/native/LinearAlgebra.cpp).

**Leading hypothesis:** changing the detail projection weight’s flag changes the chosen matrix operation on the sliced three-dimensional input, while the two-dimensional overview keeps its path. Actual operator traces are still needed; the fact that the overview matches does not prove the pooled features themselves match. Mathematically equivalent batched and unbatched operations can differ numerically, as documented by [PyTorch numerical accuracy](https://docs.pytorch.org/docs/2.11/notes/numerical_accuracy.html).

No contiguous conversion, flattening rewrite, driver change or backend sweep was applied.

## 4. The finite comparison

| Check | Verified result | Remaining limit |
|---|---|---|
| Parameter flags | Parent partial map versus evaluator all-false is confirmed by source | Exact live per-name and transposed-operand flags were not logged |
| Evaluation context | Both use eval and inference mode; parent BatchNorm override keeps statistics in eval | Native context assertion still belongs in a future trace |
| Detail layout | Identical source; [batch,10,576] then nine-view slice, no explicit contiguous copy | Historical strides/operator dispatch absent |
| Pooling and fusion | Byte-identical attention, multiplication, sum and 50/50 probability mixture | No saved intermediate trace to identify first divergence |
| Batch construction | All 1,020 ordered IDs and path/size/hash fields match; all twelve reference-file contents match the parent | Rendered input tensors were not logged in this replay |
| Backend | Same recorded Python 3.11.16, torch 2.11.0+cu126, torchvision 0.26.0+cu126, CUDA 12.6, NumPy 1.26.4, SciPy 1.17.1, Pillow 12.2.0 | Different recorded driver and unrecorded inherited environment |

Both launchers explicitly set CUBLAS_WORKSPACE_CONFIG=:4096:8, CPU thread environment values to 2, and their sealed code path. Both workers disable TF32/cuDNN benchmarking and enable deterministic algorithms. This establishes equality of those declared settings, not complete binary/kernel equivalence.

The parent used persistent loader workers and an explicitly seeded loader generator; the evaluator used nonpersistent workers and no explicit generator. Validation shuffle is false in both, and JSON confirms identical actual ordering and batch partition. Fixed preprocessing is byte-identical and contains no random transform. These loader differences are recorded, not asserted to cause or cure the numerical error.

Parent and evaluator methods record driver **580.142 versus 550.120**, respectively. These are historical admission reports; no live driver re-query occurred. Both hosts were RTX 4090s but not the same machine. Neither a version match nor this driver difference establishes the numerical cause. Full inherited values such as TORCH_LINEAR_FLATTEN_3D, effective cuBLAS/cuDNN details and dispatch traces were not archived. [Parent runtime/methods](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VIEW_TRANSFER_METHODS.md:142) · [Failed-attempt methods](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_EVALUATION_METHODS.md:29).

## 5. Exact batches for a later authorized check

The retained parent manifest and the evaluator’s image-input rows match exactly. Their common development-manifest SHA is:

    ec4681eacc89d32de1cb068974afbc20ded26d96ae0376f51e0e7ba51ca569de

The saved original prediction order is also identical for all twelve references.

| Checkpoint / failing image | Original batch (one-based) | Position within batch (zero-based) | Full ordered batch IDs |
|---|---:|---:|---|
| A17 / 2802 | 16 | 10 | 2678, 2694, 2696, 2709, 2720, 2730, 2738, 2745, 2753, 2782, 2802, 2803 |
| A43 / 8179 | 85 | 8 | 8119, 8121, 8133, 8138, 8157, 8173, 8174, 8176, 8179, 8182, 8185, 8187 |

Both batches contain twelve images; even the final batch is full because 1,020 is divisible by 12. Replaying just one image would change the matrix shapes and is not the specified diagnostic.

## 6. Proposed bounded compatibility check — not implemented or run

The first native comparison should use these two selected checkpoints and their original batches on a single freshly authorized host:

1. Run the archived parent validation function with constructor flags retained.
2. Run the failed evaluator path with its all-false flags.
3. Repeat identical invocations to distinguish repeatability from cross-path differences.
4. Capture actual named-parameter flags, eval/inference state, tensor shapes/strides/contiguity and the selected operator path.
5. Compare rendered inputs, pooled crop features, detail projection outputs, attention weights, region logits, pooled detail logits and final probabilities. Capture existing outputs/hooks without substituting mathematically equivalent recomputation. Preserve hashes/comparison summaries for large rendered inputs; keep unique intermediate evidence bounded.
6. Only if evidence supports it, test the evaluator with the parent’s original flag map restored as the single controlled change. Keep eval/inference mode, checkpoint values, images, batch shape, precision and all scientific settings fixed.

The candidate repair is **preserve constructor parameter flags when restoring**, not unfreeze all parameters indiscriminately. It has not been applied to the immutable v1 evaluator or a new package. Instrumentation must itself be checked not to alter ordinary outputs.

| Native observation | Interpretation |
|---|---|
| Parent path matches historical reference and failed evaluator diverges; restoring only flags removes the first divergence | Supports a flag-dependent evaluator defect on that host |
| Parent and evaluator agree with each other but both miss the reference | Wrapper difference alone does not explain historical reproduction |
| Repeated identical path calls differ | Investigate within-host repeatability first |
| Restored flags still fail or divergence precedes the detail head | Do not claim this hypothesis is sufficient; retain trace and stop the bounded check |

Two passing batches would not pass the original gate. After a verified, documented repair, all twelve checkpoints must pass the full 1,020-image replay with the original tolerance before a separately admitted final-test phase. No automatic native retry, stopped-host restart, test release or compatibility amendment is authorized here.

## 7. Current status, integrity and next handoff

The original status remains **validation decisions reproduced; numerical gate failed; test not run**. This investigation strengthens one candidate explanation; it neither invalidates the previous validation gains nor confirms a new scientific result.

GPU 56251240 remains at its last verified Exited/Stopped state; this turn made no provider or SSH request. No image/model/feature/tensor execution occurred locally. No held-test data, prior model checkpoints, saved references, protocol, scientific package or original failure archive were modified.

Files added: this diagnosis, source-comparison JSON, source-verification receipt and research checkpoint. Additive status/next/contribution/weekly records link this finding. Affected rubric criteria: implementation diagnosis, reproducibility, experimental control and transparent limitations. Self-review used complete relevant call paths, primary upstream source and eleven inventory-backed file checks; no independent-person review or experimentally verified causal claim is made. Existing-method attribution remains unchanged.

**Next handoff:** human review of this confirmed source difference, followed—only with a separately scoped approval—by the two-batch native compatibility check. A fresh recovery window and exact host admission must be defined; the stopped attempt’s budget and authority do not renew.
