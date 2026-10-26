# Coverage-aware Compact: ZIP review and proposed next build

**Later15October update:** the supplied v2 repairs were verified and the isolated
source design below is now implemented/generated-tested. See the
[new checkpoint](../../outputs/research_notes/2026-10-15_leaflab_coverage_source_integration.md).
The original review/failures below are preserved history, not current open defects.

15 October 2026. Main-only source/mathematical review; no model or GPU execution.

**Recommendation:** develop the dense coverage-aware candidate as an isolated
experimental module, keeping original full Compact unchanged. The supplied
mathematics is a valid starting point. The package is a research prototype,
not a ready training package or evidence of improved recognition.

## What was verified

The original ZIP and all five members are preserved in
[research intake](../../outputs/research_intake/2026-10-15_finegrained_proposal/).
ZIP: 12,887 bytes; SHA256
`f736a8f17ca7d2d66f3afbd57572eedfc019b89843d3028a5575ef3c31c786c0`.
All member CRCs/sizes and the four payload hashes in its manifest passed.
There were no duplicate names, traversal paths, links or encrypted members.
Five extracted files total 29,633 bytes. The supplied files remain unchanged.

The unmodified NumPy checker ran successfully in a separate reproduction folder.
Its [new output](../../outputs/research_intake/2026-10-15_finegrained_proposal/reproduction/synthetic_math_checks.json)
records 100 randomized arrangements:

| Check | Maximum absolute error |
|---|---:|
| Geometric weight sum equals union area | 3.33e-16 |
| Density–evidence covariance identity | 8.33e-16 |
| Permutation invariance | 4.44e-16 |

The duplicate-region example also reproduces. Crucially, so does the supplied
counterexample: duplicating one of two conflicting, co-located observations
changes corrected pooling from 0 to 1/3. **Universal duplicate invariance is
not established and must not be claimed.** The covariance identity describes
score differences; it does not prove that either prediction is more accurate.

## Concrete corrections before integration

1. **Numerical diagnostic:** on disjoint half-image boxes, scores `[0,-1000]`
   and values `[1,-1]`, ordinary/corrected pooling both return 1, but the
   covariance diagnostic returns NaN. Global exponent scaling underflows the
   low-score region, producing a local 0/0. Implement attention in log space;
   compute the diagnostic with stable local normalization or equivalent
   weighted moments, not an arbitrary epsilon that changes the operator.
2. **Input validation:** `arrangement(np.empty((0,4)))` is accepted and returns
   malformed empty arrays despite its advertised nonempty contract. Explicitly
   reject empty/degenerate inputs and bound support/arrangement sizes.
3. **Actual crop coordinates:** Compact uses floor/ceil pixel crop bounds after
   EXIF orientation. Derive supports from those bounds, not just nominal
   normalized boxes. Cache by actual dimensions, layout and feature-grid shape.
   The rectangles are assigned sampling supports, not exact CNN receptive fields.
4. **Keep learned position in the core experiment.** The pasted proposal makes
   it condition E; ZIP section 8 calls it additional. Follow the stronger
   five-condition design. Otherwise a fixed positional preference could explain
   the alleged geometric benefit.
5. **Do not reinterpret old heads as trained dense heads.** Current Compact
   applies nonlinear detail heads after spatial average pooling. Applying them
   at each spatial location changes the computation. A frozen dense probe can
   inspect that new computation, but is not the original model's recovered
   behavior or a substitute for matched training.

Additional geometry-only checks used generated coordinates, not photographs.
For nine nominal half-width crops with a proposed 7×7 grid per crop, all 441
weights are positive, sum to 1 and have a maximum/minimum ratio of 4. An example
fixed permutation (seed 20261015) changes 310 weight locations while preserving
the multiset. Thus scrambling is a meaningful control on this layout.
Generated 301×227 pixel-rounded bounds give ratio 4.12989 and maximum absolute
weight difference 0.000134379 versus nominal geometry. These are geometry
calculations, not measured CNN feature shapes, inference latency or accuracy.

## Proposed source-only build

Use a separate `experiments/flowers102_coverage/` module. Preserve original
Compact, all existing checkpoints/results, tomato demo and protected test data.

- Keep the same overview plus nine 224-pixel detail crops, MobileNetV3 Small
  backbone family, class labels, loss and final 50:50 probability fusion.
- Retain detail maps before global pooling; assert the actual grid shape.
  Share the same feature/value/attention heads and initial shared parameters
  across the dense conditions. The overview remains globally pooled.
- Compute positive coverage weights from the assigned supports and apply
  `softmax(attention + log(weight))` across spatial descriptors, per class.
- Precompute/cache geometry outside the training step. No new crop selector,
  teacher, retrieval system, loss, extra images or adaptive fusion gate.
- Add generated geometry, extreme-score, gradient, checkpoint and control-
  identity tests. No real feature extraction is part of local source checks.

| Condition | Purpose |
|---|---|
| A: original full Compact | Baseline the candidate must beat |
| B: dense ordinary attention | Isolate access to spatial descriptors |
| C: B + aligned coverage weights | Proposed correction |
| D: B + fixed scrambled weights | Test meaningful geometric alignment |
| E: B + learned positional bias | Test an ordinary positional-prior explanation |

Proposed concrete E: one zero-initialized scalar per spatial slot, shared across
classes, added to attention; disclose its extra parameters. Proposed D: one
fixed seed-20261015 permutation in crop/row/column order, independent of training
seeds, applied to each image's actual weight vector. Assert that it changes the
weights. These are prospective defaults for review, not selected from outcomes.

Keep seeds 17/29/43, original training/validation roles and matched optimization.
Reuse original A only if its initialization/training/selection protocol matches;
otherwise it needs a matched rerun. Never compare extra candidate training only
against an older, less-trained baseline. B–E should start with identical shared
parameter values, not merely rely on equal seed numbers after different RNG calls.
Record extra spatial-head cost; equal view count does not establish equal compute.

Alternative choices considered: crop-level weights are simpler but cannot account
for partial spatial overlap; adaptive branch fusion addresses a different
question and is already well represented in prior work. Dense aggregation with
the controls above is the recommended focused implementation.

## What would justify the contribution

Primary objective: native-layout recognition accuracy above matched full Compact.
To attribute the gain to coverage alignment, C must also improve beyond B, D and
E across the declared seeds. Report paired corrections/harms, per-class outcomes
and compute. If B explains the gain, credit dense features; if E is sufficient,
do not claim a distinctive geometric advantage.

Existing 1,020 validation images are development data, already used for checkpoint
selection and case inspection. The same images across three seeds are not 3,060
independent examples. Keep all 6,149 test outcomes protected; freeze the method,
selection and duplicate policy before final confirmation. Retain known overlap
limitations. Low-shot expansions and Aircraft remain later proposals, not queued
work or automatic acquisitions.

The saved Compact outputs contain branch scores and nine-crop attention, **not
dense spatial maps or dense attention**. A real fixed-feature mechanism screen
therefore needs separately authorized extraction. Exact-copy interventions and
new crop-layout inputs are different experiments; the latter also change visual
context/resampling. Neither lower flip rates nor a synthetic example establishes
an accuracy gain.

## Attribution and novelty boundary

Attention aggregation is established in [Ilse et al., ICML 2018](https://proceedings.mlr.press/v80/ilse18a.html).
Frequent-descriptor dominance was addressed by [Generalized Max Pooling](https://arxiv.org/abs/1406.0312).
Quadrature weights inside attention already appear in [Attention on the Sphere](https://arxiv.org/abs/2505.11157).
The retrieved publisher abstract for [MSAF-Net](https://www.mdpi.com/2076-3417/16/19/9840)
also explicitly describes an image-conditioned fusion gate; its early-access
page is dated 4 October 2026. These primary-source checks support the proposal's
caution about broad novelty claims, not an exhaustive equivalence/prior-art review.

The potential contribution is a demonstrated crop-density limitation, a carefully
attributed treatment, and recognition gains surviving the controls—not invention
of attention, integration weights or a universal invariance theorem.

## Handoff and limits

- **Status:** ZIP intake and Main mathematical/source review complete; production
  implementation, training, real mechanism results and run readiness are pending.
- **Rubric:** technical reasoning, experimental design, reproducibility and honest
  attribution. No grade, publication, firstness or performance guarantee.
- **Self-review:** checked equations against code, reproduced successes and two
  edge failures, reconciled the positional-control conflict and actual crop
  rounding. This is Main's review, not separate-person approval.
- **Files changed:** preserved intake/reproduction files; this review; current
  status, next actions, decisions, contribution and weekly records. No Compact,
  training, demo or checkpoint files changed.
- **Next handoff:** approve the source-only implementation contract above, then
  build/test the isolated module and freeze a bounded run package. GPU execution
  remains a separate decision. The design-review workflow pauses implementation
  at that approval boundary; it does not block the completed ZIP review.
