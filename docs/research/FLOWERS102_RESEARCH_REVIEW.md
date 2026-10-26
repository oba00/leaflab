# LeafLab Flowers 102 — work, methods, results and problems for review

17 October 2026 · Prepared for the Initiator's review

## 1. What we have achieved

We built and evaluated a small flower recognizer that learns from a stronger DINOv2 teacher during training. The finished student uses the same Compact architecture and image views as its matched controls.

On the official final test, mean macro recall across three selected seeds is:

| Recognizer | Mean macro recall | Mean overall accuracy |
| --- | ---: | ---: |
| A — Ordinary distillation | 86.8187% | 84.8322% |
| B — View-matched distillation | 91.2143% | 88.9792% |
| C — Relative transfer | **91.6900%** | **89.4292%** |
| D — Disrupted relative control | 91.5136% | 89.3804% |

The larger improvement comes from teaching the student separately on the corresponding image views. Adding our relative term produces a smaller supported increment. The disrupted control is close enough that the intended explanation involving correct pairing remains unresolved.

This gives us a working recognition improvement and evidence for an incremental training-recipe benefit. It does not yet establish algorithmic originality or explain exactly why the extra term helps.

This review covers the main Flowers research sequence from 15–17 October, with earlier tomato work as context. The detailed experiment reports and original failed attempts remain intact. No new training, image processing, model execution or GPU operation was performed to prepare this file.

## 2. Why the project moved in this direction

LeafLab originally investigated tomato leaf-disease recognition using Compact and vision-language models. The small tomato evaluation population had already been used repeatedly during development. It could no longer provide fresh confirmation for every new proposed improvement.

The Initiator approved Flowers 102 as the main benchmark for the new research contribution. The tomato demo was retained as a separate application/history component. Flower recognition results do not validate disease recognition.

The resulting research question became:

> Can a strong pretrained visual teacher improve a compact recognizer under limited task-labeled supervision, and does transferring changes in class preference between corresponding views add value beyond ordinary distillation?

There are two parts to this question: obtaining a better small recognizer and establishing whether the proposed extra mechanism contributes something distinctive. The present results answer the first more strongly than the second.

## 3. What we did, in sequence

All percentages in this section are **development/validation results**. The final-test results appear separately in Section 7.

| Stage | What was actually tested | Main result | Outcome carried forward |
| --- | --- | --- | --- |
| Establish the Flowers baseline | Overview-only versus full Compact, three seeds each | 82.09% versus 87.12% mean validation accuracy | Full Compact became the stronger baseline |
| Coverage weighting | Original, dense, aligned coverage, shuffled coverage and learned position; 15 fits | Aligned coverage 84.84% versus original 87.12% | Coverage candidate closed |
| Saved-score fusion | Equal fusion, global weight, temperatures plus weight, and a small adaptive gate | Equal fusion 87.12%; adaptive gate 86.44% | Retained equal fusion |
| Stronger representation | Frozen generic DINOv2-B/14 and seven linear-head regularization settings | Selected head 1,016/1,020 = 99.6078% | Established a useful teacher |
| Ordinary distillation | Fresh supervised Compact and four temperature/weight settings; 15 fits | Matched supervised 86.7647%; selected KD 88.4314% | Retained T=4, alpha=0.25 as the ordinary-KD reference |
| View transfer | Ordinary KD, view matching, relative transfer and disrupted control; 12 fresh fits | Means 88.4314%, 92.2222%, 92.9739%, 92.9085% | Froze all four arms for final evaluation |
| Reproduction and final evaluation | Reproduce original validation outputs, then evaluate the twelve frozen checkpoints on official test | Full numerical gate passed; all 73,788 test predictions completed | Final results and limits are now available |

The neural training studies above contain **48 student fits**: 6 baseline, 15 coverage, 15 ordinary-distillation and 12 view-transfer fits. DINO additionally had seven fitted linear heads; the fusion pilot had 45 small numerical fits. Those are different kinds of fitting work and should not be described as one combined training sweep. Reproduction and final evaluation added no new neural fits.

The original full-Compact mean of 87.12% and the later fresh supervised mean of 86.7647% belong to different completed studies. Each study's own matched controls govern its comparison. We should not concatenate the stage differences into a single learning curve or quietly swap the stronger or weaker historical baseline.

Sources: [baseline](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_BASELINE_FINDINGS.md), [coverage](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_COVERAGE_FINDINGS.md), [fusion](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_SOFT_FUSION_FINDINGS.md), [DINO](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_DINOV2_FINDINGS.md), [ordinary KD](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_DISTILLATION_FINDINGS.md) and [view transfer](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VIEW_TRANSFER_FINDINGS.md).

### What the unsuccessful stages taught us

Coverage weighting changed recognition decisions, but produced 130 corrections and 200 regressions against original Compact across the repeated seed evaluations. It lost 2.29 percentage points on average.

The adaptive fusion gate corrected 24 errors and introduced 45, for a net loss of 21 seed–photograph decisions. Better probability scores in some controls did not establish better recognition.

These were completed, checked negative results. They justified retaining the original aggregation/fusion and trying stronger supervision. They do not prove a representation bottleneck or diagnose a universal cause of Compact's errors.

## 4. Data and experimental controls

### Dataset and split

We used the official Oxford Flowers 102 partition:

| Population | Photographs | Role |
| --- | ---: | --- |
| Training | 1,020 | Student updates, linear-head fitting and teacher training targets |
| Validation | 1,020 | Development, declared setting selection and checkpoint selection |
| Test | 6,149 | Final evaluation after method and protocol freeze |

Training and validation each have ten photographs per class. Test support is unequal, ranging from 20 to 238 photographs per class.

No validation photographs were added to student training. There was no train-plus-validation refit before final evaluation. Teacher targets for student training used only the official training IDs.

Earlier CPU intake had decoded all 8,189 photographs to check integrity and signatures. Therefore the test was **held from model-outcome development**, rather than being a collection of photographs nobody had ever accessed.

### Fairness within the student comparisons

The final four-arm training comparison used:

- The same 1,020 training photographs and ten deterministic views.
- The same ImageNet initialization source, with initial shared parameters and training order matched within each seed.
- Seeds 17, 29 and 43, with a fresh optimizer for each condition.
- Twenty epochs, batch size 12 and 1,700 optimizer updates per fit.
- AdamW, head learning rate 0.001, trainable encoder learning rate 0.0001 and weight decay 0.0001.
- The same checkpoint-selection rule: earliest epoch attaining maximum validation accuracy.
- The same student architecture and deployment procedure.

Encoder blocks indexed 8 onward were trainable; earlier encoder parameters and BatchNorm running statistics remained frozen. There was no random augmentation beyond the fixed views and normalization.

This is a controlled comparison within one declared recipe. It does not establish the best achievable MobileNet training recipe. DINO and Compact also differ in architecture, pretraining, input resolution and selection budgets; their practical system comparison does not isolate architecture alone.

## 5. How the recognizers work

### Compact at prediction time

Compact has **1,114,194 total parameters**, of which **953,474 were trainable** in these student fits.

For every photograph it processes:

1. One view of the complete photograph.
2. Nine overlapping detail regions, each half the image width and height, arranged at offsets 0, 0.25 and 0.5 on each axis.
3. Every rectangle resized to 224×224, with ImageNet normalization.
4. A MobileNetV3 Small encoder, an overview classifier and an attention-based detail branch.
5. The arithmetic mean of the overview and pooled-detail class probabilities.

It returns one of 102 class indices. All four final arms use this same prediction procedure. Their three-seed means summarize separate models and are not a voting ensemble.

The teacher, extra loss functions and teacher caches are used during training only.

### The stronger DINO teacher

The teacher uses the official generic frozen DINOv2 ViT-B/14 encoder, with **86,580,480 frozen encoder parameters**, and a newly fitted 102-class linear head.

The first teacher study extracted a 768-dimensional normalized CLS-token feature from one deterministic 448×448 center-cropped view. Seven L2 regularization values were fitted using training labels only. Validation selected lambda=10^-6. The selected teacher classified 1,016/1,020 validation photographs correctly.

The DINO encoder was not fine-tuned on Flowers. Its strong generic pretraining is part of the system's advantage; the small number of downstream labeled examples is not the total visual information used to learn the representation.

For view transfer, we additionally extracted **10,200 training-view observations**: ten corresponding views for each of the 1,020 training photographs. Those teacher rectangles were directly resized to 448×448. The historical global teacher target retained its original center-crop recipe.

The corresponding source regions are aligned, but teacher and student pixels/resolutions differ. A detail crop may remove the identifying structure. We did not establish that every teacher crop prediction is reliable.

### The four training objectives

The letters A–D in the remainder of this review refer to the view-transfer study and its final test. The earlier coverage experiment used its own condition labels.

| Arm | Objective | Plain-language explanation |
| --- | --- | --- |
| A — Ordinary | G | Learn the real training label and the teacher's global output |
| B — View matched | G + 0.25 V | Also match the teacher's output on each corresponding view |
| C — Relative | G + 0.25 V + 0.10 R | Also match how class preferences change from overview to detail |
| D — Disrupted | G + 0.25 V + 0.10 Rπ | Keep view matching, but disrupt teacher/detail associations inside the relative term |

All arms use temperature T=4. The shared global objective is 0.75 times the hard-label loss plus 0.25 times temperature-scaled ordinary distillation.

V averages the teacher-to-student KL loss over all ten corresponding views.

For each detail view, R forms teacher logits “detail minus overview” and student logits “detail minus overview,” applies temperature-scaled softmax, then matches those distributions using KL. It averages over the nine detail views.

D permutes the teacher detail association only inside R, using the predetermined cycle without fixed points. **D still has correctly matched V.** C−D therefore tests correct pairing inside the relative term, conditional on already having view-matched supervision.

R introduces an extra coupling of teacher information already supplied through V. Perfect per-view distribution matching makes R zero. It should not be described as new teacher information or as proof of a new learning principle.

Exact equations, permutations and implementation are in [view-transfer methods](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VIEW_TRANSFER_METHODS.md) and [final-test methods](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_TEST_METHODS.md).

## 6. Development results before the final test

Every validation class contains ten photographs, so accuracy and macro recall coincide there.

| Arm | Seed 17 | Seed 29 | Seed 43 | Three-seed mean |
| --- | ---: | ---: | ---: | ---: |
| A — Ordinary KD | 87.3529% | 89.9020% | 88.0392% | 88.4314% |
| B — View matched | 91.2745% | 93.2353% | 92.1569% | 92.2222% |
| C — Relative | 92.7451% | 93.4314% | 92.7451% | 92.9739% |
| D — Disrupted | 92.5490% | 93.5294% | 92.6471% | 92.9085% |

B improved A in all three seeds. C added 15, 2 and 6 correct photographs over B. C exceeded D by only 2, -1 and 1 net correct decisions.

These results selected and developed the method. They were not independent confirmation because the same validation set had already informed several stages of work.

The twelve selected checkpoints were then frozen. We did not choose new epochs, replace seeds, refit heads or ensemble using the final-test outcomes.

## 7. Final-test results

### What was evaluated

The final test evaluated **only the twelve selected A/B/C/D checkpoints**, across seeds 17/29/43, on the same 6,149 official test photographs.

There were **73,788 checkpoint–photograph predictions**, all sealed before label-based scoring. This is 6,149 photographs evaluated by twelve models, rather than 73,788 independent photographs.

The original supervised Compact, overview-only model, rejected coverage/fusion variants and DINO teacher were **not final-test arms**. The final result therefore directly establishes comparisons within A/B/C/D. It does not supply a final-test score for the supervised Compact or DINO.

### Every seed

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


Macro recall averages class recalls equally and is the primary metric. Overall accuracy weights photographs equally and is secondary. Because class supports differ, 91.69% macro recall is not interchangeable with 89.43% overall accuracy.

### All four planned contrasts

Differences are candidate minus reference, in percentage points. Macro intervals below are the frozen 98.75% individual basic-bootstrap intervals for the four-comparison family. Accuracy intervals are descriptive 95% intervals.

| Contrast | Mean Δ macro (pp) | Macro interval (pp) | Mean Δ accuracy (pp) | 95% accuracy interval (pp) | Corrections / regressions / net (seed–photo records) |
| --- | --- | --- | --- | --- | --- |
| B-A | +4.3956 | [+3.6805, +5.1030] | +4.1470 | [+3.6828, +4.6168] | 1,182 / 417 / +765 |
| C-A | +4.8712 | [+4.1566, +5.5825] | +4.5970 | [+4.1229, +5.0662] | 1,215 / 367 / +848 |
| C-B | +0.4756 | [+0.1001, +0.8439] | +0.4499 | [+0.1892, +0.7047] | 341 / 258 / +83 |
| C-D | +0.1764 | [-0.0692, +0.4194] | +0.0488 | [-0.1138, +0.2114] | 125 / 116 / +9 |


Corrections and regressions here are **seed–photograph records**. They pool three evaluations of the same photographs.

The important interpretations are:

- **B−A:** a substantial supported gain for the complete addition of view supervision.
- **C−A:** a supported gain for the full recipe, which includes both V and R.
- **C−B:** a smaller supported incremental gain from adding R to B. The three seed macro gains are +0.0773, +0.4983 and +0.8513 points.
- **C−D:** insufficient separation for the intended pairing-specific explanation. One seed favors D; the adjusted interval includes zero.

C−B produces 341 corrections and 258 regressions, net +83 correct seed–photograph records. A positive average does not make the change harmless for every case.

### How broadly the class results improved

The following is a descriptive calculation for this review from the retained canonical JSON. We compare each class's recall averaged across the three seeds; all classes have positive support.

| Contrast | Class means improved | Class means worsened | Class means tied |
| --- | ---: | ---: | ---: |
| B−A | 86 | 5 | 11 |
| C−A | 86 | 6 | 10 |
| C−B | 41 | 28 | 33 |
| C−D | 30 | 23 | 49 |

These are not 102 separate significance tests or newly discovered confirmed subgroups. The complete [class appendix](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_TEST_CLASSES.md) retains every class and seed. The source for this calculation is [canonical metrics](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/retained/test/run/canonical.json); no images or models were reopened.

### Fixed overlap sensitivities

Known exact-byte and perceptual-candidate relations were documented before final outcomes. We reported all three predetermined populations from the same predictions.

| Population | Photographs | A macro | B macro | C macro | D macro | C−B macro |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Canonical | 6,149 | 86.8187% | 91.2143% | 91.6900% | 91.5136% | +0.4756 pp |
| Exact sensitivity | 6,145 | 86.8319% | 91.2096% | 91.6935% | 91.5171% | +0.4839 pp |
| Candidate sensitivity | 6,111 | 86.8758% | 91.2851% | 91.7658% | 91.5810% | +0.4807 pp |

All populations retain all 102 classes. B−A, C−A and C−B retain positive mean and all-seed directions in both sensitivities. C−D does not meet that directional robustness rule.

The exact subset removes four predetermined IDs. The candidate subset removes those plus 34 flagged endpoints. A perceptual flag is not a confirmed duplicate, and removing recorded candidates does not certify independence.

### What the uncertainty means

The protocol used 20,000 paired within-class cluster bootstrap replicates per population. Known exact test-only duplicate pairs were kept together. Each draw was shared across all arms and seeds.

The analysis keeps the twelve fitted models fixed. Its intervals are conditional on those models, the class population and the stated dependence assumptions. They do not capture all possible training-seed variation or unknown repeated physical subjects.

No minimum practically important difference or equivalence margin was declared. Passing a positive-direction rule does not decide whether a 0.48-point gain is practically valuable. An interval crossing zero does not prove equivalence.

All numerical details and sensitivity intervals are in [full final-test findings](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_TEST_FINDINGS.md).

## 8. Speed, memory and deployment evidence

The teacher is absent from all student inference paths. A/B/C/D use the same architecture, views and prediction formula, so the training objectives add no inference component.

There is already a useful historical same-host DINO comparison. On 100 fixed training photographs, after ten warm-ups, the earlier study recorded:

| Recognizer, earlier DINO study | Forward p50 / p95 | Complete pipeline p50 / p95 | Peak allocated GPU memory |
| --- | ---: | ---: | ---: |
| Original Compact, seed 29 | 8.676 / 8.993 ms | 27.130 / 28.586 ms | 62.24 MiB |
| DINOv2 recognizer | 14.843 / 14.909 ms | 26.102 / 27.487 ms | 399.48 MiB |

The pipeline included reading/hash checks, image decoding, preprocessing, transfer and forward execution. It excluded loading, network upload, UI and service concurrency.

DINO's forward was slower and its allocated memory higher in this measured setting. Its one-view preprocessing offset the forward disadvantage in full-pipeline time. These records do not support a blanket claim that Compact is faster end to end.

The later view-transfer study measured all final student variants: forward medians about 6.325–6.365 ms, pipeline medians 21.69–23.76 ms, and 98,816,000 allocated bytes per checkpoint. That was another run; it is not a direct same-host comparison with the earlier DINO measurement. The final test also recorded operational pass timings, which are not batch-one deployment latency.

**Correction to the earlier chat advice:** it was too broad to say a latency/memory comparison was wholly missing. The earlier DINO-versus-original-Compact comparison exists. What remains missing is a direct comparison of DINO with the final A/B/C/D checkpoints under one common measurement protocol, if we want to make that particular efficiency claim.

Sources: [DINO findings](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_DINOV2_FINDINGS.md) and [view-transfer findings](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VIEW_TRANSFER_FINDINGS.md). No new timing benchmark was run for this review.

## 9. Problems encountered and how we handled them

### Resolved engineering problem: numerical reproduction

The first evaluation wrapper reproduced all 12,240 validation labels, but two internal detail scores exceeded the original tolerance. We kept that attempt as a failure and did not use label agreement to waive the numerical gate.

The wrapper had reset every parameter's gradient flag to false. A controlled comparison on the two affected batches showed:

| Execution path | Parameter metadata | Detail projection operation | Recorded outputs |
| --- | --- | --- | --- |
| Original parent | Original partial flag map | Flattened matrix multiplication | Exact reference match |
| Failed evaluator | All flags false | Batched matrix multiplication | Reproduced the two violations |
| Repaired evaluator | Original map restored by parameter name | Flattened matrix multiplication | Exact reference match |

Evaluation and inference mode remained active in every path. Restoring the metadata did not enable gradient recording or training; model-state digests were unchanged.

Evaluator v2 preserved and checked the exact map by parameter name. The complete twelve-checkpoint replay subsequently reproduced all 12,240 labels and all **3,745,440 score scalars exactly**, under the unchanged tolerance:

    abs(actual − reference) ≤ 1e−5 + 1e−5 × abs(reference)

The final-test host passed the same prerequisite before test execution. We did not retrain, change the reference outputs or loosen the tolerance.

This establishes reproduction in the tested runtime. It does not guarantee bitwise equality on arbitrary hardware/software.

Sources: [controlled diagnosis](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_PARITY_COMPATIBILITY_FINDINGS.md) and [full repaired replay](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VALIDATION_REPLAY_V2_FINDINGS.md).

### Resolved operational problem: preservation took longer than inference

The final result archive transferred slowly. We completed and checked the Mac copy before one Stop of instance 56274021. The original final-test payload contains 124 files / 598,973,649 bytes; the compressed archive is 252,039,073 bytes.

Every destination count, size and SHA-256 was checked. The provider was independently observed Exited/Stopped at 18:12:48 UTC on 16 October, or 02:12:48 Shanghai on 17 October. Reports were written after shutdown.

The user was subsequently told deletion was safe after a fresh Mac check. This review does not claim that a provider Delete was observed.

## 10. Scientific problems and evidence gaps still open

| Issue | What the evidence currently says | What a stronger claim would require |
| --- | --- | --- |
| Pairing mechanism | C−D is small, one seed is negative, and its interval includes zero | A separately justified mechanism study; current results cannot be rewritten as a positive control result |
| Originality | Ordinary KD and corresponding-view supervision are established; R has a modest measured increment | Focused comparison of the actual equations and setup with closest prior work |
| Strongest baseline | A is a matched ordinary-KD baseline within the frozen recipe | Broader baseline work if we claim superiority over optimized small-model training |
| Original supervised final-test comparison | Supervised Compact improved less in development; it was not a final-test arm | A separately documented comparison if that final-test claim is required; the test is now exposed |
| Teacher final-test comparison | DINO achieved 99.6078% on selected validation, and was not tested in this final queue | A separately scoped teacher test comparison before claiming a final-test teacher–student gap |
| Practical value of R | C−B is supported but averages only +0.4756 macro points | A declared application requirement or practical-effect criterion; none should be invented retrospectively |
| Harmful changes | C−B has 258 regressed seed–photo records and 28 class means worsen | Review the full class/case evidence before any application decision |
| Teacher crop quality | Regions match geometrically but may lose identifying information; crop-label quality was not adjudicated | Training-data analysis if this becomes the next scientific question |
| Dataset dependence | Known overlaps were addressed through fixed sensitivities; unknown subjects remain | New evidence about subjects or a separately approved independent population |
| Pretraining advantage | Both systems rely on broad pretrained representations; DINO provenance includes a Flowers training-split retrieval role | Explicit disclosure and appropriately limited claims; small downstream label counts do not erase pretraining |
| Efficiency and deployment | Historical costs exist; student deployment structure is unchanged | Direct final-model costs, loading/service behavior and a deployment decision if required |
| Application transfer | This is flower-category recognition; the tomato demo was unchanged | Separate evidence for disease recognition or field deployment |

A benchmark result on one dataset does not establish field generalization or the best possible recognizer. Official labels were accepted without new adjudication.

The test has now been scored. It can no longer serve as untouched confirmation for a method revised in response to these outcomes. Any added comparison or future study must describe that exposure honestly.

## 11. What we can currently write

A defensible empirical statement is:

> Under the declared low-label Flowers 102 protocol, corresponding-view DINO supervision improved the selected Compact students over ordinary distillation on the official final test. Adding the fixed relative objective yielded a smaller incremental improvement across the three selected seeds, while the disrupted control did not establish the intended pairing-specific explanation.

This statement preserves the useful positive result and the unresolved control. It should be accompanied by the exact effect sizes, harms, conditional uncertainty and data limitations.

The current evidence does not support “a proven new correspondence mechanism,” “a novel algorithm established by accuracy,” “teacher-level student recognition,” “state of the art,” or “faster than DINO in every deployment.”

A literature-based originality assessment is still needed. This review compiles existing project evidence; it is not a fresh comprehensive literature search.

## 12. Questions for your review

You can mark each item **keep / change / add / remove**.

1. **Project contribution:** Is the intended FYP contribution a controlled empirical improvement, or does it require a clearly new learning method?
2. **Relative term:** Is its approximately half-point final-test increment worth retaining as the research candidate, given the unresolved pairing control?
3. **Baseline scope:** Do we need a directly measured original-supervised-Compact final-test comparison for the claims we want to make?
4. **Mechanism scope:** Should the current explanation remain limited to an empirical recipe gain, or is a separately designed mechanism study necessary?
5. **Efficiency scope:** Are the existing measurements enough for the report's limited cost claims, or is a direct final-student/DINO benchmark important?
6. **Generalization scope:** Is the single Flowers benchmark appropriate for the approved project, with tomato retained as a separate historical application?
7. **Deliverable:** Should the next output be a focused contribution/related-work brief, a report chapter, or a separately specified additional comparison?

These are decisions for review, not changes already made. No additional experiment or paid execution is started by this document.

## 13. Detailed files and verification status

For checking the evidence:

- [Final-test findings: all seeds, populations and contrasts](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_TEST_FINDINGS.md).
- [Final-test methods: exact math, inference, statistics and runtime](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_TEST_METHODS.md).
- [Final-test class appendix: all 102 classes and all seeds](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_TEST_CLASSES.md).
- [View-transfer training methods](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VIEW_TRANSFER_METHODS.md).
- [Ordinary-distillation comparison](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_DISTILLATION_FINDINGS.md).
- [DINO teacher and original cost comparison](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_DINOV2_FINDINGS.md).
- [Mac custody receipt](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/mac-readback.json), [local outcome audit](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/local-outcome-audit.json), and [final report/byte checks](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_test_56274021_20261017/closeout-verification.json).

This review was compiled by Main from retained reports and saved JSON. The new class-direction summary uses only saved counts. No real image, feature, tensor or model was executed on the Mac.

Main self-review checks the numerical summaries, stage boundaries, validation/test distinction, harmful outcomes, resolved reproduction failure and remaining claim limits. This is not independent-person acceptance. Human review, student understanding, authorship and institutional requirements remain.

Affected rubric criteria: experimental design, implementation depth, results/discussion, reproducibility, critical interpretation and writing.

Files changed by this review milestone: this new review, its verification receipt and compact record/navigation updates. Existing experiment outputs, checkpoint bytes, original result reports, protocol and tomato demo remain unchanged. Next handoff: your review of the questions in Section 12.

