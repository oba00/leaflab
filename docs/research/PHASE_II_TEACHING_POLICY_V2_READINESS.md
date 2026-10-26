# The controller and measurement repairs are verified; the image pilot is not released

17 October 2026 · Source-only v2 milestone

## What is complete

The approved correction package is implemented and passes **91 generated CPU tests**: the 61 existing core/profile checks plus 30 v2 checks. The interaction candidate now genuinely contains the additive reference; probe scoring uses float64 before log-softmax, retains individual losses, and forms quartet contrasts directly. A staged pilot specification is prepared. No GPU, real-image, real-checkpoint or teacher-feature execution occurred in this milestone.

This is source readiness, **not readiness to rent and launch the full training pilot**. The broader crop/flip adapter, complete training queue, chronological assessments, cost-matched continuation and native admission still need implementation. The prior finite profile remains the only native Phase II result, and its unfavorable tiny offline outcome has not been changed.

## What changed and why

| Surface | V2 behavior | Verification |
| --- | --- | --- |
| Controller comparison | A `[1,m,q]`; I `[1,m,q,p]`; cubic A `[1,m,q,mean(x³)]` | Exact zero-pair embedding; 17/25/25 columns; pair identity; cubic additivity |
| Scaling and fitting | Raw per-view features scaled on fitting episodes only; common three-ridge allowance | Assessment cannot change scaling; snapshot/episode leakage rejected; deterministic ties |
| Effective capacity | SVD rank, nullity, threshold and conditional condition number | Binary redundancy and rank-deficient generated designs reported honestly |
| Random control | Seeded uniform selection from the same menu, without fitting outcomes | Deterministic replay and counted menu scoring/draws |
| Probe arithmetic | Cast both branch logits to float64 before log-softmax and probability-mixture NLL | Independent 60-digit decimal reference; a fixture distinguishes early precision from late casting |
| Interaction measurement | Per-photograph `−Lac−Lbd+Lad+Lbc`, then stable reduction | Reference/quartet IDs retained; loss/utility/contrast JSON independently auditable |
| Episode boundary | Original actual-AdamW state isolation and commit routine, versioned precision observer | Success/failure restoration; no pre-commit outcome access through public record/repeat/measurement APIs |
| Failure accounting | Failed fits retain the previous estimator and count attempted work | Injected SVD failure; failed probe/commit; no implicit native retry |

The [source contract](PHASE_II_TEACHING_POLICY_V2_SPEC.md) provides exact formulas and scope. V1 files were not edited. No learned feature extractor, new student loss or unrestricted pairwise network has been added. Fitting a nonlinear utility model does not identify semantic complementarity.

## How verification was performed

Main first ran the original 61 checks, then used generated failing tests before each new implementation surface. The final affected regression is **91 passed in 7.10 seconds**, using Python 3.11.15, NumPy 1.26.4, PyTorch 2.11.0 and pytest 8.4.1 on macOS ARM64. That duration is a local generated-test duration, not native throughput. No dependencies were installed.

The [final test receipt](../../outputs/phase_ii/teaching_policy_v2_20261017/tests.xml) and [complete generated output](../../outputs/phase_ii/teaching_policy_v2_20261017/generated-results.json) are retained. The first combined collection failed because v1/v2 test basenames collided; v2 tests now have their own package namespace. The [failed collection](../../outputs/phase_ii/teaching_policy_v2_20261017/tests.collection-failure.xml) is preserved. A prior passing receipt/output before adding reference/quartet metadata is retained as `pre-provenance`, not substituted for final evidence.

One combined Main source/control self-review also caught an omitted menu-enumeration counter, inherited pre-commit repeat-outcome access, estimator mutation after a failed fit, and missing reference/quartet provenance in exported precision measurements. Each was fixed with a focused failing check and the final regression. No prior native result was rerun or repaired retrospectively.

## What the generated integration actually did

Four fresh tiny linear CPU learners—random, additive, nested and cubic—start with identical registered-state hashes. Each gets three warm-up steps and four observed/committed episodes, with rotating synthetic anchors, two probe items, 16 synthetic candidate-feature vectors, nine candidate sets and two common-random repeats. Features are generated fixtures, **not** Compact/DINO features. The generated command does not implement the prospective 60-epoch pilot's schedule.

| Per trajectory | Random | Additive | Nested | Cubic additive |
| --- | ---: | ---: | ---: | ---: |
| Real updates, including warm-up | 7 | 7 | 7 | 7 |
| Temporary updates / probe calls | 72 / 72 | 72 / 72 | 72 / 72 | 72 / 72 |
| Probe-item evaluations | 144 | 144 | 144 | 144 |
| Candidate-view training observations | 632 | 632 | 632 | 632 |
| Menus / enumerated four-sets | 4 / 7,280 | 4 / 7,280 | 4 / 7,280 | 4 / 7,280 |
| Controller fits, including ridge trials | 0 | 10 | 10 | 10 |
| Policy-set scores, including fitting assessment | 36 | 90 | 90 | 90 |
| Pair products counted during fitting/scoring | 0 | 0 | 1,890 | 0 |

Totals: 16 episodes, 288 temporary updates/probes, 28 real updates, 576 probe-item evaluations and 2,528 candidate-view training observations. All 16 state and RNG restoration checks pass; zero failure events occur in the successful demonstration. Injected failures belong to the tests, not this successful-run count. There are zero teacher observations and zero real assets loaded. Offline assessment adds its own separately reported fitting/scoring counts, not included in the online table.

All online choices, utilities, both repeat loss tables and all contrasts remain in the JSON. The two repeats are identical in these deterministic fixtures; that is not a sampling-noise estimate. The learned policies share their first three committed choices here and differ on the fourth. This is an integration observation, not evidence of useful learning.

### The common-record check does not favor the nested predictor

Identical snapshots across policy names are grouped by state content. The common offline split has five fitting snapshot groups (11 episodes/99 rows) and two assessment groups (five episodes/45 rows). This random grouped check exercises isolation; it is not the prospective chronological assessment or independent generalization evidence.

| Predictor | Assessment MSE | Mean selected utility | Mean menu regret | Design rank / columns |
| --- | ---: | ---: | ---: | ---: |
| Additive | 1.030363521e−9 | 5.086677691e−5 | 1.551036986e−6 | 17 / 17 |
| Nested | 1.149044451e−9 | −9.782691674e−7 | 5.339608307e−5 | 25 / 25 |
| Cubic additive | 2.508977419e−9 | 5.131163415e−5 | 1.106179750e−6 | 23 / 25 |

MSE measures prediction error on recorded scalar utilities; selected utility is reference-minus-selected probe loss; regret is best recorded menu utility minus selected utility. Lower MSE/regret and higher utility are favorable. Here the nested model has worse selection than both additive controls. Cubic has the highest MSE but the lowest menu regret: regression error and lesson choice are not interchangeable. None is a Flowers recognition result. Cubic's 25 columns have rank 23 in this fixture; equal nominal size does not mean equal effective capacity.

## The staged pilot is specified, not implemented

The [pilot protocol](PHASE_II_TEACHING_POLICY_PILOT_PROTOCOL.md) now declares four arms × seeds 17/29/43, a 60-epoch full-backbone recipe with frozen BatchNorm statistics, common multi-scale teaching pools and flips, five-epoch warm-up/cosine decay, 233 scheduled anchor-feedback episodes per trajectory, chronological predictor assessments, a fixed epoch-60 recognition endpoint, precision/replay checks and explicit materiality/recognition hurdles. These are prospective Main engineering choices, not measured optima.

It keeps three separate hurdles: observed non-additivity, useful selection beyond both additive models, and recognition gain beyond competent controls. Thresholds and conditional uncertainty are declared before outcomes. Total-cost comparison gives random-view training useful additional updates within each learned policy's measured budget, capped in advance. A/I/C are equal-update comparisons with reported costs, not falsely labeled exactly cost-matched comparisons. No automatic extension of a failed interaction arm.

The proposal does not make Flowers test fresh again. External-task confirmation, novelty review, a second student family and the larger 200-epoch programme remain separate. A 4090 remains a plausible option from the completed profile; the 18.67-second finite timing is not extrapolated to this pilot or treated as a storage guarantee.

## Source custody, files and reproducibility

The [portable correction-source archive](../../outputs/phase_ii/teaching_policy_v2_20261017/teaching-policy-v2.tar.gz), [inventory](../../outputs/phase_ii/teaching_policy_v2_20261017/INVENTORY.json) and [all-member verification](../../outputs/phase_ii/teaching_policy_v2_20261017/package-verification.json) retain new code/tests, immutable historical dependencies, specifications and generated evidence. The receipt is authoritative for final counts, sizes and SHA256; it verifies every archived member against its recorded bytes. The [JSON-only outcome audit](../../outputs/phase_ii/teaching_policy_v2_20261017/generated-audit.json) recalculates every saved utility and direct contrast without loading a model. The [protected-artifact check](../../outputs/phase_ii/teaching_policy_v2_20261017/protected-artifacts.json) verifies previous core/profile archives and historical reports unchanged.

Implementation location: `/Users/virayatta/.codex/worktrees/leaf-reference-preparation/vlm_vs_specialized_image_classification/experiments/teaching_policy_v2`, with sibling `tests/teaching_policy_v2`. No commit, merge, push or worktree cleanup was performed. The archive includes unchanged older native modules as dependencies/provenance; their presence is not permission to run the old profile instead of implementing the new pilot.

Changed files are the new five-file v2 Python namespace, its README and five test-package files; the new specification, protocol, implementation plan and this readiness report; the source/evidence kit and compact project records. Original Phase I findings, old profile reports, source packages and the tomato demo are preserved.

## Review, attribution and next handoff

Rubric relevance: implementation depth, reproducibility, control validity and critical interpretation—not a grade or contribution-result claim. Credit the Initiator's nested/pair-product and precision corrections; original Compact/DINO/KD and close prior work remain attributed in the [review](PHASE_II_TEACHING_POLICY_REVIEW.md). This is a restricted utility-regression candidate, not a novelty claim.

Main performed the combined review; A/B/C remain on hold. No independent-person acceptance is claimed. Test-first, debugging, verification and report skills guided focused fixes, preservation of failed evidence and separation of generated outcomes from scientific claims. The requested Markdown/source handoff takes precedence over an interactive-report surface.

**Next handoff:** implement and generated-verify the image-training pilot runner against the prepared protocol. Then bind a real resource window, runtime/input admission and custody/Stop controls. No GPU is active for this milestone, no old host was contacted or restarted, and no new rental/run is authorized by this source report. The two source issues are corrected; useful interaction and recognition improvement remain unmeasured.
