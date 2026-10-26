# Ordinary DINO distillation improves Compact on Flowers 102 validation

16 October 2026 · Main Supervisor · Completed comparison, verified Mac backup, GPU stopped.

## Executive summary

**The selected ordinary-distillation setting improved mean validation accuracy from 86.76% to 88.43%, a gain of 1.67 percentage points, without changing Compact’s inference architecture.** It beat the freshly trained, matched supervised baseline in all three seeds. The gains were uneven: **one, 32 and 18 additional correct photographs**, respectively.

This is a useful small-model training result, not the large teacher’s performance transferred in full. Across the three evaluations, the selected student corrected **161** baseline errors but introduced **110** new errors. Mean class recall improved for **41 classes**, worsened for **24**, and tied for **37**. These are repeated decisions on the same 1,020 development photographs, not 3,060 independent photographs.

All 15 planned fits finished and passed native and saved-result audits. The complete unique results are independently verified on the Mac. Instance **56172914** was stopped once; the provider independently showed **Exited / Stopped**. It was not deleted. The tomato demo and protected test remain unchanged.

**Interpretation:** the stronger teacher can improve the small recognizer under this declared recipe. Ordinary knowledge distillation is established work, however, and this validation-selected gain is not yet independent confirmation or a novel contribution.

## 1. What we did

We trained five conditions using each of three seeds, 17, 29 and 43:

- A fresh supervised Compact control, trained from the retained ImageNet initializer and new flower-classification heads.
- Four ordinary knowledge-distillation conditions combining the true training labels with the retained DINO teacher’s outputs: temperature 2 or 4, and distillation weight 0.25 or 0.50.

Within each seed, all five conditions shared the same initial parameters, training-photo order, optimizer settings, 20 epochs, batch size 12 and 1,020 official training photographs. We did not continue an old checkpoint or give only the candidate extra epochs.

The teacher’s training outputs were reconstructed from its retained features and selected linear classifier. Its large image encoder was neither loaded nor retrained. Only the 1,020 training IDs could supply distillation targets; no validation targets entered training.

At inference, every student still uses the original overview plus nine detail crops and the same equal overview/detail probability average. There is no teacher, routing gate, ensemble, new crop selection or additional inference branch. The exact objective, data handling and runtime are in the [methods report](FLOWERS102_DISTILLATION_METHODS.md).

## 2. Every condition and seed

All scores below are on the same **1,020 exposed validation photographs**, ten per class. Every fit completed all 20 epochs; “selected epoch” is the checkpoint chosen by maximum validation accuracy, with the earliest epoch winning a tie. Accuracy and macro recall coincide here because class counts are equal.

| Training condition | Seed | Correct /1,020 | Accuracy and macro recall (%) | Selected epoch |
|---|---:|---:|---:|---:|
| Supervised | 17 | 890 | 87.2549 | 20 |
| Supervised | 29 | 885 | 86.7647 | 8 |
| Supervised | 43 | 880 | 86.2745 | 13 |
| KD, T=2, α=0.25 | 17 | 896 | 87.8431 | 13 |
| KD, T=2, α=0.25 | 29 | 902 | 88.4314 | 17 |
| KD, T=2, α=0.25 | 43 | 893 | 87.5490 | 20 |
| KD, T=2, α=0.50 | 17 | 880 | 86.2745 | 14 |
| KD, T=2, α=0.50 | 29 | 901 | 88.3333 | 19 |
| KD, T=2, α=0.50 | 43 | 901 | 88.3333 | 19 |
| **KD, T=4, α=0.25** | **17** | **891** | **87.3529** | **15** |
| **KD, T=4, α=0.25** | **29** | **917** | **89.9020** | **10** |
| **KD, T=4, α=0.25** | **43** | **898** | **88.0392** | **15** |
| KD, T=4, α=0.50 | 17 | 882 | 86.4706 | 20 |
| KD, T=4, α=0.50 | 29 | 910 | 89.2157 | 18 |
| KD, T=4, α=0.50 | 43 | 890 | 87.2549 | 16 |

| Condition | Mean accuracy / macro recall (%) | Sample SD across seeds (pp) | Mean change versus matched supervised (pp) |
|---|---:|---:|---:|
| Supervised | 86.7647 | 0.4902 | — |
| KD, T=2, α=0.25 | 87.9412 | 0.4493 | +1.1765 |
| KD, T=2, α=0.50 | 87.6471 | 1.1887 | +0.8824 |
| **KD, T=4, α=0.25** | **88.4314** | **1.3190** | **+1.6667** |
| KD, T=4, α=0.50 | 87.6471 | 1.4139 | +0.8824 |

The declared rule selected **one shared setting, T=4 / α=0.25**, by summed correct predictions across the three seeds. We did not choose a different setting for each seed. Its total was 2,706 correct seed–photo decisions, versus 2,655 for supervised. Standard deviations describe these three fits; they are not confidence intervals for future photographs.

All four KD settings have higher means than the supervised recipe. Both weight-0.25 settings improve in every seed; both weight-0.50 settings lose accuracy in seed 17. The selected higher-temperature setting also has more between-seed variability than T=2 / α=0.25. These observations do not establish a universal temperature or weighting rule.

Source: retained [summary](../../outputs/preservation/flowers102_distillation_56172914_20261016/retained/run/summary.json), reconciled against all 15 saved prediction files in the [independent JSON readback](../../outputs/flowers102/distillation_56172914_20261016/independent-json-readback.json).

## 3. Which predictions changed?

A correction means supervised was wrong and KD was right on the same photograph and seed. A regression means supervised was right and KD was wrong. A net gain alone would hide the regressions.

| KD setting | Seed | Corrections | Regressions | Net correct | Accuracy change (pp) |
|---|---:|---:|---:|---:|---:|
| T=2, α=0.25 | 17 | 43 | 37 | +6 | +0.5882 |
| T=2, α=0.25 | 29 | 37 | 20 | +17 | +1.6667 |
| T=2, α=0.25 | 43 | 46 | 33 | +13 | +1.2745 |
| T=2, α=0.50 | 17 | 40 | 50 | −10 | −0.9804 |
| T=2, α=0.50 | 29 | 46 | 30 | +16 | +1.5686 |
| T=2, α=0.50 | 43 | 55 | 34 | +21 | +2.0588 |
| **T=4, α=0.25** | **17** | **45** | **44** | **+1** | **+0.0980** |
| **T=4, α=0.25** | **29** | **56** | **24** | **+32** | **+3.1373** |
| **T=4, α=0.25** | **43** | **60** | **42** | **+18** | **+1.7647** |
| T=4, α=0.50 | 17 | 47 | 55 | −8 | −0.7843 |
| T=4, α=0.50 | 29 | 56 | 31 | +25 | +2.4510 |
| T=4, α=0.50 | 43 | 52 | 42 | +10 | +0.9804 |

For the selected setting, **161 corrections − 110 regressions = 51 net correct decisions**. Seed 17 is nearly a tie: 45 corrections are offset by 44 regressions. It would be misleading to describe all three seeds as showing a similarly strong gain.

The [native audit](../../outputs/preservation/flowers102_distillation_56172914_20261016/retained/run/audit.json) retains every corrected/regressed image ID and every class breakdown. A separate standard-library calculation reproduced all 12 paired comparisons; no images were reopened for this analysis.

## 4. The improvement is not uniform across classes

For selected T=4 / α=0.25, mean recall across seeds improves in **41 classes**, declines in **24**, and is unchanged in **37**. The overall macro-recall gain is therefore positive, but it does not mean every flower category becomes easier to recognize.

Examples of the largest observed changes follow. Labels are the frozen zero-based class indices, not newly inferred botanical names. Counts pool three evaluations of the same ten photographs per class.

| Class index | Supervised correct /30 decisions | Selected KD correct /30 | Mean recall change (pp) |
|---:|---:|---:|---:|
| 84 | 22 | 29 | +23.3333 |
| 54 | 19 | 25 | +20.0000 |
| 95 | 16 | 22 | +20.0000 |
| 91 | 30 | 26 | −13.3333 |
| 10 | 20 | 17 | −10.0000 |
| 31 | 22 | 19 | −10.0000 |
| 53 | 27 | 24 | −10.0000 |
| 83 | 21 | 18 | −10.0000 |

The **[all-class Markdown appendix](FLOWERS102_DISTILLATION_CLASSES.md)** reports every class, all five conditions and each seed. These small class samples are descriptive. We did not visually diagnose the changed photographs, adjudicate labels, or establish why a particular category improved or worsened.

## 5. What happened to speed and model size?

The student architecture is unchanged: **1,114,194 parameters**, of which **953,474** were trainable. DINO is absent at inference. The measurement below uses each selected checkpoint on the same RTX 4090, batch one, 100 training photographs after ten warm-up observations.

“Pipeline” includes file decoding, hash checking, preprocessing, transfer and model forward execution; it excludes model loading, network upload and application UI time.

| Student | Seed | Forward median / p95 (ms) | Pipeline median / p95 (ms) | Peak allocated GPU memory (MiB) |
|---|---:|---:|---:|---:|
| Supervised | 17 | 7.051 / 7.194 | 38.054 / 40.516 | 94.24 |
| Selected KD | 17 | 7.075 / 7.233 | 38.824 / 40.800 | 94.24 |
| Supervised | 29 | 7.067 / 7.131 | 38.930 / 40.537 | 94.24 |
| Selected KD | 29 | 7.054 / 7.082 | 38.776 / 41.143 | 94.24 |
| Supervised | 43 | 7.053 / 7.084 | 35.880 / 38.447 | 94.24 |
| Selected KD | 43 | 7.055 / 7.085 | 38.630 / 41.187 | 94.24 |

The forward timings and allocated memory support **no added inference architecture cost**, not a claim that KD is faster. Pipeline times vary, and the measurements were sequential rather than randomized repeated performance trials. Allocated tensor memory is not total device/context memory. No new teacher timing was measured in this run.

Training fit time, including epoch validation and checkpoint writes, averaged 281.14 seconds for supervised and 286.50 seconds for selected KD. All 15 fits took 4,295.53 seconds in summed fit timers; the whole native worker plus final timing/audit finished roughly 72.4 minutes after release. This is observed execution evidence, not a cross-host speed benchmark. Exact observations are retained in [timing.json](../../outputs/preservation/flowers102_distillation_56172914_20261016/retained/run/timing.json).

## 6. What this establishes—and what remains unresolved

**Established within this development comparison:** ordinary teacher-output supervision can yield a better mean Compact result than the matched supervised recipe, with the same model and inference inputs. This is stronger evidence for useful transfer than a proposal based only on the teacher’s high accuracy.

**Not established:**

- Independent generalization. Teacher selection, student checkpoint selection and the four-setting KD selection all used the same exposed validation set. All 6,149 test images remained excluded.
- Equal family-level tuning opportunity. KD had four settings; supervised had one. All fits had matched training budgets, but this is not an equal-sized hyperparameter search between families.
- A universally strong gain. The selected seed-17 improvement is one photograph, 24 class means worsen, and three seeds are insufficient to characterize all training variability.
- Transfer of the teacher’s full recognition ability. The retained DINO teacher achieved 99.6078% on this validation population in the earlier study; selected students average 88.4314%. That is still an 11.1765-point gap, not parity.
- The best possible small-model recipe. We did not test longer training, augmentation, a wider supervised search, different students or feature-level losses.
- A new algorithm. This is ordinary output distillation, not the proposed view-conditioned discrimination-transfer mechanism. The latter has not been implemented or tested here.
- New independence guarantees. Prior duplicate candidates and the teacher’s broad-pretraining/Flowers retrieval-source limitations remain; see the methods report.

The new matched supervised counts were **890 / 885 / 880**. Historical retained original Compact counts were **883 / 902 / 881**. They are different executions, not interchangeable control observations. This report uses the fresh matched controls rather than selecting whichever historical baseline makes the gain larger. The best individual current KD run, 917/1,020, is also not the same claim as the three-seed mean.

## 7. Recommended disposition

Keep the DINO recognizer as the demonstrated high-accuracy system and retain ordinary KD as a measured small-student reference. The result supports the teacher-to-student direction, but it does **not** complete the proposed research contribution.

Any separately approved view-conditioned extension should have to beat this ordinary-KD reference and an appropriately matched view-distillation control at the same student deployment cost. The 1.67-point validation gain must not be rebranded as the gain of an untested custom mechanism. No new experiment, test release, checkpoint promotion or demo replacement was performed as part of this closeout.

## 8. Evidence, preservation and review status

- Native completion: 15 fits, selected and last checkpoints, optimizer/RNG recovery state, target reconstruction, prediction/metric checks and clean supervisor exit passed.
- Local verification: every payload’s byte count and SHA passed; 15,300 prediction records, all 15 class-confusion matrices and all 12 paired comparisons separately reconciled from JSON. There are only 1,020 distinct validation image IDs.
- Backup: **123 payload files**, **401,306,719 raw bytes**, compressed to **279,792,546 bytes**. Inputs and disposable runtime were not redundantly downloaded. [Mac custody receipt](../../outputs/preservation/flowers102_distillation_56172914_20261016/mac-readback.json).
- Compute: exact **56172914**, one Stop after the custody notification, independently **Exited / Stopped** by 01:32:30 UTC on 16 October. [Stop evidence](../../outputs/flowers102/distillation_56172914_20261016/stop-readback.json).

Affected rubric areas: controlled experiments, implementation, reproducibility, critical interpretation and attribution. Main performed implementation and self-review; separate arithmetic is an independent calculation, **not independent-person approval**. Human review and any required institutional AI-use disclosure remain necessary. No grade, completed-FYP or publication-readiness claim is made.

This milestone adds the findings, methods and class appendix, local reconciliation/custody/control receipts, and compact project records. It preserves prior studies and dirty edits. The next handoff is human review of these files, not an automatic training run.

Ordinary distillation is credited to Hinton, Vinyals and Dean’s [*Distilling the Knowledge in a Neural Network*](https://arxiv.org/abs/1503.02531). Teacher lineage and its earlier local measurements are documented in the [DINO findings](FLOWERS102_DINOV2_FINDINGS.md) and [DINO methods](FLOWERS102_DINOV2_METHODS.md).
