# Flowers 102 View-Conditioned Transfer — Source Readiness

**Completed execution update, 16 October:** the fixed study has now run, passed
native and destination checks, and been stopped after verified Mac custody.
Read the [final findings](FLOWERS102_VIEW_TRANSFER_FINDINGS.md),
[methods](FLOWERS102_VIEW_TRANSFER_METHODS.md) and
[class appendix](FLOWERS102_VIEW_TRANSFER_CLASSES.md). The preparation-only
status below is retained history, not a request to launch again.

16 October 2026 · Main Supervisor · Source preparation complete; native study not run.

## Decision

The approved four-condition comparison is implemented, tested and packaged. **It is ready for a fresh, bounded GPU release—not a completed experiment or a promised improvement.** No GPU was started or contacted, no new assets were downloaded, and no real image, pretrained model, checkpoint tensor or feature array was executed on the Mac. The tomato demo and completed studies remain unchanged.

The Initiator's “yes go ahead” approves this design and source preparation. It does not reuse an old instance's authorization, budget or clock. Fresh exact-host execution authority remains necessary before teacher extraction or training.

## What is ready

| Component | Prepared implementation |
|---|---|
| A — ordinary KD | Unchanged successful global T=4, alpha=.25 objective; hard-label coefficient .75 |
| B — view-matched KD | A plus .25 times corresponding teacher/student ten-view KL |
| C — relative-evidence KD | B plus .10 times overview-to-detail relative class-evidence KL |
| D — disrupted correspondence | Same as C; only the relative teacher/detail association is permuted |
| Fixed comparison | Four arms × seeds 17/29/43 = twelve fresh fits; twenty epochs, batch12, 1,700 updates each |
| Student/deployment | Original Compact, existing region logits and ten views; no new head, selector, gate or deployed teacher |
| Data | Pinned official 1,020 training + 1,020 validation images; all 6,149 test images absent |
| New teacher cache | One future extraction of 10,200 aligned **training-only** view outputs, shared by B/C/D |
| Results/audits | Every arm/seed/class, B−A/C−A/C−B/C−D corrections and regressions, selected/last/optimizer/RNG checks, same-host student timing |
| Release/closeout | Inactive exact-host authority template, absolute timeout, once-only output, explicit failure/partial custody and byte-verifiable archive |

The complete equations and fixed coefficients are in the [approved specification](FLOWERS102_VIEW_TRANSFER_SPEC.md). The [sealed run guide](../../outputs/flowers102/view_transfer_20261016/package-v1/code/experiments/flowers102_view_transfer/RUN_GUIDE.md) defines release, audit, preservation and Stop steps.

## How the implementation preserves the comparison

The existing global teacher targets still use the retained DINO center-crop features and selected lambda=1e-6 classifier. They are not replaced by a different teacher input. Four collateral validation feature rows in the retained boundary shard are excluded before global-target arithmetic.

The new teacher views use the original photograph's EXIF-corrected RGB coordinates: whole image plus the existing nine half-width/half-height rectangles, with floor/ceil bounds. Each rectangle is directly resized to square448 for the frozen teacher and square224 for the unchanged student, using bilinear interpolation and ImageNet normalization. There is no second center crop, stochastic augmentation or view search. Input tensor hashes, original-coordinate bounds, IDs, labels and model identities are recorded remotely.

The relative term compares distributions formed from each detail's class logits minus its overview logits. Teachers are detached; both student terms receive gradients. D uses a deterministic per-image/per-epoch SHA-256 nine-cycle, shared across seeds without consuming the student/data-order random streams. G and V remain untouched in D. Every fit starts fresh from the same pinned initialization, rather than continuing whichever historical checkpoint makes the comparison favorable.

The runner records separate supervised, global-KD, view and relative losses. The audit checks their weighted sum without weakening the .75 hard-label coefficient. It also checks identical initialization and training order within each seed, earliest-best validation selection, fixed updates, saved probability fusion and all class/paired metrics. Native execution must independently reconstruct actual teacher targets and read all 24 selected/last checkpoints; a JSON-only audit cannot substitute for that.

## Verification actually performed

**104 tests passed, zero failed**, in the final focused run (84.29 seconds). These cover new generated-fixture checks and existing ordinary-KD/Compact regressions—not a real-data rehearsal.

- Exact G/V/R arithmetic, relative-margin identity, finite extremes, zero-match and shift behavior, teacher detachment and student overview/detail gradients.
- Generated odd-size/EXIF images verify student pixel parity and teacher crop bounds/resize behavior.
- Closed target IDs, deterministic permutations without RNG consumption, fixed twelve-fit queue and terminal failure behavior.
- Complete synthetic result audit and report; deliberate prediction, target, crop, order, loss, timing, checkpoint and scope corruptions are rejected.
- Native entry points refuse Mac execution before opening real inputs; optimizer buffers are checked against the model's parameter shapes.
- Inactive/fresh authority, absolute timeout, closed package inventories, archive readback, non-overwrite and explicit partial preservation.

All 37 packaged Python source files parse. All 16 reused ordinary-KD source files and the three reused teacher core/loader/admission files match their retained packages byte-for-byte. New work is separate; no previous experiment implementation was edited.

During development, expected test-first failures were resolved. One test fixture supplied the wrong host-identity format and was corrected; the launch guard was not relaxed. Combined pytest discovery initially collided on identical module basenames, so the final run used isolated import mode. The source passed before the package was sealed. Full machine-readable evidence: [preparation verification](../../outputs/flowers102/view_transfer_20261016/preparation-verification.json).

This is Main self-review and generated verification, **not independent-person approval**. Existing A/B/C owners remain on hold. No native compatibility, throughput, new accuracy, confidence calibration or novelty claim is made.

## Sealed package and independent byte readback

Package directory: `outputs/flowers102/view_transfer_20261016/package-v1` in the primary project. It contains the required retained data/model bytes, unchanged dependencies, new source, generated tests, fixed recipe and inactive authority template. No acquisition was performed.

| Artifact | Verified identity |
|---|---|
| Package inventory | 2,171 payload files; 449,446,588 raw bytes, excluding inventory.json |
| Inventory SHA-256 | `7945aa584feaf983cba5a07600a844fdc7bf7811eb6aefa068b2099b79174bb3` |
| Transfer archive | 421,722,226 bytes (421.7 MB) |
| Archived payload | 2,172 files / 449,809,375 raw bytes, including package inventory; plus one custody inventory = 2,173 members |
| Archive SHA-256 | `d8bf2cc9b42b34125577f026ebdc83af7868982bcf5bde5005746703a46335f0` |
| Separate readback | Every member count, size and SHA verified; identical receipt |

[Run-package archive](../../outputs/flowers102/view_transfer_20261016/package-v1.tar.gz). The new aligned teacher cache is intentionally **not present**: producing it is part of the future authorized GPU run, not missing local preparation. The template remains inactive.

## What is still required before and during execution

1. Fresh GPU connection and bounded authority for the exact instance, teacher extraction, twelve fits, audits, backup and Stop; retain its original start and absolute deadlines.
2. Native pinned-runtime/CUDA and identity admission, package readback, independently bounded single launch. No automatic restart, retry, model/data download or scientific change.
3. Actual train-only aligned teacher extraction, twelve real fits, native and JSON audits, useful sustained-throughput observations and complete failure accounting.
4. Independently verified Mac custody of all unique results/targets/checkpoints/source/control records; notify exact inventory/destination before one exact Stop and independent provider-state verification. Never Delete.
5. Full price-free findings/methods written after Stop, with all controls and limitations. No test release or demo promotion follows automatically.

If launch fails before a worker is created, Main must document actual terminal/no-child evidence before using the partial-preservation path; never invent a successful wait or relaunch blindly. If an actual worker fails, preserve that failure and completed work rather than replace a seed or tune the design in place.

## Interpretation and academic limits

The earlier ordinary-KD mean 88.4314% is historical evidence, not the expected score of this new A. The fresh matched A is the primary baseline. C must exceed A on mean accuracy and exceed B in all three seeds to meet the declared minimum development floor; C−D is supporting evidence, not a substitute for beating B. Report magnitudes and regressions, not merely win counts. If only B helps, credit ordinary view matching and reject a contribution claim for R.

R adds no teacher information beyond V; perfect per-view matching already implies zero relative loss. Teacher reliability on the new detail crops and direct aspect-ratio warp is unmeasured. Previously disclosed duplicate candidates, unknown physical-subject independence, DINO pretraining/retrieval exposure and repeated validation use remain. There are 1,020 unique validation IDs, not three independent evaluation sets. Passing a development floor would not establish statistical significance, final-test generalization or originality.

**Affected rubric criteria:** controlled experimental design, implementation depth, reproducibility, critical discussion and attribution. Source readiness supports these engineering/methodology surfaces only; it does not establish a measured research contribution, institutional acceptance, authorship or grade. Prior-work attribution remains in the approved specification and completed DINO/KD methods.

**Files changed:** only the new `experiments/flowers102_view_transfer` and `tests/flowers102_view_transfer` in the existing isolated code worktree, this readiness/checkpoint/plan and current project records. The sealed primary-project package includes all needed source/tests. Dirty historical edits are preserved; nothing was merged, committed, pushed or discarded.

**Next handoff:** source-ready package to Main for a fresh separately authorized exact-host release. Human review of future findings and academic submission remains required.
