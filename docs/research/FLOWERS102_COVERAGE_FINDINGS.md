# Flowers 102: coverage weighting did not improve Compact

15 October 2026 · Completed 15-fit comparison · Validation results only

## Main finding

**Keep original full Compact as the baseline. Do not promote the coverage-aware candidate.**

Original Compact averaged **87.12%** validation accuracy. Aligned coverage weighting averaged **84.84%**, a loss of **2.29 percentage points**. It was worse than original Compact in all three seeds and did not improve on dense attention, shuffled coverage or learned position on average.

This is a completed negative result, not an unfinished run or a failed implementation. All 15 fits finished, checkpoint and metric audits passed, the full result bundle was verified on the Mac, and instance **56068662** was independently confirmed **Exited / Stopped**. It was not deleted. The tomato demo was not changed.

## What we tested

The question was whether overlapping detail crops cause repeated image areas to receive too much attention, and whether a geometric coverage prior improves recognition.

We kept the whole-photo view and nine detail crops. The candidate changes how detail features are aggregated, not which crops are taken. Five conditions were trained independently with seeds 17, 29 and 43:

| ID | Condition | What it tests |
| --- | --- | --- |
| A | Original full Compact | Strong existing baseline: one pooled descriptor per detail crop |
| B | Dense attention | Use spatial descriptors within every crop, without a coverage prior |
| C | Aligned coverage | B plus fixed weights derived from the actual overlap geometry |
| D | Shuffled coverage | Same weight values as C, assigned to different spatial slots |
| E | Learned position | B plus a trainable, class-shared positional bias |

Every fit used the same **1,020 training images**, **1,020 validation images**, **20 epochs**, **batch size 12**, and **1,700 optimizer updates**. Shared initial parameters and training-image order were matched within each seed. Each condition received its own fresh optimizer. A was freshly trained alongside B–E; we did not substitute an old result.

All **6,149 test images were excluded from this training package and run**. Validation also selected the checkpoint, so these numbers are development evidence—not independent test confirmation. Exact implementation and equations are in [Methods](FLOWERS102_COVERAGE_METHODS.md).

## Results across all seeds

Each cell is selected-checkpoint validation accuracy. Mean and sample standard deviation describe the three seeds; the standard deviation is not a confidence interval.

| Condition | Seed 17 | Seed 29 | Seed 43 | Mean | Seed SD |
| --- | ---: | ---: | ---: | ---: | ---: |
| A — Original | 86.57% | 88.43% | 86.37% | **87.12%** | 1.14 pp |
| B — Dense | 84.51% | 84.41% | 85.69% | 84.87% | 0.71 pp |
| C — Coverage | 85.00% | 84.41% | 85.10% | **84.84%** | 0.37 pp |
| D — Shuffled | 85.00% | 85.10% | 86.27% | 85.46% | 0.71 pp |
| E — Position | 84.51% | 83.73% | 86.67% | 84.97% | 1.52 pp |

There are ten validation images in each of the 102 classes. Consequently, macro recall—the unweighted mean of class recalls—equals accuracy here, apart from floating-point rounding. It does not provide a second independent success signal.

### Every completed fit

All fits completed epoch 20. “Selected epoch” is the earliest epoch with that fit's highest validation accuracy. The elapsed time includes the fit's training, validation and checkpoint work, not just GPU kernels.

| Condition | Seed | Correct / 1,020 | Selected epoch | Fit elapsed (seconds) |
| --- | ---: | ---: | ---: | ---: |
| A — Original | 17 | 883 | 19 | 318.01 |
| A — Original | 29 | 902 | 16 | 312.74 |
| A — Original | 43 | 881 | 10 | 324.71 |
| B — Dense | 17 | 862 | 9 | 321.02 |
| B — Dense | 29 | 861 | 17 | 320.76 |
| B — Dense | 43 | 874 | 10 | 331.53 |
| C — Coverage | 17 | 867 | 17 | 324.64 |
| C — Coverage | 29 | 861 | 13 | 328.85 |
| C — Coverage | 43 | 868 | 18 | 328.75 |
| D — Shuffled | 17 | 867 | 14 | 324.61 |
| D — Shuffled | 29 | 868 | 17 | 325.69 |
| D — Shuffled | 43 | 880 | 16 | 329.10 |
| E — Position | 17 | 862 | 10 | 324.81 |
| E — Position | 29 | 854 | 12 | 328.71 |
| E — Position | 43 | 884 | 20 | 328.05 |

E beat A by three correct answers in seed 43, but was substantially worse in the other two seeds. That single result does not justify promoting E or selecting seed 43 after seeing the results.

## Did the coverage mechanism add value?

The following differences always mean **C minus the named control**, in percentage points. Positive would favor coverage.

| Comparison | Seed 17 | Seed 29 | Seed 43 | Mean difference |
| --- | ---: | ---: | ---: | ---: |
| C − A: original Compact | −1.57 | −4.02 | −1.27 | **−2.29** |
| C − B: ordinary dense attention | +0.49 | 0.00 | −0.59 | **−0.03** |
| C − D: shuffled coverage | 0.00 | −0.69 | −1.18 | **−0.62** |
| C − E: learned position | +0.49 | +0.69 | −1.57 | **−0.13** |

What these controls establish:

- **The tested dense change was already worse than original Compact.** B averaged 2.25 points below A. Replacing one pooled descriptor per crop with many spatial descriptors did not help under this fixed recipe.
- **Adding coverage did not recover that loss.** C and B were almost equal on average, with one positive, one tied and one negative seed.
- **Correct geometric alignment did not outperform scrambling.** C never beat D in these three seeds. This does not establish that scrambling is inherently better, but it fails the intended alignment test.
- **Coverage was not better than a learned positional preference overall.** Two small gains against E were outweighed by seed 43's loss.

The comparison identifies where the proposed intervention failed to deliver a gain. It does **not** establish the internal cause—for example, whether dense descriptors are less discriminative, harder to optimize, or differently regularized. No new causal diagnosis is invented from accuracy alone.

## Corrections versus regressions on the same photographs

A correction means the control was wrong and C was correct. A regression means the control was correct and C was wrong. These are exact image-ID/hash/label joins, not comparisons of unrelated averages.

| Control | Seed | C corrects | C regresses | Net correct answers |
| --- | ---: | ---: | ---: | ---: |
| A | 17 | 50 | 66 | −16 |
| A | 29 | 31 | 72 | −41 |
| A | 43 | 49 | 62 | −13 |
| B | 17 | 65 | 60 | +5 |
| B | 29 | 61 | 61 | 0 |
| B | 43 | 45 | 51 | −6 |
| D | 17 | 58 | 58 | 0 |
| D | 29 | 56 | 63 | −7 |
| D | 43 | 51 | 63 | −12 |
| E | 17 | 62 | 57 | +5 |
| E | 29 | 69 | 62 | +7 |
| E | 43 | 49 | 65 | −16 |

Against A, C produced **130 corrections but 200 regressions across the three seed evaluations**, for a net loss of 70 answers. Those are repeated seed–image outcomes, **not 3,060 independent photographs**. The same 1,020 images appear in every seed.

Coverage therefore changes meaningful decisions, but more of those changes are harmful than helpful relative to the baseline. It is not simply the same predictions with a different confidence scale.

## Class-level outcome

After averaging recall across seeds, C improved on A for **20 classes**, tied for **33**, and worsened for **49**. Complete class-by-class values, all seeds, and paired image IDs are retained in the [JSON analysis](../../outputs/flowers102/coverage_56068662_20261015/findings-analysis.json).

For transparency, these are the five largest class-average losses and gains, sorted by difference with class ID breaking ties. IDs are the official one-based class IDs; retained model labels are zero-based. Each class has only ten distinct validation images, so these are descriptive, outcome-selected examples—not confirmed subgroups.

| Class ID | A mean recall | C mean recall | C − A |
| --- | ---: | ---: | ---: |
| 67 | 76.67% | 50.00% | −26.67 pp |
| 3 | 90.00% | 66.67% | −23.33 pp |
| 92 | 96.67% | 73.33% | −23.33 pp |
| 98 | 83.33% | 66.67% | −16.67 pp |
| 40 | 83.33% | 70.00% | −13.33 pp |
| 32 | 63.33% | 86.67% | +23.33 pp |
| 5 | 83.33% | 96.67% | +13.33 pp |
| 18 | 76.67% | 86.67% | +10.00 pp |
| 19 | 83.33% | 93.33% | +10.00 pp |
| 97 | 76.67% | 86.67% | +10.00 pp |

No photograph was newly inspected or relabeled during this report analysis. These counts do not identify a visual or labeling explanation.

## Execution and preservation

The unchanged queue completed without a native retry or dropped condition. The sum of recorded fit times was **4,871.98 seconds (81.20 minutes)**. Automatic native auditing then completed successfully. Peak PyTorch allocated memory was approximately **588 MiB for A** and **615 MiB for B–E**; these figures exclude some framework/driver memory and are not deployment memory requirements.

Every selected and last checkpoint, optimizer/RNG state, prediction file, history, log, packaged source and operator receipt was preserved. The independently verified archive contains **124 payload files / 739,854,726 raw bytes**, compressed to **394,581,347 bytes**. Its 125 members include the custody inventory. Public input images, initializer and installed runtime were not downloaded again.

The Mac verified every payload's size and SHA-256 and recomputed the JSON metrics. Native checkpoint tensors were audited remotely; no real image/model/tensor execution was performed on the Mac. After notification and verified custody, exact instance **56068662** was stopped once. A fresh provider-page read showed **Current Status: Exited / Intended Status: Stopped** by 10:14:46 UTC. The instance was not deleted, and the reports were written after compute stopped.

## Limits and conclusion

1. **This candidate failed its declared improvement test.** Neither better recognition than A nor an advantage attributable to aligned coverage was demonstrated.
2. **This does not invalidate Flowers 102 or Compact-first research.** It rejects this specific dense/coverage implementation under the frozen training recipe. The earlier overview-versus-full-Compact result remains separate and unchanged.
3. **Validation is not final confirmation.** The same validation images selected checkpoints and supported these comparisons. Three seeds measure some training variability, not independent dataset replication. No significance or generalization guarantee is claimed.
4. **Dataset limitations remain.** Prior CPU screening found no exact train–validation duplicate, but one near-duplicate candidate spans those splits. Other known overlaps involve the protected test set. Physical-subject independence and pretraining overlap are unknown; no split was silently changed.
5. **Mathematical correctness is not accuracy improvement.** The supplied coverage formula and generated tests do not prove universal duplicate invariance, exact CNN receptive-field correction, or a novel effective recognizer.

The appropriate outcome is to retain A, archive the negative comparison, leave the demo unchanged, and review these findings before authorizing another intervention. No automatic new run, hyperparameter sweep, test access or model promotion follows from this report.

## Evidence and self-review

- [Methods, equations and reproducibility](FLOWERS102_COVERAGE_METHODS.md)
- [Retained native tensor/metric audit](../../outputs/preservation/flowers102_coverage_56068662_20261015/retained/run1/tensor-audit.json)
- [Mac custody and independent JSON readback](../../outputs/preservation/flowers102_coverage_56068662_20261015/mac-readback.json)
- [Exact Stop record](../../outputs/preservation/flowers102_coverage_56068662_20261015/provider-stop.json)
- [Reproducible JSON-only analysis](../../outputs/flowers102/coverage_56068662_20261015/analyze_results.py) and [full derived values](../../outputs/flowers102/coverage_56068662_20261015/findings-analysis.json)
- [Execution history](../../outputs/research_notes/2026-10-15_leaflab_coverage_execution.md)

Rubric impact: controlled experimental design, implementation, evaluation, reproducibility and honest discussion of negative results—not a demonstrated new performance contribution. Main performed the numerical/source self-review; no separate-person review or institutional approval is claimed. Reporting changes are these two Markdown files, JSON-only analysis and compact project records; trained sources/results remain unchanged. Next handoff is the Initiator's review of the complete evidence.
