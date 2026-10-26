# Flowers 102 final test: recognition gains persist; the pairing explanation remains unresolved

17 October 2026 Shanghai · Frozen A/B/C/D checkpoints, seeds 17/29/43

## Executive summary

The final-test evaluation is complete and audited. **Corresponding-view distillation improves ordinary distillation, and the full relative-transfer recipe adds a smaller supported gain beyond view matching. The disrupted control remains too close to establish the intended pairing-specific explanation.**

- Primary mean macro recall is **86.8187% for A**, **91.2143% for B**, **91.6900% for C**, and **91.5136% for D** on all 6,149 official test photographs.
- B−A is **+4.3956 percentage points**. C−A is **+4.8712 points**. Both satisfy the frozen all-seed and adjusted-interval rule.
- The incremental C−B gain is **+0.4756 points**, with a prespecified 98.75% conditional interval **[+0.1001, +0.8439]**. All three seed differences are positive; direction also persists in both fixed overlap sensitivities.
- C−D is **+0.1764 points**, but its adjusted interval **[−0.0692, +0.4194]** includes zero and the all-seed/directional robustness rule fails. This does not prove equivalence, absence of an effect, or that view matching is unnecessary.

All 12 checkpoints produced all **73,788 checkpoint–photograph predictions**. The same-host validation prerequisite, full prediction seal, native state/provenance checks, literal metric audit, deterministic bootstrap replay and Mac byte/JSON readback passed. **Instance 56274021 is verified stopped, not deleted.** No retraining or method revision occurred.

The result supports an incremental recognition-recipe benefit on the outcome-held official test, under the declared conditional analysis. It does **not** establish a novel algorithm, a pairing-specific mechanism, a best possible Flowers recognizer or automatic deployment readiness.

## 1. What the four arms mean

| Arm | Earlier training recipe | What its comparison establishes |
|---|---|---|
| A — ordinary | Ordinary teacher-output distillation | Reference small recognizer |
| B — view_matched | A plus corresponding-view distillation | B−A tests the complete added view-supervision objective |
| C — relative | B plus relative overview-to-detail evidence transfer | C−B tests the incremental relative term; C−A is the total recipe gain |
| D — disrupted | C with teacher/detail pairing disrupted only inside the relative term | C−D tests that particular pairing while matched view supervision remains |

Every arm deploys the same Compact architecture and ten deterministic views, without DINO at inference. The means below summarize three separate models, not a seed ensemble. None of the checkpoints was reselected using test results.

The prior training, mathematical objectives and original attribution are in [view-transfer methods](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VIEW_TRANSFER_METHODS.md). This execution followed the [unchanged final-evaluation protocol](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_EVALUATION_PROTOCOL.md) using evaluator v2.

## 2. Canonical results: every checkpoint

Macro recall averages the 102 class recalls equally and is the primary metric. Overall accuracy weights every photograph equally and is secondary. Test class supports range from 20 to 238, so the two metrics are not interchangeable.

| Arm | Seed | Correct / photographs | Macro recall (%) | Accuracy (%) |
| --- | --- | --- | --- | --- |
| A | 17 | 5,202 / 6,149 | 86.3549 | 84.5991 |
| A | 29 | 5,213 / 6,149 | 87.0147 | 84.7780 |
| A | 43 | 5,234 / 6,149 | 87.0866 | 85.1195 |
| B | 17 | 5,466 / 6,149 | 91.0939 | 88.8925 |
| B | 29 | 5,478 / 6,149 | 91.3520 | 89.0877 |
| B | 43 | 5,470 / 6,149 | 91.1971 | 88.9576 |
| C | 17 | 5,475 / 6,149 | 91.1712 | 89.0389 |
| C | 29 | 5,512 / 6,149 | 91.8503 | 89.6406 |
| C | 43 | 5,510 / 6,149 | 92.0484 | 89.6081 |
| D | 17 | 5,469 / 6,149 | 91.0784 | 88.9413 |
| D | 29 | 5,519 / 6,149 | 91.8671 | 89.7544 |
| D | 43 | 5,500 / 6,149 | 91.5952 | 89.4454 |


### Three-seed summaries

“Seed SD” is the sample standard deviation of these three fitted models, in percentage points. Ranges describe their observed seed values. Arm intervals are conditional 95% descriptive intervals, not multiplicity-adjusted claims or uncertainty over all possible training runs.

| Arm | Mean macro (%) | Seed SD (pp) | Seed macro range (%) | 95% macro interval (%) | Mean accuracy (%) | Seed SD (pp) | Seed accuracy range (%) | 95% accuracy interval (%) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 86.8187 | 0.4033 | 86.3549–87.0866 | [86.0797, 87.5694] | 84.8322 | 0.2644 | 84.5991–85.1195 | [84.1290, 85.5287] |
| B | 91.2143 | 0.1299 | 91.0939–91.3520 | [90.5855, 91.8567] | 88.9792 | 0.0994 | 88.8925–89.0877 | [88.3445, 89.6135] |
| C | 91.6900 | 0.4601 | 91.1712–92.0484 | [91.0937, 92.2994] | 89.4292 | 0.3384 | 89.0389–89.6406 | [88.7975, 90.0634] |
| D | 91.5136 | 0.4006 | 91.0784–91.8671 | [90.9074, 92.1315] | 89.3804 | 0.4105 | 88.9413–89.7544 | [88.7522, 90.0059] |


C has the highest observed mean on both metrics, but no test-driven seed choice or deployment promotion follows from that ranking. D is close; that proximity matters for interpreting the relative mechanism.

## 3. All four primary comparisons

Candidate minus reference; all differences are percentage points. Canonical macro intervals are the prespecified **98.75% individual basic-bootstrap intervals**, adjusted as a four-comparison family. Accuracy intervals are **95% descriptive, unadjusted**.

| Contrast | Mean Δ macro (pp) | Macro interval (pp) | Mean Δ accuracy (pp) | 95% accuracy interval (pp) | Corrections / regressions / net (seed–photo records) |
| --- | --- | --- | --- | --- | --- |
| B-A | +4.3956 | [+3.6805, +5.1030] | +4.1470 | [+3.6828, +4.6168] | 1,182 / 417 / +765 |
| C-A | +4.8712 | [+4.1566, +5.5825] | +4.5970 | [+4.1229, +5.0662] | 1,215 / 367 / +848 |
| C-B | +0.4756 | [+0.1001, +0.8439] | +0.4499 | [+0.1892, +0.7047] | 341 / 258 / +83 |
| C-D | +0.1764 | [-0.0692, +0.4194] | +0.0488 | [-0.1138, +0.2114] | 125 / 116 / +9 |


The correction/regression totals pool three seeds over the same photographs. They are **seed–photograph records**, not 18,447 independent photographs or that many unique corrected cases.

### Every paired seed outcome

| Contrast | Seed | Δ macro (pp) | Δ accuracy (pp) | Corrections | Regressions | Net correct | Changed labels |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B-A | 17 | +4.7389 | +4.2934 | 410 | 146 | +264 | 809 |
| B-A | 29 | +4.3374 | +4.3096 | 387 | 122 | +265 | 758 |
| B-A | 43 | +4.1105 | +3.8380 | 385 | 149 | +236 | 777 |
| C-A | 17 | +4.8162 | +4.4397 | 405 | 132 | +273 | 784 |
| C-A | 29 | +4.8357 | +4.8626 | 409 | 110 | +299 | 740 |
| C-A | 43 | +4.9618 | +4.4885 | 401 | 125 | +276 | 757 |
| C-B | 17 | +0.0773 | +0.1464 | 121 | 112 | +9 | 382 |
| C-B | 29 | +0.4983 | +0.5529 | 93 | 59 | +34 | 258 |
| C-B | 43 | +0.8513 | +0.6505 | 127 | 87 | +40 | 356 |
| C-D | 17 | +0.0928 | +0.0976 | 28 | 22 | +6 | 75 |
| C-D | 29 | -0.0167 | -0.1138 | 11 | 18 | -7 | 48 |
| C-D | 43 | +0.4532 | +0.1626 | 86 | 76 | +10 | 262 |


### Interpretation of each contrast

**B−A:** The view-matched recognizer improves macro recall by 4.3956 points and accuracy by 4.1470 points. It corrects 1,182 records but regresses 417, net +765. The benefit is positive in every seed and passes the primary adjusted interval rule. This is evidence for the complete added view-supervision recipe, not proof that correspondence alone caused every part of the gain.

**C−A:** The full recipe improves macro recall by 4.8712 points and accuracy by 4.5970 points. Corrections/regressions are 1,215/367, net +848. The result is supported under the frozen rule, but this total difference cannot all be credited to the relative term: it also includes the view-matching component.

**C−B:** Adding the relative term improves mean macro recall by 0.4756 points and accuracy by 0.4499 points. It corrects 341 records and introduces 258 regressions, net +83. The primary interval excludes zero and all seed macro differences are positive. This is the narrower, supported incremental recipe result. The gain is modest; no prespecified practically important margin exists, so passing the directional rule does not establish that it is sufficient for every deployment decision.

**C−D:** Correct relative pairing has an observed +0.1764-point macro difference and only +0.0488-point accuracy difference. Corrections/regressions are 125/116, net +9. The primary interval crosses zero and the frozen rule does not support a consistent pairing advantage. Both C and D retain correctly matched view supervision. The result therefore leaves the correspondence-specific explanation unresolved; it does not negate B−A or establish equivalence between C and D.

## 4. Prespecified overlap sensitivities

These are fixed secondary checks computed from the same complete predictions. They were not selected for favorable outcomes. Their 95% intervals are descriptive and unadjusted, not additional confirmatory tests. Every population retains all 102 classes.

The exact subset removes four predetermined overlap/de-duplication IDs. The candidate subset removes all 38 predetermined exact/perceptual-candidate endpoints. A perceptual flag was not relabeled as a confirmed duplicate, and the candidate subset is not certified independent.

### Exact sensitivity — 6,145 photographs

| Arm | Seed | Correct / photographs | Macro recall (%) | Accuracy (%) |
| --- | --- | --- | --- | --- |
| A | 17 | 5,199 / 6,145 | 86.3695 | 84.6054 |
| A | 29 | 5,210 / 6,145 | 87.0273 | 84.7844 |
| A | 43 | 5,231 / 6,145 | 87.0987 | 85.1261 |
| B | 17 | 5,462 / 6,145 | 91.0893 | 88.8853 |
| B | 29 | 5,474 / 6,145 | 91.3471 | 89.0806 |
| B | 43 | 5,466 / 6,145 | 91.1924 | 88.9504 |
| C | 17 | 5,472 / 6,145 | 91.1891 | 89.0480 |
| C | 29 | 5,508 / 6,145 | 91.8463 | 89.6338 |
| C | 43 | 5,506 / 6,145 | 92.0451 | 89.6013 |
| D | 17 | 5,466 / 6,145 | 91.0965 | 88.9504 |
| D | 29 | 5,515 / 6,145 | 91.8630 | 89.7478 |
| D | 43 | 5,496 / 6,145 | 91.5919 | 89.4386 |


| Arm | Mean macro (%) | Seed SD (pp) | Seed macro range (%) | 95% macro interval (%) | Mean accuracy (%) | Seed SD (pp) | Seed accuracy range (%) | 95% accuracy interval (%) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 86.8319 | 0.4020 | 86.3695–87.0987 | [86.0934, 87.5773] | 84.8386 | 0.2646 | 84.6054–85.1261 | [84.1497, 85.5384] |
| B | 91.2096 | 0.1298 | 91.0893–91.3471 | [90.5815, 91.8521] | 88.9721 | 0.0994 | 88.8853–89.0806 | [88.3374, 89.6230] |
| C | 91.6935 | 0.4480 | 91.1891–92.0451 | [91.0943, 92.3052] | 89.4277 | 0.3292 | 89.0480–89.6338 | [88.7985, 90.0624] |
| D | 91.5171 | 0.3887 | 91.0965–91.8630 | [90.9037, 92.1412] | 89.3789 | 0.4020 | 88.9504–89.7478 | [88.7442, 90.0190] |


| Contrast | Mean Δ macro (pp) | Macro interval (pp) | Mean Δ accuracy (pp) | 95% accuracy interval (pp) | Corrections / regressions / net (seed–photo records) |
| --- | --- | --- | --- | --- | --- |
| B-A | +4.3777 | [+3.8313, +4.9236] | +4.1334 | [+3.6669, +4.5945] | 1,179 / 417 / +762 |
| C-A | +4.8616 | [+4.3003, +5.4132] | +4.5891 | [+4.1117, +5.0556] | 1,213 / 367 / +846 |
| C-B | +0.4839 | [+0.1880, +0.7770] | +0.4557 | [+0.1899, +0.7215] | 341 / 257 / +84 |
| C-D | +0.1764 | [-0.0165, +0.3699] | +0.0488 | [-0.1139, +0.2170] | 125 / 116 / +9 |


| Contrast | Seed | Δ macro (pp) | Δ accuracy (pp) | Corrections | Regressions | Net correct | Changed labels |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B-A | 17 | +4.7197 | +4.2799 | 409 | 146 | +263 | 808 |
| B-A | 29 | +4.3198 | +4.2962 | 386 | 122 | +264 | 757 |
| B-A | 43 | +4.0937 | +3.8242 | 384 | 149 | +235 | 776 |
| C-A | 17 | +4.8196 | +4.4426 | 405 | 132 | +273 | 784 |
| C-A | 29 | +4.8189 | +4.8495 | 408 | 110 | +298 | 739 |
| C-A | 43 | +4.9464 | +4.4752 | 400 | 125 | +275 | 756 |
| C-B | 17 | +0.0998 | +0.1627 | 121 | 111 | +10 | 381 |
| C-B | 29 | +0.4992 | +0.5533 | 93 | 59 | +34 | 258 |
| C-B | 43 | +0.8527 | +0.6509 | 127 | 87 | +40 | 356 |
| C-D | 17 | +0.0927 | +0.0976 | 28 | 22 | +6 | 75 |
| C-D | 29 | -0.0167 | -0.1139 | 11 | 18 | -7 | 48 |
| C-D | 43 | +0.4532 | +0.1627 | 86 | 76 | +10 | 262 |


### Candidate sensitivity — 6,111 photographs

| Arm | Seed | Correct / photographs | Macro recall (%) | Accuracy (%) |
| --- | --- | --- | --- | --- |
| A | 17 | 5,170 / 6,111 | 86.4082 | 84.6015 |
| A | 29 | 5,185 / 6,111 | 87.1149 | 84.8470 |
| A | 43 | 5,203 / 6,111 | 87.1044 | 85.1415 |
| B | 17 | 5,432 / 6,111 | 91.1477 | 88.8889 |
| B | 29 | 5,450 / 6,111 | 91.4594 | 89.1834 |
| B | 43 | 5,436 / 6,111 | 91.2483 | 88.9543 |
| C | 17 | 5,441 / 6,111 | 91.2305 | 89.0362 |
| C | 29 | 5,484 / 6,111 | 91.9588 | 89.7398 |
| C | 43 | 5,476 / 6,111 | 92.1082 | 89.6089 |
| D | 17 | 5,435 / 6,111 | 91.1389 | 88.9380 |
| D | 29 | 5,491 / 6,111 | 91.9765 | 89.8544 |
| D | 43 | 5,466 / 6,111 | 91.6276 | 89.4453 |


| Arm | Mean macro (%) | Seed SD (pp) | Seed macro range (%) | 95% macro interval (%) | Mean accuracy (%) | Seed SD (pp) | Seed accuracy range (%) | 95% accuracy interval (%) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 86.8758 | 0.4050 | 86.4082–87.1149 | [86.1386, 87.6198] | 84.8634 | 0.2704 | 84.6015–85.1415 | [84.1652, 85.5561] |
| B | 91.2851 | 0.1591 | 91.1477–91.4594 | [90.6592, 91.9108] | 89.0089 | 0.1547 | 88.8889–89.1834 | [88.3762, 89.6472] |
| C | 91.7658 | 0.4696 | 91.2305–92.1082 | [91.1764, 92.3618] | 89.4616 | 0.3742 | 89.0362–89.7398 | [88.8398, 90.0889] |
| D | 91.5810 | 0.4207 | 91.1389–91.9765 | [90.9836, 92.1860] | 89.4125 | 0.4591 | 88.9380–89.8544 | [88.7853, 90.0398] |


| Contrast | Mean Δ macro (pp) | Macro interval (pp) | Mean Δ accuracy (pp) | 95% accuracy interval (pp) | Corrections / regressions / net (seed–photo records) |
| --- | --- | --- | --- | --- | --- |
| B-A | +4.4093 | [+3.8560, +4.9561] | +4.1455 | [+3.6764, +4.6092] | 1,172 / 412 / +760 |
| C-A | +4.8900 | [+4.3314, +5.4391] | +4.5983 | [+4.1292, +5.0728] | 1,206 / 363 / +843 |
| C-B | +0.4807 | [+0.1789, +0.7761] | +0.4527 | [+0.1855, +0.7146] | 339 / 256 / +83 |
| C-D | +0.1848 | [-0.0113, +0.3746] | +0.0491 | [-0.1145, +0.2127] | 124 / 115 / +9 |


| Contrast | Seed | Δ macro (pp) | Δ accuracy (pp) | Corrections | Regressions | Net correct | Changed labels |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B-A | 17 | +4.7396 | +4.2874 | 406 | 144 | +262 | 803 |
| B-A | 29 | +4.3445 | +4.3364 | 385 | 120 | +265 | 751 |
| B-A | 43 | +4.1439 | +3.8128 | 381 | 148 | +233 | 772 |
| C-A | 17 | +4.8223 | +4.4346 | 402 | 131 | +271 | 780 |
| C-A | 29 | +4.8439 | +4.8928 | 407 | 108 | +299 | 733 |
| C-A | 43 | +5.0038 | +4.4674 | 397 | 124 | +273 | 752 |
| C-B | 17 | +0.0827 | +0.1473 | 120 | 111 | +9 | 379 |
| C-B | 29 | +0.4994 | +0.5564 | 93 | 59 | +34 | 255 |
| C-B | 43 | +0.8599 | +0.6546 | 126 | 86 | +40 | 354 |
| C-D | 17 | +0.0916 | +0.0982 | 28 | 22 | +6 | 75 |
| C-D | 29 | -0.0177 | -0.1145 | 11 | 18 | -7 | 47 |
| C-D | 43 | +0.4806 | +0.1636 | 85 | 75 | +10 | 260 |


B−A, C−A and C−B preserve positive mean and all-seed macro directions in both sensitivities. C−D does not satisfy that directional robustness rule. This is robustness to the **recorded exclusions**, not proof against unknown repeated subjects or pretraining overlap.

## 5. Class-level results and harms

The [complete class appendix](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_TEST_CLASSES.md) publishes all 102 classes, every seed and all four contrasts for each population, including correct counts, recalls, corrections and regressions. There is no favorable-class selection.

The retained [canonical](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/retained/test/run/canonical.json), [exact](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/retained/test/run/exact_sensitivity.json) and [candidate](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/retained/test/run/candidate_sensitivity.json) records also contain all 36 checkpoint–population 102×102 confusion matrices and exact correction, regression and changed-label image IDs. No class-level significance claims or visual label adjudication were added.

A higher aggregate score is not a guarantee of improvement for each photograph or class. In particular, C−B's 258 regressed seed–photograph records remain part of the result, not discarded failures. Net correct counts explain accuracy changes; class-weighted reasoning is required for macro recall.

## 6. What was verified

- Same fresh host, original-start limits, unchanged package/protocol and pinned runtime.
- Twelve selected checkpoint identities and the original validation references; all 12,240 validation labels and 3,745,440 scalar comparisons pass the unchanged tolerance.
- All twelve test forwards, 6,149 images each; 513 batches per checkpoint; exact named parameter flags and unchanged state digests.
- Complete label-blind seal before scoring; every output's provenance, probability fusion and argmax.
- Canonical 6,149, exact 6,145 and candidate 6,111 populations; all seeds/classes/confusion matrices and four paired contrasts.
- Twenty thousand paired class-cluster bootstrap replicates per population, plus deterministic replay and literal count reconstruction.
- Every preserved file's Mac count, size and SHA, and a separate local JSON-only reconstruction of all metrics and paired outcomes.
- Clean process exit and one exact-instance Stop, independently verified at the provider.

This host reproduced **all 3,745,440 compared score scalars exactly**: maximum absolute difference **0**, nonidentical scalars **0**. All 12,240 predicted labels also match the original references. Exact equality is the observed result, not a stricter acceptance threshold or a guarantee for arbitrary runtimes.

The [methods](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_TEST_METHODS.md) contain exact preprocessing, objectives, selection, runtime, statistical assumptions, source map, chronology and custody details. The [complete remote audit](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/retained/test/run/audit.json) and [local audit](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/local-outcome-audit.json) are inspectable evidence. These are Main's verification passes, not independent-person acceptance.

## 7. What the result does and does not settle

The recognition improvement now has final-test evidence beyond the repeatedly used validation set. B delivers the larger step beyond ordinary KD; C adds a smaller supported increment at the same model architecture, view count and inference procedure. No additional deployed teacher, router or crop search is introduced. This establishes no measured latency advantage over DINO or earlier hardware.

The test does not establish the proposed pairing mechanism, algorithmic originality, SOTA performance, field generalization, label correctness or an optimal small-model recipe. Ordinary distillation and corresponding-view supervision remain credited established work. The relative term supplies an additional coupling of information already present in view matching, not demonstrated new teacher information.

Uncertainty is conditional on these selected checkpoints and the recorded class population. The bootstrap handles the two known exact test-only duplicate clusters but not arbitrary training-seed variation, unknown subject dependence or all pretraining exposure. Historical CPU intake had already decoded test photos for integrity checks; no model outcomes were used to select this frozen final protocol. The test is now exposed and cannot be reused as untouched confirmation after outcome-driven revisions.

No minimum practical-effect or equivalence margin was declared. A positive interval is not an automatic promotion rule, and an interval including zero is not proof of equivalence.

## 8. Preservation, shutdown and next handoff

The Mac retains **124 payload files / 598,973,649 bytes**, with every file's count, size and SHA-256 verified at [the preservation destination](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017). The compressed archive is **252,039,073 bytes**, SHA-256 `6eb8428c457ad2704c6a40bd5d3ad1f599c478ffd05a1b67e29bfdb4d94fddcd`; it contains 125 members including the inventory. [Mac custody receipt](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/mac-readback.json) and [local outcome audit](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/local-outcome-audit.json) record complete verification.

The result archive retains all unique predictions, uncertainty distributions, metrics, source and execution evidence. Unchanged original checkpoint/public-input bytes were not duplicated. The original failed v1 evaluation, controlled diagnosis and successful v2 reproduction reports remain intact.

One Stop was confirmed after verified Mac custody. An independently refreshed authenticated provider page showed **instance 56274021, host 102063 / machine 19481, Current Status Exited and Intended Status Stopped at 18:12:48 UTC (02:12:48 Shanghai)**. No Delete or restart was performed.

The honest project conclusion is: **view-conditioned training improves this small recognizer on the final test; the relative recipe has a supported incremental gain over view matching, but correct pairing inside its relative term has not been convincingly separated from the disrupted control.**

Next handoff is human review of these findings, methods and complete class appendix. No new sweep, stronger disruption, retraining, teacher test arm, demo change, automatic checkpoint promotion or submission is authorized by this result.

Rubric impact: experimental results/discussion, technical depth, reproducibility, critical interpretation and writing. Official labels and the frozen split are accepted assumptions; the limitations above remain. Main self-review accounted for all conditions and harms, checked retained evidence and shutdown, and preserved historical failures. Student understanding, authorship and institutional review are still required.

Files changed: the new execution/control/custody records, these three Markdown reports and compact project/status/next/contribution/weekly/registry/navigation records. The sealed scientific package, protocol, learned weights and tomato demo were not changed. The reporting skill guided the evidence-first structure and separation of observation from interpretation; no dashboard or public publication was created.

