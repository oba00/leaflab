# Flowers 102 final-test evaluation — methods and reproducibility

17 October 2026 Shanghai · Main Supervisor · Evaluator package v2; scientific protocol v1 unchanged

## 1. What this execution did

This was a final evaluation of twelve already selected Compact checkpoints, not a training run or a new method experiment. The user explicitly approved final-test evaluation and supplied a fresh RTX 4090. Main performed setup, same-host validation reproduction, protected-data admission, the fixed test queue, sealed prediction scoring, the prescribed audit, verified Mac preservation and one exact-instance Stop.

There were zero new fits, no train-plus-validation refit, checkpoint reselection, ensemble, calibration, loss revision, teacher execution or new task-image acquisition. A/B/C project owners remained on hold; Main's checks are not independent-person review.

The [frozen protocol](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_EVALUATION_PROTOCOL.md) was written before these test outcomes. Its prospective wording is retained as historical evidence; the subsequent explicit human approval and exact-host authorities authorized this execution. The source, lock, metrics, exclusions and decision rules were not edited after outcomes.

## 2. The four learned recognizers being evaluated

All arms use the same Compact architecture and inference procedure. They differ in their earlier training objectives:

| Arm | Frozen training objective | Role |
|---|---|---|
| A — ordinary | G | Ordinary output-distillation reference |
| B — view_matched | G + 0.25 V | Corresponding-view teacher supervision |
| C — relative | G + 0.25 V + 0.10 R | Full relative-transfer candidate |
| D — disrupted | G + 0.25 V + 0.10 Rπ | Disrupted pairing inside the relative term |

The earlier teacher was frozen generic DINOv2-B/14 with the retained Flowers linear head. Training used only the official 1,020 training photographs for student updates and teacher targets. The 1,020 validation photographs selected epochs; they were not added to training. DINO remains a historical validation reference, not a fifth final-test arm.

With T=4, overview student logits s₀, detail logits sⱼ, attention-pooled detail logits b, label y, historical global teacher logits tᵍ and aligned teacher logits t₀/tⱼ:

    p = 0.5 [softmax(s₀) + softmax(b)]
    H = 0.5 [CE(s₀,y) + CE(b,y)]
    K = T² KL(softmax(tᵍ/T) || softmax(log(p)/T))
    G = 0.75 H + 0.25 K
    V = (T²/10) Σⱼ₌₀⁹ KL(softmax(tⱼ/T) || softmax(sⱼ/T))
    R = (T²/9) Σⱼ₌₁⁹ KL(softmax((tⱼ−t₀)/T) || softmax((sⱼ−s₀)/T))

D replaces tⱼ with tπ(j) only inside R. It retains correctly matched V. The predeclared nine-cycle permutation is deterministic by image and epoch, has no fixed points, and is identical across seeds. Teacher terms are detached. These objectives are recorded here to explain checkpoint provenance; none was recomputed or optimized in this evaluation.

The [original view-transfer methods](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VIEW_TRANSFER_METHODS.md) retain exact training, teacher, permutation and attribution details. Every original fit used 20 epochs, batch 12, AdamW, learning rates 0.001 for heads and 0.0001 for trainable encoder blocks, weight decay 0.0001, fixed views without random augmentation, and earliest maximum validation accuracy for selection. Initial state and training order were matched across arms within each seed. The design is controlled but does not establish the best possible MobileNet training recipe.

Ordinary KD and corresponding-view distillation are established approaches, not renamed LeafLab inventions. R is a candidate coupling of already supplied view information: perfect view matching implies R=0. C−B tests an incremental recipe effect; C−D tests pairing only inside R given matched V. Neither automatically establishes originality or a complete causal explanation.

## 3. Checkpoint freeze and package identity

Exactly twelve selected checkpoints were evaluated in seed-major order: A/B/C/D for 17, then 29, then 43. Each selected file is 4,583,051 bytes; all twelve total 54,996,612 bytes. Last checkpoints were preserved in the original training archive but were not substitutes or candidates here. No test-based best-seed selection occurred.

| Arm | Seed | Selected epoch | Selected checkpoint SHA-256 |
| --- | --- | --- | --- |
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


The immutable [protocol lock](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/flowers102/final_evaluation_flag_repair_20261016/package-v2/protocol-lock.json) binds every selected file and original source. The unchanged local package remains available at [package-v2](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/flowers102/final_evaluation_flag_repair_20261016/package-v2).

| Item | SHA-256 |
|---|---|
| Package inventory | 00f4b3643140d4633aaa367fa37a567338e7cb822bb9fd85d7dbbc7a758e4c5f |
| Uploaded evaluation-kit archive | 764b192647c146ea4fe4e01daf472b6175af82134f8302cf7acfee71e32eeb9a |
| Corrected native evaluator | b4f59baae2632521824a321c69272c059665055e74808bf85c3a160951765a09 |
| Protocol lock | 4a9e60010acb96a4d8eca8dbab2dc57d9c2eefa2de546562d61620833963998a |
| Original protocol document | b6fe7dc6e8de7bfd2295e70809b7e4f4a82a9859499cd699e5aa47bac8da1fb1 |

The kit upload was 139,594,908 bytes. Admission verified 1,075 payload files / 221,545,671 raw bytes. The kit contained validation inputs, checkpoints and references, but no test images or labels. Completed generated checks from package preparation were not rerun as filler during execution.

## 4. Data admission and three fixed populations

Original official split: 1,020 training, 1,020 validation and 6,149 test photographs, with zero-based labels 0–101. Training and validation identities remained excluded from the test input population.

The already retained original assets were copied as opaque bytes from the Mac only after full same-host parity passed and the existing explicit test approval was bound to that receipt. There was no new download or local real-image decoding.

| Original asset | Bytes | SHA-256 |
|---|---:|---|
| 102flowers.tgz | 344,862,509 | 2d01ecc807db462958cfe3d92f57a8c252b4abd240eb955770201e45f783b246 |
| imagelabels.mat | 502 | 4903e94206bac23bf772aadf06451916df56b58fc483a62db32a97b82656651d |
| setid.mat | 14,989 | 46b8678f91fd95d3c8f4feab80d271a6c834a1dd896fe29fd3e6ad9ce5c8dccd |

Held-manifest SHA: 0c66ca1742b37eb5dab7fd1ec98c5b073abcde6a2a640277b8841b9a4dafcb61.
Admitted image-only manifest SHA: e9cc563a0bc63f891aaa5e2ac370b1c05b9dbb313871a460d896561818eeed25.
Separate scoring-label manifest SHA: 1e3dd8d409899866dcb04343388325e56c0b93030068226725b6e197482c6595.

Remote admission checked the pinned archive/MAT identities, official membership and labels, every held image's original bytes, zero development-ID overlap, and all 102 classes in each population. Raw JPEG extraction for admission did not decode images. The forward path received IDs, paths, sizes and hashes—not labels. Scoring opened the separate labels only after validating the complete prediction seal. This is procedural isolation, not an independent human custodian.

| Population | Photographs | Class-support range | Role |
|---|---:|---:|---|
| Canonical | 6,149 | 20–238 | Primary official benchmark |
| Exact sensitivity | 6,145 | 20–238 | Fixed exact-overlap/de-duplication sensitivity |
| Candidate sensitivity | 6,111 | 19–238 | Fixed conservative perceptual-candidate sensitivity |

Exact sensitivity excludes 7309, 8067, 7328 and 7886. The first two duplicate a training and validation image respectively; the latter two are the higher IDs in test-only exact pairs. Candidate sensitivity additionally excludes all 34 test endpoints of the already recorded perceptual edges. The complete 38-ID exclusion list is frozen in the lock and protocol; no new threshold, visual adjudication or outcome-based deletion was introduced. Every class's support is published in the [class appendix](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_TEST_CLASSES.md).

All populations derive from the same sealed predictions, not additional forward passes. The candidate subset is not a newly certified clean dataset. Historical CPU intake had decoded all 8,189 photographs for integrity/signature checks; therefore “outcome-held official test” is accurate, whereas “never accessed photographs” is not.

## 5. Frozen inference and the v2 correction

Compact has 1,114,194 parameters: a MobileNetV3 Small encoder, overview classifier and class-specific attention-pooled detail branch. Every photo uses the complete overview plus nine half-width/half-height regions at offsets {0, 0.25, 0.5}², row-major.

Preprocessing is unchanged: EXIF orientation correction, RGB conversion, floor/ceil crop bounds, direct bilinear resize of every rectangle to 224×224, then ImageNet normalization with mean (0.485,0.456,0.406) and standard deviation (0.229,0.224,0.225). Square resizing can distort aspect ratio; no crop search or extra test-time augmentation was added.

Final probabilities are the equal average of the two branch softmax outputs. Argmax predicts the class; exact ties select the smallest zero-based index. There is no abstention, routing, calibration or voting.

Images are sorted by ID, batch size 12, four loader workers, two torch CPU threads and no shuffle. Float32, deterministic algorithms, disabled TF32 and disabled cuDNN benchmarking remain fixed. Each test checkpoint has 513 forward batches, including the final partial batch.

V2 preserves the constructor's exact parameter-name-to-requires-grad map after strict loading, after device transfer, before every forward and at completion. It does not set every flag false or true. Evaluation mode and inference mode remain enabled, so original true metadata flags do not turn evaluation into training. BatchNorm statistics and all state tensors stay unchanged.

The [failed v1 attempt](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_EVALUATION_FINDINGS.md), [controlled compatibility diagnosis](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_PARITY_COMPATIBILITY_FINDINGS.md) and [earlier complete v2 replay](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VALIDATION_REPLAY_V2_FINDINGS.md) are preserved. This run carried the tested flag-only repair forward; it did not reopen the diagnosis or change tolerance, weights, preprocessing or arithmetic.

## 6. Same-host validation prerequisite and native checks

Before test release, all twelve checkpoints replayed their 1,020 original saved validation predictions. The rule remained:

    abs(actual − reference) ≤ 1e−5 + 1e−5 × abs(reference)

Both 102-class branch-logit vectors and the 102-class final probability vector were checked, together with identical predicted labels, correct fusion, strict checkpoint metadata and unchanged model-state digests. Original references were never replaced by repaired outputs.

Same-host parity receipt SHA: 873a326d4471cda2cd193783c6cef7eee078134f33189fb07a7e14990caf098b.
This host reproduced **all 3,745,440 compared score scalars exactly**: maximum absolute difference **0**, nonidentical scalars **0**. All 12,240 predicted labels also match the original references. Exact equality is the observed result, not a stricter acceptance threshold or a guarantee for arbitrary runtimes.

The test phase reloaded all twelve selected checkpoints, verified their byte identities/metadata, checked the exact named flag maps at every batch, and recorded unchanged before/after state digests. Across parity and test there are 24 native load/state readbacks of the same twelve selected checkpoints—not 24 different models or new fits.

Every output row carries its image and checkpoint hashes, both branch logits, final probabilities and predicted label. The complete test seal contains 73,788 rows over 6,149 distinct photographs and explicitly records labels_accessed_by_forward=false. Its SHA is 82687151f628918348ce3a3496176c7888dfdc368da5742f04e5d117f7e01937.

## 7. Metrics, pairing and uncertainty

For each arm, seed and population, overall accuracy is correct photographs / population size. Class recall is correct class photographs / class support. Macro recall averages the 102 class recalls equally. The primary endpoint is the arithmetic mean macro recall over seeds 17/29/43; mean overall accuracy is secondary.

Means describe three separate recognizers, not an ensemble. Seed SD uses ddof=1 and describes these three fits; it is not a confidence interval over arbitrary training seeds. Corrections and regressions are paired within the same photograph and seed. Their net determines accuracy change, not macro change when class supports differ. Totals over seeds are explicitly seed–photograph records, not independent photographs.

The four mandatory candidate-minus-reference contrasts are B−A, C−A, C−B and C−D. No contrast or endpoint was dropped after seeing results.

The frozen analysis uses 20,000 paired within-class cluster bootstrap replicates for each population, keeping all twelve fitted models fixed. Canonical exact test-only pairs {7323,7328} and {7885,7886} are clusters; other IDs are singleton units. The sensitivities leave singleton units. Within each class, sample the original number of clusters with replacement and apply the identical draw to every arm and seed. Average recalls equally across classes and seeds for macro recall. For accuracy uncertainty, use the population's original class proportions.

NumPy Generator(PCG64) seeds are 20261016 / 20261017 / 20261018 for canonical / exact / candidate. Draw order is replicate-major, class-major, with clusters sorted by minimum image ID. Saved distributions contain replicate × arm × metric values. No seed outcomes are treated as independent resampling units.

Intervals are two-sided basic bootstrap intervals [2θ−Q(1−α/2), 2θ−Q(α/2)] with linear quantiles. The four canonical primary macro contrasts use α=.0125, producing 98.75% individual intervals with Bonferroni family adjustment. Arm intervals, secondary accuracy contrasts and sensitivity intervals are 95%, descriptive and unadjusted—not additional confirmatory tests.

The frozen positive-direction rule requires positive mean macro difference, positive macro differences in all three seeds and a positive lower adjusted bound. Overlap-direction robustness additionally requires positive means and all-seed directions in both sensitivity populations. This latter flag is about direction, not an additional adjusted significance claim. No practical-effect or equivalence margin was invented.

Intervals are conditional on the selected models and class population and on independence beyond known exact clusters. They do not capture arbitrary training-seed variability, unknown physical-subject relations or all pretraining exposure. The family adjustment and bootstrap are approximate, not exact finite-sample guarantees.

## 8. Audit and local verification

The sealed scorer produced all three populations, all seed/class/confusion/paired records and the bootstrap distributions. A second calculation path reconstructed counts and recalls from persisted predictions and deterministically replayed all bootstrap draws. The saved distributions matched exactly; the existing audit passed before normal exit. This was a separate calculation path, not an independent person's evaluation.

The Mac verified the archive and every extracted payload's count, byte size and SHA. It streamed all 86,028 parity-plus-test prediction rows, checked provenance, probability fusion and argmax, repeated original-reference parity comparisons, and inspected all native map/state receipts. A separate standard-library implementation rebuilt every population's support, confusion matrix, accuracy, macro recall, three-seed summary, class change, correction/regression and changed-ID list. Those values matched the retained metrics.

No real image decoding, model/tensor deserialization or feature execution occurred on the Mac. Checkpoints already retained locally were not duplicated into this result archive. Generated tests are engineering evidence; real final-test performance comes from the native prediction records, not synthetic fixtures.

## 9. Exact runtime, bounds and execution chronology

| Item | Observed value |
|---|---|
| Instance | 56274021 |
| GPU / allocation | RTX 4090; 24,564 MiB |
| Disk allocation | 50 GB |
| Hostname | 6498560d978a |
| Boot | 1ed2d697-6f99-413a-a1c2-88ebaeebb90a |
| GPU UUID | GPU-b00fd17e-e04f-fae3-565c-4faa6db91bb5 |
| Provider host / machine | 102063 / 19481 |
| Driver | 580.159.03 |
| Python / CUDA runtime | 3.11.16 / 12.6 |
| PyTorch / torchvision | 2.11.0+cu126 / 0.26.0+cu126 |
| NumPy / SciPy / Pillow | 1.26.4 / 1.17.1 / 12.2.0 |

Remote root: /workspace/flowers102_final_test_56274021_20261017.
Fresh SSH and provider identities were bound before setup. The human approved final evaluation and supplied the fresh host; Main imposed a conservative two-hour total ceiling including backup and Stop. That ceiling is not represented as an explicit numerical human approval.

All times below are 16 October UTC; add eight hours for 17 October Shanghai.

| Event | UTC time / outcome |
| --- | --- |
| Original provider start | 17:03:10.897 |
| Sole setup release / clean completion | 17:07:38.939 / 17:09:35.394 |
| Same-host parity release / clean supervisor exit | 17:11:53.184 / 17:13:39.061 |
| Protected admission release / clean supervisor exit | 17:20:39.924 / 17:20:48.177 |
| Fixed test release | 17:21:12.934; worker 17:21:14.865 |
| All test predictions sealed | Approximately 17:29; scoring followed the seal |
| Full audit and clean test supervisor exit | 17:32:38.910 |
| Once-only preservation / result transfer | Archive prepared about 17:34–17:35; transfer began 17:35 |
| Transfer completion readback | Exit 0 confirmed at 18:09; final local archive timestamp 18:07:03 |
| Mac byte custody / local outcome audit | Byte receipt 18:09:53.363; complete JSON audit verified before Stop intent at 18:10:37 |
| Single Stop confirmation | Between 18:10:37 intent and 18:10:50 dispatch readback |
| Independent provider terminal readback | 18:12:48, Exited / Stopped |


The research cutoff was 18:33:10.897 UTC and hard Stop deadline 19:03:10.897 UTC, both anchored to original start 17:03:10.897 UTC. Neither was reset between phases. Setup used an independent 900-second INT/KILL10 guard. Every native phase used the original-deadline outer guard plus the sealed launcher's worker timeout, durable once-only claim and process-group reaping. Test outer PID1819/startticks428433973 and inner timeout1823/startticks428434166 were recorded; the test worker guard was 4,306 seconds. No failed phase was retried, resumed into a new directory or silently replaced.

The original archive transferred once to the host; the terminal result archive transferred once back. Backup, rather than inference, was the slow part of closeout. No scientific settings were changed to accommodate it.

### Observed pass resources

| Phase | Arm | Seed | Images | Pass seconds | Peak allocated MiB |
| --- | --- | --- | --- | --- | --- |
| parity | A | 17 | 1020 | 6.678 | 337.330 |
| parity | B | 17 | 1020 | 5.765 | 337.330 |
| parity | C | 17 | 1020 | 8.732 | 337.330 |
| parity | D | 17 | 1020 | 7.630 | 337.330 |
| parity | A | 29 | 1020 | 6.446 | 337.330 |
| parity | B | 29 | 1020 | 7.335 | 337.330 |
| parity | C | 29 | 1020 | 7.341 | 337.330 |
| parity | D | 29 | 1020 | 6.461 | 337.330 |
| parity | A | 43 | 1020 | 6.324 | 337.330 |
| parity | B | 43 | 1020 | 6.863 | 337.330 |
| parity | C | 43 | 1020 | 7.431 | 337.330 |
| parity | D | 43 | 1020 | 7.781 | 337.330 |
| test | A | 17 | 6149 | 36.131 | 337.330 |
| test | B | 17 | 6149 | 37.876 | 337.330 |
| test | C | 17 | 6149 | 36.274 | 337.330 |
| test | D | 17 | 6149 | 38.819 | 337.330 |
| test | A | 29 | 6149 | 38.775 | 337.330 |
| test | B | 29 | 6149 | 35.862 | 337.330 |
| test | C | 29 | 6149 | 39.275 | 337.330 |
| test | D | 29 | 6149 | 41.445 | 337.330 |
| test | A | 43 | 6149 | 39.695 | 337.330 |
| test | B | 43 | 6149 | 37.764 | 337.330 |
| test | C | 43 | 6149 | 38.512 | 337.330 |
| test | D | 43 | 6149 | 38.653 | 337.330 |


These pass intervals include loader iteration, prediction writing and state checks but exclude parts of setup/loading and later statistical audit. They are operational measurements, not batch-one deployment latency or a controlled comparison with earlier hardware/software. Peak allocated tensor bytes are not total device reservation. DINO latency was not measured here.

## 10. Preservation and exact shutdown

The Mac retains **124 payload files / 598,973,649 bytes**, with every file's count, size and SHA-256 verified at [the preservation destination](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017). The compressed archive is **252,039,073 bytes**, SHA-256 `6eb8428c457ad2704c6a40bd5d3ad1f599c478ffd05a1b67e29bfdb4d94fddcd`; it contains 125 members including the inventory. [Mac custody receipt](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/mac-readback.json) and [local outcome audit](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/local-outcome-audit.json) record complete verification.

The original inventory SHA-256 is `bfe6ef749675506b048b7f2089aee287c09f96deb3924faac06daa6bf129a10b`. Including inventory, unpacked bytes total **598,995,312**. The result download completed once; its exit code was 0. All remote phase supervisors exited 0 and reported completed waits with absent owned groups.

The later [local closeout inventory](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/local-closeout-inventory.json) separately pins reports, local verification, shutdown receipts and final records; the [closeout check](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/closeout-verification.json) provides its destination readback.

All unique predictions, scoring-label/input manifests, population metrics, bootstrap distributions, native state/provenance/flag receipts, logs, source, operators, authority and execution claims were retained. Duplicate public image archives, the installed runtime and unchanged original checkpoint bytes were excluded; their existing Mac sources remain available. The original remote result archive is immutable. Later local reports and shutdown evidence are inventoried separately in the closeout supplement.

Main notified the exact instance, inventory, destination and verified readback before issuing one Stop. One Stop was confirmed after verified Mac custody. An independently refreshed authenticated provider page showed **instance 56274021, host 102063 / machine 19481, Current Status Exited and Intended Status Stopped at 18:12:48 UTC (02:12:48 Shanghai)**. No Delete or restart was performed.
No Delete, restart, old-host action or further run occurred. Stopped storage remains retained and is not guaranteed future access; verified Mac custody is the preservation copy. Reports were finalized locally after Stop. A finite local Mac sleep inhibitor was used for the slow backup. Its early release was blocked by the tool's approval policy; no signal was dispatched and no workaround was attempted. Its already-set timer expires around 19:00:49 UTC. This local housekeeping limitation does not keep the GPU running; the [inhibitor receipt](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/flowers102/final_test_56274021_20261017/storage-inhibitor.json) preserves the exact status.

## 11. Source and evidence map

Under [retained evaluator source](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/retained/parity/operator/source/experiments/flowers102_final_eval):

| File | Responsibility |
|---|---|
| contracts.py | Exact identities, schemas, labels, fusion, parity and authority |
| package.py | Frozen payload/archive inventory and input checks |
| launch.py | Once-only claims, independent timeout, wait/reaping and terminal receipts |
| admission.py | Original source/test membership checks and image/label separation |
| native.py | Strict checkpoint load, original flags, real inference and native state readback |
| workflow.py | Ordered prediction journal and complete label-blind seal |
| statistics.py | Fixed metrics, paired cluster bootstrap and interval arithmetic |
| scoring.py | Post-seal scoring, literal count audit, deterministic resampling replay and decisions |
| preservation.py | Terminal, inventoried result custody without duplicate public assets |

Unchanged Compact model/preprocessing and original checkpoint provenance are included in the sealed package and retained source tree.

Key evidence:

- [Test seal](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/retained/test/run/predictions/seal.json), [native readbacks](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/retained/test/run/native-readbacks.json), [complete audit](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/retained/test/run/audit.json) and [fixed decisions](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/retained/test/run/decisions.json).
- [Admission and class-support receipt](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/retained/admission/run/admission.json).
- [Canonical metrics](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/retained/test/run/canonical.json), [exact sensitivity](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/retained/test/run/exact_sensitivity.json) and [candidate sensitivity](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/retained/test/run/candidate_sensitivity.json), each with complete confusion matrices and changed image IDs.
- [Mac custody](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/mac-readback.json), [local arithmetic audit](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/local-outcome-audit.json) and [provider Stop readback](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/provider-stop-readback.json).
- [Original payload inventory](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/retained/inventory.json), [local controls](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/flowers102/final_test_56274021_20261017) and [execution checkpoint](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/research_notes/2026-10-17_flowers102_final_test_execution.md).

## 12. Attribution, limits and human handoff

Attribution is retained through the [original view-transfer methods](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VIEW_TRANSFER_METHODS.md): ordinary KD is credited to Hinton, Vinyals and Dean; DINOv2 to Oquab and colleagues; corresponding-view distillation and related logit/relational transfer are established prior work. This evaluation introduces no new algorithm or exhaustive novelty review.

Official labels are accepted without fresh adjudication. Historical intake, known duplicate relations, unadjudicated perceptual candidates, unknown physical subjects and broader ImageNet/DINO pretraining remain limitations. Validation was repeatedly used for development. The test is now exposed: these outcomes must not become tuning feedback for a rescue sweep while still being presented as untouched confirmation.

The findings distinguish a supported recognition improvement from the unresolved C−D pairing explanation. No result automatically promotes a checkpoint, changes the tomato demo, proves field validity, establishes novelty or authorizes academic submission.

Affected rubric criteria: experimental results and discussion, technical depth, reproducibility, writing and implementation evidence. Main's self-review checks all frozen conditions, original references, labels/seals, statistical rules, harmful changes, byte custody and Stop. It is not independent-person acceptance; student understanding, authorship and institutional review remain necessary.

Files changed: exact-host controls/authorities, preserved results and local verification, findings/methods/class appendix, and compact execution/status/next/contribution/weekly/registry/navigation records. Frozen scientific sources, checkpoint bytes, old failed-attempt reports and demo are unchanged. Next handoff: human review of the complete reports and evidence; no automatic new experiment.

