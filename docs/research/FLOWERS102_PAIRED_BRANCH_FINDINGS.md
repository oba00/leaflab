# Flowers 102: where Compact gains and loses

15 October 2026 · Saved validation predictions only · No new model execution

**The branch evidence supports investigating fusion—but not claiming it will improve accuracy.** Full Compact gains more correct answers than it loses against overview-only. Within Full Compact itself, some final errors discard a correct branch answer, while many successful predictions already depend on combining disagreeing branches.

## 1. Full Compact versus the separately trained overview-only model

Each column compares the same 1,020 validation photographs. These are separately trained systems, not an ablation of an internal branch at inference time.

| Outcome | Seed 17 | Seed 29 | Seed 43 |
| --- | ---: | ---: | ---: |
| Both correct | 811 | 809 | 793 |
| Overview wrong → Compact correct | 72 | 93 | 88 |
| Overview correct → Compact wrong | 36 | 31 | 32 |
| Both wrong | 101 | 87 | 107 |
| **Net additional correct answers** | **36** | **62** | **56** |
| **Net accuracy gain** | **+3.53 pp** | **+6.08 pp** | **+5.49 pp** |

The full pipeline introduces **31–36 losses** while gaining **72–93 correct answers** per seed. This is not simply a system that adds detail without changing existing successes.

Across all three seeds, 706 photographs stay in the both-correct group, 15 stay gained, three stay lost, and 47 stay both-wrong. The remaining 249 change group across seeds. These are descriptive stability counts, not independent replications of photographs.

## 2. Same-checkpoint branch analysis

**The needed outputs already exist.** All 3,060 Full Compact prediction records contain overview logits, detail logits, class-dependent attention and final probabilities. No GPU replay was needed. Saved final probabilities agree with the declared 50:50 probability fusion; maximum reconstruction difference is below 2.2 × 10⁻⁷.

| Within each Full Compact checkpoint | Seed 17 | Seed 29 | Seed 43 |
| --- | ---: | ---: | ---: |
| Overview correct; detail and final wrong | 22 | 12 | 21 |
| Detail correct; overview and final wrong | 24 | 18 | 15 |
| **Final wrong despite a correct branch** | **46** | **30** | **36** |
| Both branches and final wrong | 91 | 88 | 103 |
| Final correct despite at least one wrong branch | 130 | 149 | 129 |
| Both branches and final correct | 753 | 753 | 752 |

The bold subtotal is the sum of the first two rows; do not count it twice.

- **A fusion opportunity exists:** a branch has the correct answer in 25–34% of final errors.
- **There is useful behavior to preserve:** the current fusion is correct in 129–149 cases despite at least one wrong branch. In six seed–photo records, fusion is correct even though neither branch's top label is correct.
- **Fusion is not the whole problem:** 66–75% of final errors have both branches wrong. The counts above do not establish whether another weighting could recover them from lower-ranked scores.
- The full model's internal overview branch gets 855/850/840 correct, unlike the separately trained overview-only model's 847/840/825. Substituting one for the other would give the wrong diagnosis.

These are observed output patterns, not proven causes, an attainable accuracy forecast, or evidence that an automatic gate can identify the correct branch.

## 3. Visual checks included successes and failures

Inspected eight existing validation originals: two distinct classes from each group that remains stable across seeds. Selection was hash-ranked and recorded before viewing, not chosen to tell a preferred story. See the [eight-photo panel and observations](../../outputs/flowers102/paired_audit_20261015/visual-panel.md).

The cases include a useful detail-led correction, correct overview answers overridden in some seeds, and a clear foreground flower still missed by both branches. They do **not** support a universal “background clutter” explanation. One preserved-success photograph contains visible taxonomic text; this is a possible shortcut risk, not evidence the model used it. No labels or splits were changed.

The panel shows original photographs—not claimed recovered historical model-input tensors or attention explanations. It is illustrative, not a prevalence estimate or expert botanical adjudication.

## 4. Next experiment to prepare

Keep **accuracy as the primary objective**, with class-balanced recall and per-class regressions reported. Do not switch to an efficiency claim after seeing results.

The evidence now justifies preparing this focused comparison:

1. **Unchanged full Compact:** existing 50:50 fusion.
2. **One calibrated fixed fusion weight:** the simple global-adjustment control.
3. **Image-dependent fusion:** changes only the overview/detail balance.

Use the same frozen backbone, checkpoints and ten views. Give the fixed and adaptive alternatives the same fitting/calibration information, and require the adaptive version to beat both controls while reporting corrections and regressions. No weight sweep, gate training or candidate performance result has been produced in this audit.

Before implementation/run release, freeze the gate inputs/capacity, fitting and selection roles, metrics and test protocol. The existing validation set already selected the baseline checkpoints; subdividing or cross-fitting its scores cannot turn it into independent confirmation. Keep the 6,149 test outcomes closed until the candidate and duplicate-handling policy are frozen. Any later GPU use needs separate authorization.

## Verification and limits

The analysis checked retained input hashes, exact image-ID/label joins, 102 classes × ten validation images, checkpoint identities, saved metrics, branch shapes/attention normalization and the fusion formula. An independent set-based calculation reproduced all paired and branch counts. No tensors/models were loaded, no downloads or provider actions occurred, and the tomato demo is unchanged.

Evidence: [machine-readable audit and all case IDs](../../outputs/flowers102/paired_audit_20261015/paired-branch-audit.json), [reproducible JSON-only analysis](../../outputs/flowers102/paired_audit_20261015/analyze.py), [original audited run](../../outputs/research_notes/2026-10-15_leaflab_flowers102_execution.md).

Main-only self-review, not independent-person approval. Rubric contribution: experimental results/discussion, reproducibility and evidence-led technical design—not established novelty. Files added: analysis, JSON findings, visual notes and this report; current project records updated without changing historical source/results. Next handoff: a bounded fusion-comparison design for review, not an automatic training or test release.
