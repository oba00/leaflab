# LeafLab crop-pair screen — operator guide

Source preparation only. No GPU is running for this screen; no selector is
trained. Keep the old models, results and demo default. The earlier
[score-adjustment diagnostic](LEAFLAB_SCORE_ADJUSTMENT_RUN.md) comes first.

## What this run answers

Can other crop pairs fix the frozen model's errors? Can either simple rule find
them? Does one crop's usefulness change with its partner, under fixed input slots?
The report separates these questions; an oracle is not a usable selector.
Also distinguish a changing strongest rival from non-additive changes against
the same rival disease. This versioned exploratory extension uses saved scores
only and leaves the original primary analysis/candidate protocol unchanged.

- Three retained equal_uniform checkpoints: seeds17/29/43.
- The same138 exposed development photos;119PlantVillage and19PlantSeg. No Fit
  or held-test access, no new split, no training or class-score fitting here.
- Up to6unique crops: original2,1.5×context versions,2separated alternatives.
  Exact deduplication/clipping; all unordered pairs use ascending candidate order.
- Each pair gets the same whole image +2detail views,432image tokens, canonical
  three-answer likelihood scoring and zero class offsets. At most18,630answers.
- Original, fixed wider-context, maximum-separation rules; correction/harms,
  overlap compliance, one/two replacements, slot-controlled rank reversals,
  three-seed consistency, all diseases and sources. No output-score selector.

## Local source checks (no real data execution)

Worktree:
`/Users/virayatta/.codex/worktrees/leaf-reference-preparation/vlm_vs_specialized_image_classification`

Existing Python:
`/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/.worktrees/qwen-paired/.venv/bin/python`

Prepared artifacts are under the main repo's
`outputs/leaf_recognition/crop_screen_20261014/`. The kit contains code, generated
tests and pinned JSON—not images or weights. Extract it to a fresh temporary
directory, then run from that directory with `PYTHONPATH` set to its `src` and
root, using the existing Python:

```sh
python -m pytest -q tests/leaf_crop_screen
python -m experiments.leaf_crop_screen.kit --verify /absolute/path/crop-screen-analysis-v2-kit.tar.gz
```

These commands do not establish native speed or accuracy. Never load real model
or image payloads on the Mac. No dependency installation is needed for source QA.
Use `crop-screen-analysis-v2-kit.tar.gz` for the latest analysis. The earlier
`crop-screen-kit.tar.gz` is retained history, not overwritten or silently reused.

## Fixed comparison details

- Baseline: freshly score the exact original pair with the same checkpoint,
  three-view preprocessing/order, canonical-answer-plus-EOS likelihood and zero
  offsets used for all alternatives. Historical greedy82.85% is a separate
  result, never substituted for this reference. Exact answer-score ties use
  the original label order: Early Blight, Late Blight, Leaf Mold.
- Wider rule: fixed1.5× outward-rounded/clipped boxes; exact deduplication. Map
  back to candidate indices, ascending order; if both collapse to one box,
  fall back to original pair. No extra crop or inference is improvised.
- Separation: squared Euclidean center distance in original pixels (code uses
  four times this value), then lower IoU, then ascending indices for ties.
  It searches all retained pairs, **without** an IoU restriction. The report
  preserves overlap flags; improvement is not attributed solely to separation.
- Slots: a comparison uses (A,X), (B,X), (A,Y), (B,Y) only if A/B stay in one
  detail slot and X/Y in the other throughout. Other orderings are not inferred.
- Primary margin reversals: unchanged strict opposite signs, exact ties excluded.
  Near-zero primary differences remain visible, not declared robust effects.
- `fixed_disease_contrasts_v1`: for each wrong disease k, use `g=s_truth-s_k`,
  `dx=g(A,X)-g(B,X)`, `dy=g(A,Y)-g(B,Y)`, and `I=dx-dy`. Save both deltas and I.
  Additive class-specific evidence implies I=0 even if overall margins reverse.
  Only this extension groups `abs(I)<=1e-6` nats as descriptively near-zero;
  this is not a BF16 noise floor, significance or useful-effect threshold.
  Missing pairs are unavailable, never zero. Same-sign residuals across seeds
  remain descriptive. Raw scores and existing primary counts are unchanged.

## Future authorized GPU run

Do not start a GPU automatically. First obtain fresh resource authority and
verify exact instance55581615/access/host/boot/GPU identity, retained inputs,
price and available time. Its historical paths in the disabled template are
not proof of access. If another resource is needed, revise the resource binding
explicitly; do not silently substitute it or reacquire assets.

1. Complete/audit the existing score diagnostic. Crop entry checks its exact
   parent protocol and successful/reaped exit. No training or repeated diagnostic.
2. Stage/read back this distinct source kit. Fill a new request from the
   disabled template, including `score_diagnostic_output`, actual source-kit
   inventory hash, fresh authority note, host identity and absolute original
   window/Stop/budget fields. The resource validator allows at most1hour research
   plus20minutes custody and≤$5additional; these are prospective caps, not current
   spending approval or a promise the full work will fit. Never reset a shared
   session clock to obtain more time.
3. Linux, existing BF16 80GB-class GPU, pinned existing runtime and assets only.
   From the extracted kit with `PYTHONPATH=/absolute/kit/src:/absolute/kit`:

```sh
python -u -B -m experiments.leaf_crop_screen.release --request /absolute/new-request.json
```

The supervisor claims an exclusive launch marker and owns one independent GNU
timeout process group (INT, then KILL10). It verifies raw inputs, three checkpoints,
three identical saved geometries and source identity before native load. There
is one base load, three checkpoint restores, no optimizer, reset or retries.
Progress includes actual elapsed time and pair/answer counts. If it cannot fit,
preserve partial evidence; do not drop pairs/seeds or silently extend.

## Closeout

```sh
python -m experiments.leaf_crop_screen.release --verify-output /absolute/run
python -m experiments.leaf_crop_screen.custody --output /absolute/run --archive /absolute/closed-crop-run.tar.gz --receipt /absolute/remote-readback.json
```

After copying that bounded archive to approved Mac storage, run byte-only
destination verification:

```sh
python -m experiments.leaf_crop_screen.custody --verify /absolute/mac/closed-crop-run.tar.gz --receipt /absolute/mac/readback.json
```

Verify every member count/size/hash. Native success requires clean exit, all
planned pairs and independent JSON metric recomputation. Failures retain raw
rows/logs/tracebacks; no automatic retry or relabelled completion. If failure
occurred before an output directory existed, preserve its small launch/process/
preflight/exit/log controls separately with a byte inventory. No new snapshots
or weights are produced, so the existing trained-checkpoint custody is unchanged.

Notify the human of exact instance, inventory, destination and verification
before an authorized compute Stop; independently confirm providerStopped.
Do not Destroy, cycle hosts or claim the stopped disk is permanent backup.

## Interpretation

On a caught failure, `partial-coverage.json` records evaluated versus planned
pairs/photos per checkpoint, observed corrections with a known same-pass
original, and each rule's available/missing/original-paired support. It contains
no complete-population accuracy. A forced kill may leave only raw JSONL/progress;
use those for explicitly incomplete accounting, never invent missing values.
If partial accounting itself fails, its separate error is retained without
hiding the original failure. A subset oracle is a lower bound for the full pool:
**do not stop this research direction for lack of opportunity on a partial run.**
Completed alternative corrections show possibility, not generalization.

Both populations were already exposed. Report source and disease support, not
only pooled accuracy. Repeated seeds are not independent photos. A rank reversal
can reflect numerical or model sensitivity; raw margin changes and correctness
effects must be shown. Joint-selector training and untouched confirmation remain
separate, conditional work. No automatic model promotion or demo prediction change.

Main is accountable; generated checks and self-review are not an independent
scientific review. Rubric: methodology, implementation, critical analysis and
reproducibility. [Frozen design](../superpowers/specs/2026-10-14-leaflab-crop-pair-screen-design.md).
