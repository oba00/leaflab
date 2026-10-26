# Frozen Compact evaluation: engineering handoff

15 October 2026. **Source package finished; fresh E1 data not admitted. Do not
start the GPU yet.** The evidence collector, one-shot native runner, release
guard and backup path are implemented/generated-tested. No real inference,
training, GPU action or demo change has occurred.

[Package directory](../../outputs/leaf_frozen_eval/preparation_20261015/README.md) ·
[Concrete data blocker](../../outputs/research_notes/2026-10-15_leaflab_fresh_evaluation_readiness.md).

## What is ready

- Compact: capture its actual ten input renderings, tensor identity, overview/
  detail/fused probabilities and prediction around one unchanged original call.
- Qwen A43: restore the retained continuation checkpoint for inference without
  changing its training provenance; capture actual three-view inputs, encoded
  tensor identities, generated tokens/text and original parser outcome.
- Both: record runtime and observed source-file identities; persist exclusive
  per-photo packets with every payload count/size/hash checked on readback.
- Analysis: accuracy, macro/per-class recall, source/disease confusion, false
  Early-blight predictions, all eight branch-correctness patterns, paired
  Compact/Qwen outcomes and the specified group-bootstrap intervals.
- Admission: reject exposed/overlapping identities, missing source–disease
  coverage, unpinned preparation, ambiguous grouping and C1 confirmation access.
  A valid metadata declaration is not independent proof of its factual claims.

The frozen Compact model does not return its internal attention tensor. The
collector explicitly records `not_exposed`; it does not recompute attention or
call it saliency. Existing model/renderer/default app source is unchanged.

## Implementation and commands

The additive package and tests are in the existing worktree:

`/Users/virayatta/.codex/worktrees/leaf-reference-preparation/vlm_vs_specialized_image_classification/experiments/leaf_frozen_eval/`

Its modules are `protocol`, `preparation`, `collect`, `qwen`, `store`, `analysis`,
`run`, `native`, `release`, `kit` and `custody`. The standalone source archive
includes their actual local import closure and the original Compact provenance
dependencies: 106 payload files / 996,050 raw bytes; 265,106 compressed bytes.
SHA256 `9aa149d52514662014e574fafed34fa843605a304b9a3a5e61342bcfb837fe2e`.
Every archive member passed readback; eight isolated imports and compilation of
all 103 Python files succeeded without constructing models. This does not prove
native compatibility. The archive is explicitly `execution_released=false`.

From that worktree, use the existing Python and both source roots:

```sh
export PYTHONPATH=/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/src:/Users/virayatta/.codex/worktrees/leaf-reference-preparation/vlm_vs_specialized_image_classification:/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification
/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/.worktrees/qwen-paired/.venv/bin/python -m experiments.leaf_frozen_eval.run --help
```

The metadata/audit CLI operations are `admit --manifest PATH --history PATH` (metadata
validation) and `audit --run DIRECTORY` (saved evidence readback/recomputation).
Neither starts inference. `evaluate_generated` rejects real cohorts; its fixture
decoder is not the real-image execution path. Collectors operate on exclusively
owned already-loaded evaluation objects, never a live app/shared model.

`collect_compact(model, metadata, image)` and `collect_qwen(recognizer, image)`
return packets; `write_packet(directory, packet)` publishes them once and
`read_packet(directory)` validates them. The new native integrator authenticates
the sealed source, cohort/history/admission, actual preparation and retained
checkpoint assets before inference. It constructs each frozen model once and
evaluates every manifest photo once per model, joining labels afterward. The
collector's observed files are not a replacement for the full release inventory.

## Inactive native run route

Only after actual E1 admission and fresh human resource authority, on Linux:

1. Read back/extract the source archive and retain its inventory SHA256
   `8df86c6b7acf2ac5eb6d56b99d969b0dd538114141fd56fa89de316189624e31`.
2. Stage the five small retained files following `retained-assets.json` in the
   package directory: 7,690,253 bytes, all checked as bytes on this Mac. Keep the
   four Compact paths; restore only the named A43 archive member as `a43.pt`.
   No checkpoint was loaded locally. The 14 public Qwen base files remain a
   separate pinned offline snapshot; they are not duplicated in this package.
3. Admit the data root containing `manifest.json`, `history.json`,
   `admission.json`, `population-evidence.json`, `history-evidence.json`,
   `preparation-mapping.json` and the referenced originals/prepared JPEGs.
   Mapping is an ordered list of `{image_id, receipt}` from `prepare_bytes` under
   the pinned runtime; its raw bytes use `protocol.json_bytes`. The native
   preflight regenerates and verifies it. An `admitted` string is not proof.
4. Check actual Python3.11.15, torch2.9.1+cu128, torchvision0.24.1+cu128,
   transformers5.19.0, Pillow12.2.0, numpy1.26.4 and CUDA BF16 compatibility.
   Compact remains CPU FP32/two threads; Qwen keeps the retained BF16/FP32-patch
   path, four threads, TF32 off. No fallback, quantization or model substitution.
5. Fill a **new** `request-template.json`: actual container/host/boot/GPU identity,
   raw metadata pins, absolute paths, original resource clock, finite approved
   spending/window and at least 20 minutes for preservation. The supplied
   template has `execute=false` and no authority; do not reuse old GPU windows.

The future, separately authorized commands are:

```sh
# KIT and REQUEST are the actual admitted Linux paths, not values supplied here.
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$KIT/src:$KIT" python -B -m experiments.leaf_frozen_eval.release --request "$REQUEST"
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$KIT/src:$KIT" python -B -m experiments.leaf_frozen_eval.run audit --run "$RUN"
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$KIT/src:$KIT" python -B -m experiments.leaf_frozen_eval.custody preserve --run "$RUN" --inputs "$DATA" --kit "$KIT" --assets "$ASSETS" --output "$ARCHIVE"
```

The launcher owns one process group under an independent absolute-deadline GNU
timeout. It records actual process identity and success/failure, cannot reuse
its launch marker, and never retries. Preflight failure logs are preservable
even before the output directory exists. Incomplete results remain incomplete.
No launcher starts/stops a provider instance or downloads assets.

Use narrow input/asset directories: the five retained assets, not public base
weights. The conservative prospective backup bound and actual archive are
limited to 1GiB; this is a guard, not an actual inventory or fresh storage approval.
Copy only inventoried unique inputs/results/source/control files after the run;
on Mac, run the byte-only `custody verify --archive PATH` and verify every count,
size and hash. Notify exact inventory/destination/readback before the separately
authorized single compute Stop. Retain failures and check reaping/provider state.

## Preprocessing gap resolved in source

The archived `tomato_study.data.prepare_cohort` and `partial_annotations.letterbox`
match their retained kit manifest. The photo path is EXIF orientation → RGB →
Lanczos resize into a centered black 448×448 canvas → JPEG quality95/subsampling0.
The new photo-only helper matches the archived producer byte-for-byte across
eight generated EXIF cases under the current Pillow/JPEG runtime. This is not
a replay of real historical inputs or proof of cross-runtime JPEG equivalence;
future actual preparation must retain runtime versions, geometry and byte pins.

## What remains before execution

1. Admit a finite fresh E1 population: lawful sources, labels, source/class/group
   support, sampling/precision rationale, exposure/duplicate checks and prepared
   input receipts. Do not use the old138 as fresh evidence or open C1.
2. Bind actual admitted metadata/preparation and the five retained assets to the
   sealed source package. Native compatibility remains unmeasured; no automatic retries.
3. Obtain explicit current resource authority, then run/audit/preserve. No GPU
   needs to sit idle while the preceding items are unfinished.

Verification:108 generated/affected tests passed in4.33s for this package.
Main self-review only,
not independent reviewer approval. Test fixtures are not accuracy results.
This implements the [approved specification](../superpowers/specs/2026-10-15-leaflab-frozen-evaluation-design.md)
without selecting a new recognition method or promoting a model.
