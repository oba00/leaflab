# Flowers 102 final evaluation — protocol v1

16 October 2026 · Main Supervisor · Protocol ID: leaflab_flowers102_final_eval_v1

**Status: prepared for human review; execution locked.** The Initiator's “yes go ahead” authorizes preparing this protocol after the analytical review. It does not authorize test inference, a GPU start, new training, acquisition or deployment. The rules below are the fixed v1 handoff proposed by Main. They are recorded before any Flowers test prediction has been produced for these models; human review and a separately admitted evaluation package precede execution.

## 1. Decision and scope

Evaluate the **existing twelve selected Compact checkpoints**, A/B/C/D × seeds 17/29/43, once on the official test population. Do not train again, refit with train+validation, search coefficients, replace seeds, reselect epochs or ensemble their predictions.

The question is whether the measured validation improvements persist on outcome-held test photographs under a frozen inference procedure:

| Contrast | Question | Interpretation boundary |
|---|---|---|
| B−A | Does corresponding-view supervision improve the ordinary-KD student? | Tests the complete added V objective, not correspondence in isolation from all auxiliary supervision. |
| C−A | What is the total improvement of the relative candidate over ordinary KD? | Do not credit the whole difference to R. |
| C−B | Does adding R improve on ordinary view matching? | Incremental recipe benefit, not proof of new information or novelty. |
| C−D | Does correct pairing inside R improve on disrupted pairing? | Both arms retain correctly matched V; not a test of removing all correspondence. |

All four contrasts are mandatory. All four form the single primary macro-recall comparison family; no comparison is promoted or removed after seeing test results.

**Alternative designs considered:** a B/C-only evaluation is smaller but drops the ordinary baseline and decisive mechanism control; a train+validation refit would use more labels but changes the trained systems and requires a new study. This protocol instead preserves the original A/B/C/D checkpoints so it answers the current question directly.

The historical DINO recognizer remains a high-accuracy **validation reference**, not a fifth arm or a claimed test result. No DINO encoder, teacher-target cache or teacher fitting is required for this evaluation. A future teacher test comparison needs its own explicit scope amendment before results; it is not silently added here.

## 2. What is already established

The completed [view-transfer findings](FLOWERS102_VIEW_TRANSFER_FINDINGS.md) report A/B/C/D mean validation accuracy 88.4314/92.2222/92.9739/92.9085%. All twelve fits finished twenty epochs, with selection by earliest maximum validation accuracy. The same 1,020 validation photographs were repeatedly exposed; these are not independent confirmation.

The [methods](FLOWERS102_VIEW_TRANSFER_METHODS.md) preserve training, preprocessing, source, checkpoint and custody details. Ordinary KD and view matching retain their existing-work attribution.

The supplied relative-control analysis is consistent with the implementation: at identical detached teacher/student logits and equal view weights, the R and Rπ direct overview-logit gradients agree. Detail gradients and the shared-encoder update need not agree. This elementary identity does not explain the observed C/D near-tie, prove equivalence, or establish novelty. No real teacher-cache analysis is added to this final-evaluation scope.

## 3. Exact checkpoint freeze

The machine-readable [protocol lock](../../outputs/flowers102/final_evaluation_preparation_20261016/protocol-lock-v1.json) lists every full path, size, SHA256, arm, seed and original selected epoch. Each selected file is **4,583,051 bytes**; twelve files total **54,996,612 bytes**.

All twelve byte hashes and actual file sizes were checked during this preparation against both the completed summary and original custody inventory. No checkpoint was deserialized or executed locally.

Paths are relative to the project root:

    outputs/preservation/flowers102_view_transfer_56207047_20261016/retained/run/<condition>-<seed>/selected.pt

A=ordinary, B=view_matched, C=relative, D=disrupted.

| Arm | Seed | Original selected epoch | Selected checkpoint SHA256 |
|---|---:|---:|---|
| A | 17 | 15 | 4567916acdc75fb71ab650c79a5c12a4d83fd786c342664f59e88c40b548d41e |
| B | 17 | 20 | b61d25a51d2f803040626f876c0a39963330d623939f2016fb82bc7a7fde5cfd |
| C | 17 | 18 | 1e1d71b1b6e14e75ce9a741a87fda7bca489b125cfa417a1182b5478a7036d3a |
| D | 17 | 18 | 203476465d85d3bbe8d82fc868837fb0c67360f3b556cc48e061a80f38a3c1b8 |
| A | 29 | 10 | ac1e0cd9b3fb7ba1e02abe48f9bd5dca340f786d0175ff4756377cd7c610ecad |
| B | 29 | 20 | 1735f91e61638d19737a00965bc1979cd7424afb1259f2e926c8af61eff1f5f8 |
| C | 29 | 20 | d9b2f79db30011b277a449eb6046f9deaa8ad7d051ad7a534c19d00bc7a0fa5a |
| D | 29 | 20 | d35b62ffa6f336f95ed36648ea2d80f7c0fef527228427973a8ad5d71c6661d2 |
| A | 43 | 15 | 4aa5acd2e21225077395e2d10c2815f106e52a1dcbc4589e2ef9d93ca5b414b4 |
| B | 43 | 19 | 6192f9a580bfe533c9ce089f579cc4dc1c127f3c0f723991a96318ff9ccb9f07 |
| C | 43 | 20 | 89c6a6b9ffb34abc46ce8304233302db3174cf1ca978226fe51e051e45e51b6f |
| D | 43 | 19 | e82ea7ed830ebb8d0929bccc2c9d48681833d05d4463cff0f30e017d90fb6354 |

These are **selected.pt**, never last.pt or an earlier historical run's matching name. Last checkpoints and optimizer/RNG records remain preserved but are not evaluation candidates. Test accuracy cannot select one “best seed”; report all seeds and the arithmetic mean. The mean is a summary of three separate recognizers, not a deployed voting ensemble.

Native loading must use strict state-dictionary matching and verify the checkpoint metadata, task, condition, seed, epoch, architecture and byte identity. Missing or mismatched files stop admission; there is no substitution.

## 4. Data identity, exposure and access separation

Use the original Oxford Flowers 102 split: 1,020 train, 1,020 validation, **6,149 test**, 102 zero-based labels. Do not alter labels or the official partition.

The existing preparation record pins these original assets:

| Asset | Bytes | SHA256 recorded at original intake |
|---|---:|---|
| 102flowers.tgz | 344,862,509 | 2d01ecc807db462958cfe3d92f57a8c252b4abd240eb955770201e45f783b246 |
| imagelabels.mat | 502 | 4903e94206bac23bf772aadf06451916df56b58fc483a62db32a97b82656651d |
| setid.mat | 14,989 | 46b8678f91fd95d3c8f4feab80d271a6c834a1dd896fe29fd3e6ad9ce5c8dccd |

These are retained intake identities, not a claim that the original archive was downloaded or reverified in this turn. The train/validation manifest hash is ec4681eacc89d32de1cb068974afbc20ded26d96ae0376f51e0e7ba51ca569de.

The held-test inventory exists at outputs/datasets/flowers102_official_20261015/held-test.json. **It was not opened in this preparation.** No test labels, pixels, model outputs or visual cases were inspected. Only the already-exposed CPU-audit/duplicate metadata and development manifest were used to specify membership rules. The existing duplicate ledger hash is 28f9cff20e9cedaf98bb1f85fa348fcad71e537c8f65dd19de7c3a10b1ab3aa5.

Before a later authorized run, the admission step must bind all 6,149 IDs, image byte hashes/sizes and official labels to the original intake, record the exact test-manifest hash, and verify zero ID overlap with development. This is a **future release prerequisite**, not completed data admission today.

Create separate image-input and label-scoring manifests. The forward path receives IDs, bytes and hashes, not labels. Labels enter the scorer only after all twelve prediction files are sealed and coverage-checked. This is procedural outcome isolation, not a claim of an independent blinded human custodian.

Historical CPU intake decoded all 8,189 images for integrity/signature checks. Thus “outcome-held official test” is accurate; “never accessed photographs,” “guaranteed physically independent samples” and “known pretraining-free test” are not. Broad DINO/ImageNet pretraining exposure, repeated development selection and unknown photographic subjects remain limitations.

## 5. Frozen overlap policy

The original [CPU preparation record](../../outputs/research_notes/2026-10-15_leaflab_flowers102_preparation.md) documented four exact same-byte/same-class pairs and twenty-two unadjudicated perceptual candidates. No new duplicate search, threshold tuning, visual adjudication, relabeling or selective deletion is authorized here.

Compute all three populations from the **same complete prediction files**, with identical rules for every arm and seed:

| Population | Images | Fixed rule | Role |
|---|---:|---|---|
| Canonical | 6,149 | All official test IDs | Primary benchmark; disclose known overlap. |
| Exact sensitivity | 6,145 | Exclude 7309, 8067, 7328, 7886 | Secondary overlap/de-duplication sensitivity. |
| Candidate sensitivity | 6,111 | Exact exclusions plus all 34 test endpoints of the frozen near-candidate edges | Conservative secondary sensitivity; not a newly certified clean dataset. |

Exact exclusions are predetermined without model outcomes:

- 7309 duplicates training image 7307.
- 8067 duplicates validation image 8077, which influenced checkpoint/model selection.
- Within test-only pair 7323/7328, retain lower ID 7323.
- Within test-only pair 7885/7886, retain lower ID 7885.

The candidate policy excludes **both test endpoints** of every flagged test/test candidate, including cross-label candidates. For train/test or validation/test candidates, exclude the test endpoint. It makes no claim that a flag is a true duplicate. Removing all incident test endpoints also removes every test member of a connected chain containing such an edge; no favorable representative is selected from a near-candidate cluster.

The final candidate exclusions are:

    842, 926, 1186, 1757, 1774, 1827, 1844, 1858, 1862, 1867, 1870, 1887, 1889, 1906, 1933, 1941, 1959, 2009, 2056, 2135, 2154, 2570, 2575, 3285, 3293, 3311, 3351, 5125, 5128, 6539, 7040, 7303, 7304, 7309, 7328, 7886, 8067, 8080

The 34 near-candidate test IDs were derived by subtracting the known development IDs from the existing edge endpoints, not by reading test labels. Their union with the four exact exclusions is 38 IDs. The lock records both lists.

After authorized label admission, publish per-class support for each population before outcome scoring. All 102 classes must remain represented; if not, stop and report the protocol inconsistency rather than silently averaging fewer classes.

Do not designate a sensitivity subset as primary because its result is better. Publish canonical and both sensitivity outcomes together. These exclusions address recorded relations only, not unknown subjects or pretraining overlap.

## 6. Frozen inference procedure

Use the archived Compact102 architecture and input code, identified in the lock. The parent source remains immutable; a later evaluation-only wrapper must not relax or replace the existing train/validation guard in place.

- One complete overview plus nine half-width/half-height detail crops at offsets {0,0.25,0.5}², row-major.
- EXIF orientation correction, RGB, floor/ceil crop bounds, direct bilinear resize of each full rectangle to 224×224.
- ImageNet normalization: mean (0.485,0.456,0.406), standard deviation (0.229,0.224,0.225).
- Float32, no mixed precision or TF32, deterministic algorithms, evaluation mode, no gradients or optimizer.
- Batch size 12; sorted ascending image IDs; no shuffle, random augmentation, crop search or test-time augmentation.
- Model output is 0.5 × [softmax(overview logits) + softmax(attention-pooled detail logits)].
- Predict maximum final probability; exact ties choose the smallest zero-based class index. No abstention, calibration, threshold fitting or seed ensemble.
- Loader workers 4, torch CPU threads 2. Use the parent's pinned runtime unless a separate pre-test compatibility amendment is reviewed.

The parent runtime was Python 3.11.16, PyTorch 2.11.0+cu126, torchvision 0.26.0+cu126, NumPy 1.26.4, SciPy 1.17.1 and Pillow 12.2.0. An admission failure is not permission to silently change versions or precision.

A future native parity gate must reload every selected checkpoint and reproduce its complete **1,020 saved validation predictions** before any test inference: identical predicted labels; final probabilities and branch logits within atol=1e-5, rtol=1e-5; correct fusion; unchanged model-state digest. Any discrepancy is investigated before test release, without tolerance tuning against test outputs. This is verification, not another validation-based selection opportunity.

Fixed test queue: seed 17 A/B/C/D, then seed 29 A/B/C/D, then seed 43 A/B/C/D. Required coverage is **73,788 checkpoint–photo predictions** on **6,149 distinct photographs**. The ten input views are not ten independent evaluation samples.

## 7. Metrics and units

For arm a, seed s and population P:

    Accuracy(a,s,P) = correct photographs / number of photographs.
    Recall(a,s,c,P) = correct class-c photographs / class-c support.
    MacroRecall(a,s,P) = (1/102) × sum over classes of Recall(a,s,c,P).

**Primary endpoint:** arithmetic mean of macro recall over seeds 17/29/43 on the canonical population. **Secondary endpoint:** arithmetic mean of micro accuracy over the same seeds. Unlike validation, test classes have unequal support; never substitute one endpoint for the other.

For each contrast and seed, report candidate minus reference in percentage points for both endpoints. Then report the mean of the three paired differences. For every arm/population, publish all seed values, mean, sample standard deviation (ddof=1) and range. The three-seed standard deviation describes these runs; it is not a confidence interval over every possible training seed.

Mandatory supporting output:

- Per-seed 102×102 confusion matrices, every class's support and recall.
- Class-level recall changes, corrections and regressions for all four contrasts.
- Per-seed paired corrections, regressions, net correct and exact changed image IDs.
- Totals over seeds clearly labeled “seed–photograph records”; never claim 18,447 independent photographs.
- Invalid/missing outputs and failures, even if the complete-result gate fails.

Correction = candidate correct/reference wrong; regression = reverse. Correct−regressed equals the change in correct count and determines **micro accuracy**, not macro recall under unequal class support. Class-averaged recalls are required for the primary contrast.

## 8. Prespecified conditional uncertainty

This section is a Main-selected analysis rule for review, not an already computed interval or a promise of population-level significance.

Use **20,000 paired, within-class cluster bootstrap replicates**. The cluster is an exact-byte duplicate component within test; canonical clusters include {7323,7328} and {7885,7886}; all other test IDs are singletons. Exact and candidate sensitivities leave singleton units. Do not treat three seed outcomes on the same image as separate sampling units.

Algorithm:

1. Keep the twelve fitted models fixed. For a given population, sort classes 0–101, then clusters by minimum image ID, with members sorted ascending.
2. Within each class, sample its original number of clusters with replacement. Include every member of each sampled cluster, with multiplicity.
3. Apply the **same sampled clusters to every arm and every seed**. Recompute class recalls, average classes equally for macro recall, then average the three seeds equally. For micro-accuracy uncertainty, weight sampled class recalls by that population's original class proportions.
4. Use NumPy Generator(PCG64), seed 20261016 for canonical, 20261017 for exact sensitivity and 20261018 for candidate sensitivity. Consume draws in replicate-major, class-major order. Save the resampling recipe and output distribution.
5. Use a two-sided **basic bootstrap interval**: [2θ−Q(1−α/2), 2θ−Q(α/2)], with NumPy linear quantiles. Do not switch interval methods after observing results.

For the four canonical primary macro-recall contrasts, use α=0.05/4=0.0125: **98.75% individual intervals**, tails 0.00625 and 0.99375. This applies a Bonferroni family adjustment. Its coverage is only as good as the underlying approximate bootstrap intervals and sampling assumptions; it is not an exact finite-sample guarantee.

Use ordinary 95% intervals for each arm's metric, secondary micro-accuracy contrasts and both sensitivity analyses, clearly labeled **descriptive, unadjusted and not additional confirmatory tests**. Do not run post-hoc significance tests on 102 classes or change the primary family. If a resampled distribution is degenerate, disclose that fact; a zero-width interval is not proof of universal certainty. No observed test p-values exist yet.

This pairing follows the principle documented by [SciPy's bootstrap reference](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html); the family adjustment follows [NIST's Bonferroni explanation](https://itl.nist.gov/div898/handbook/prc/section4/prc473.htm). The particular class/cluster scheme above is this protocol's design, not a claim that a default library call automatically implements it.

Intervals are conditional on these selected checkpoints, the recorded class population, and independence of units beyond the known exact relations. Unknown subject/near-duplicate dependence and training-seed uncertainty are not solved by this bootstrap. The candidate sensitivity is a robustness check, not a proof of those assumptions.

## 9. Decision rules and permissible conclusions

Separate the observed effect, uncertainty, practical value and mechanism.

| Result | Permissible conclusion |
|---|---|
| Positive mean contrast but interval crosses zero or seed directions differ | Observed test gain with uncertainty/seed dependence; do not call the improvement consistently confirmed. |
| Positive primary mean, adjusted conditional lower bound >0 and positive primary difference in all three seeds | Directionally supported improvement for these fixed models under the declared conditional analysis. |
| Canonical gain but an exact/candidate sensitivity mean reverses or loses all-seed positive direction | Report the canonical gain with overlap sensitivity; do not call it overlap-robust. |
| C−B supported but C−D unresolved | Retain the incremental empirical benefit, without a demonstrated pairing-specific advantage. |
| C−D supported | Evidence for incremental correct pairing inside R, given unchanged matched V; not full causal identification or a novelty proof. |
| C−D close to zero / interval includes zero | Insufficient separation; not proof of equivalence or that view correspondence is unnecessary. |
| Zero or negative primary difference | Report it without a rescue sweep or replacement endpoint. |
| Incomplete coverage, source mismatch or failed audit | Incomplete evaluation, no full-test success claim. |

No minimum practically important effect or equivalence margin has been justified by the Initiator. None is invented retrospectively. Always report effect size and all harms; statistical direction alone does not establish a useful deployment trade-off.

For B, the key comparison remains B−A. For C, report both C−B and C−A, while C−D constrains the mechanism explanation. A favorable C−A cannot compensate for an unresolved C−B or C−D claim.

No result automatically promotes a checkpoint into LeafLab, alters the tomato demo, establishes field validity, earns an institutional grade, or authorizes submission.

## 10. Execution gates — all still prospective

No evaluator is implemented or launched by this document. The next engineering milestone, if approved, is an **evaluation-only** module in the existing isolated project worktree, with generated fixtures and JSON/byte checks. It must preserve the original twelve-fit package and all existing guard behavior.

Before real execution, require:

1. Human review of this protocol and any explicitly versioned pre-outcome amendment.
2. A separate evaluation-only source/package with fail-closed authority: explicit test release, exact manifest/checkpoint/source hashes, exact host identity, fixed original-start deadline and backup/Stop plan.
3. Generated checks for unequal class support, duplicate groups, sample pairing, all four contrasts, metric denominators, all-seed completeness, fixed exclusions, checkpoint substitution rejection, safe archive paths and failure journaling.
4. A native reload/parity gate using development data, with all twelve checkpoint identities verified on the admitted remote host.
5. Image-only forward manifests and a separately sealed scoring-label manifest; exact 6,149-row membership/hash readback before inference.
6. One finite queue with durable per-checkpoint prediction files. Progress displays counts/resources only; no partial test accuracy, case inspection or adaptive stopping.
7. Complete prediction sealing before label-based scoring. A second JSON-only audit independently reconstructs fusion/argmax, counts, supports, means, contrasts, subset membership and uncertainty from retained rows.

The runner must not call training functions, load an optimizer, compute teacher targets, perform test adaptation or make network acquisitions implicitly. Reuse existing lawful source assets; any missing asset, new destination or additional acquisition is a separate scoped decision.

An infrastructure/data failure preserves all completed and partial artifacts with its exact exposure record, then closes within the approved bounds. There is **no automatic retry, restart, omitted-image repair or replacement run**. Any later recovery requires a documented decision that retains the original attempt and does not exploit exposed outcomes.

No old host is started, stopped again or deleted. Future exact-instance execution authority and allowance are separate; previous clocks and budgets do not renew.

## 11. Required final outputs and preservation

The future complete run must retain:

- Original protocol/lock and exact approval/authority receipts, source inventory and runtime.
- The twelve checkpoint identities (existing files need not be redundantly archived), test input/label-manifest identities and split/overlap policy.
- All twelve prediction files with image ID/hash, checkpoint hash, branch logits, final probabilities and argmax; labels joined only in scoring artifacts.
- Complete canonical/exact/candidate metrics, all seeds/classes/contrasts, bootstrap distributions/recipe, audit and failure records.
- Counts/timings/resource observations, without inferring a cross-host speed advantage or claiming new latency benchmarks.

Expected future Markdown deliverables are FLOWERS102_FINAL_EVALUATION_FINDINGS.md, FLOWERS102_FINAL_EVALUATION_METHODS.md and FLOWERS102_FINAL_EVALUATION_CLASSES.md under docs/research. They are **not created as empty result placeholders now**.

Preserve new unique results in a modest inventoried Mac archive; verify every destination file count, size and SHA before notifying the exact-instance inventory/destination/verification and issuing its authorized Stop once. Independently verify Stopped/Exited. Never delete automatically. Do not retain a running GPU while writing local reports. Mac scope remains JSON, generated tests and byte storage—no real image/model/tensor/feature execution.

## 12. Preparation verification and handoff

**Completed now:** reviewed parent methods/source/results and original intake limitations; byte-verified twelve selected checkpoints totaling 54,996,612 bytes; matched all SHA/size records to the summary/custody; pinned inference source and already-exposed metadata; derived the 4-ID and 38-ID exclusions without reading the held-test manifest or labels; wrote this protocol and machine-readable lock.

**Not completed:** evaluation runner/package, fresh test admission, remote parity pass, test predictions, test metrics or test-based claims. No provider action, acquisition, model execution or promotion occurred. The latest saved closeout records instance 56207047 Exited/Stopped.

The preparation verification is Main's self-review, not independent-person acceptance. A routine read-only inventory query initially had a syntax typo; it was corrected before creating the lock. It changed no source, model, data or experiment.

**Affected rubric:** experimental design, reproducibility, technical verification, results/discussion and academic attribution. **Assumptions:** official labels accepted; known relations captured by the frozen ledger; unknown physical subjects and pretraining overlap remain. Human authorship, citation checks, understanding and institutional submission approval are not inferred from AI work.

**Files changed:** this protocol; the protocol-lock and preparation receipt/checkpoint; current project/navigation/decision/status/next/contribution/weekly records. Completed findings/methods/classes, sealed sources, checkpoints and the demo remain unchanged.

**Next handoff:** Initiator reviews this written protocol. A/B/C persistent owners stay on hold; Main owns this bounded preparation. A later “build the evaluation package” authorizes generated-tested source preparation only unless protected-test execution and resource authority are explicitly included. This document by itself opens neither gate.

