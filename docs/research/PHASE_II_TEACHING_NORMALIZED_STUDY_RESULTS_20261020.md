# Completed teaching-policy study: no demonstrated adaptive benefit

2026-10-20 09:22:50 UTC. Execution, terminal evidence and unique off-instance custody are complete. The predeclared scientific benefit hurdles are not met. Random has the highest descriptive fixed-update mean; no statistically established Random superiority or general absence of interaction is claimed. Flowers is development evidence, not novelty, semantic complementarity, a new-task result or independent test confirmation.

[Main terminal audit](../../outputs/preservation/teaching_normalized_study_56653769_20261019_retain4fix1/payload/run/main-terminal-audit.json) · [native assessment](../../outputs/preservation/teaching_normalized_study_56653769_20261019_retain4fix1/payload/run/run/study/assessment.json) · [custody proof](../../outputs/preservation/teaching_normalized_study_56653769_20261019_retain4fix1/custody-proof.json)

## Fixed-update recognition

Same 1020 validation photographs per run, ten per class; accuracy equals macro recall because the development set is balanced. Mean and sample SD summarize three seeds, not uncertainty over all future training seeds.

| Policy | Seed 17 (%) | Seed 29 (%) | Seed 43 (%) | Mean ± sample SD (%) | Mean NLL |
|---|---:|---:|---:|---:|---:|
| Random | 90.980 | 91.176 | 90.784 | 90.980 ± 0.196 | 0.321463 |
| Additive | 90.784 | 91.078 | 90.196 | 90.686 ± 0.449 | 0.324206 |
| Nested | 90.490 | 90.686 | 90.784 | 90.654 ± 0.150 | 0.326136 |
| Cubic | 90.980 | 91.078 | 90.490 | 90.850 ± 0.315 | 0.322592 |

| Comparison | Mean delta (pp) | Nominal 95% interval (pp) | Adjusted lower bound (pp) | Predeclared hurdle |
|---|---:|---:|---:|---|
| Nested − Additive | -0.033 | [-0.458, 0.392] | -0.490 | Not met |
| Nested − Cubic | -0.196 | [-0.588, 0.163] | -0.621 | Not met |
| Nested − Random | -0.327 | [-0.686, 0.033] | -0.719 | Not met |

## Cost-matched recognition

Each learned endpoint is compared with the original random continuation's checkpoint immediately before its own standalone-time budget is exceeded. All nine budgets matched; none was missing or unmatchable. Positive deltas favor the learned policy.

| Comparison | Mean delta (pp) | Nominal 95% interval (pp) | Adjusted lower bound (pp) | Predeclared hurdle |
|---|---:|---:|---:|---|
| Additive − budget-matched Random | -0.098 | [-0.523, 0.327] | -0.556 | Not met |
| Cubic − budget-matched Random | 0.098 | [-0.327, 0.523] | -0.392 | Not met |
| Nested − budget-matched Random | -0.065 | [-0.425, 0.294] | -0.458 | Not met |

Nested's mean delta is −0.065 pp with nominal interval [−0.425, 0.294] pp; its cost hurdle is not met. Cubic's small positive mean is not an established benefit and does not pass its hurdle. Cost controls were predefined and not selected using validation accuracy.

| Seed | Learned policy | Random checkpoint update | Budget (s) | Random predecessor (s) | Next update (s) | Residual (s) |
|---:|---|---:|---:|---:|---:|---:|
| 17 | Additive | 12604 | 6648.936047 | 6648.643358 | 6648.947324 | 0.292689 |
| 17 | Nested | 12802 | 6711.736460 | 6711.590384 | 6711.899631 | 0.146077 |
| 17 | Cubic | 12687 | 6674.753548 | 6674.549613 | 6674.863995 | 0.203935 |
| 29 | Additive | 12642 | 6552.556707 | 6552.554060 | 6552.865007 | 0.002646 |
| 29 | Nested | 12804 | 6604.818381 | 6604.518192 | 6604.836272 | 0.300189 |
| 29 | Cubic | 12789 | 6600.122331 | 6599.814395 | 6600.124152 | 0.307935 |
| 43 | Additive | 12789 | 6637.763763 | 6637.753395 | 6638.063862 | 0.010367 |
| 43 | Nested | 12633 | 6588.260053 | 6587.998716 | 6588.310016 | 0.261336 |
| 43 | Cubic | 12704 | 6610.939883 | 6610.869413 | 6611.182291 | 0.070470 |

## Measurement and selection gates

Only one of 2796 pooled episodes qualifies under the predeclared interaction rule: stage fractions are 1/756, 0/1020 and 0/1020, versus the required 20% in each stage; one distinct qualifying anchor versus 30 required. The numerical floor is 1e-8. Measurement therefore fails the positive hurdle; this does not prove interactions cannot exist under another design.

Nested shadow selection improves regret against Additive in all three seeds (mean gain 8.944718e-7), satisfying that contrast. It does not satisfy the Cubic contrast: seed gains 6.646585e-7, -8.004745e-8, -1.601920e-7; mean 1.414730e-7, below 5% of mean utility range 4.083848e-6. Overall selection fails. Selection improvements are not recognition gains. All fixed-recognition comparisons and the nested cost comparison fail their positive hurdles; overall all_hurdles_passed is false.

## Methods and audit provenance

The frozen R/A/N/C × 17/29/43 design completed 60 epochs and 5100 real updates per fixed run (61,200 total), with batch 12, 233 feedback episodes and 13 curve epochs per trajectory. Retained four seed-17 runs were restored and challenged sequentially on CUDA; eight seed-29/43 trajectories were fresh. Matched initialization, 148 parameter/gradient tensors, 296 optimizer moments, full learner/optimizer/RNG receipts, endpoint and budget-checkpoint sizes/SHA, saved episode bindings and cost arithmetic were checked. There were 2796 feedback episodes and 156 curve prediction sets. No new teacher forward or test-image access occurred.

The three original random continuations finished at 17: 12803 total updates; 29: 12805 total updates; 43: 12790 total updates. Each stopped during epoch 151, below the 200-total-epoch cap; the stored loop counter 152 is not an additional trained epoch. They added 23,098 updates: 84,298 logical updates including retained work, or 63,898 newly executed here. All nine learned-budget comparisons satisfy random predecessor cost ≤ learned budget < next-update cost, with verified saved checkpoints. Continuations include their fixed-random costs cumulatively and must not be added again to the corresponding fixed costs. Diagnostic costs are reported separately; standalone cost is shared teacher/preparation plus non-diagnostic buckets. This is time accounting, not a price or end-to-end operational savings claim.

Main reran the exact source-pinned frozen JSON/NumPy reductions without training or tensor deserialization, capturing the result in memory rather than overwriting assessment.json. An audit-reader residual-field mismatch and sorted-JSON object order were diagnosed; restoring the runner's explicitly required R/A/N/C-by-seed execution order made the complete assessment exactly equal. This is a Main post-hoc rerun of the same implementation, not an independent algorithmic or human review. Earlier separate fixed-endpoint arithmetic checks remain retained. The complete live-memory and registered-worker/stage receipts also reconcile.

Paired inference uses 10,000 within-class photograph bootstraps with seed 20261017, carrying the three trained-seed outcome vector together. Intervals are conditional on these three trained seeds. The adjusted one-sided lower percentile is 0.05/3 within each three-comparison family; nominal two-sided 95% intervals are shown separately. No inference treats 3060 image-seed outcomes as 3060 independent photographs.

Historical failed attempts remain failures and are separately bound in recovery-failure-history.json. The old 4972-update random29 partial has no proven exact-resume state or complete failed CostBook; no residual cost is inferred. The historical wall envelope contains completed trajectories and must not be added to their closed physical costs. No completed training, teacher extraction, launch, stage, engineering test or old custody was replayed.

## Terminal preservation

Instance 56653769: native/controller/supervisor exit complete/0/reaped; both registered generations and all four original PIDs freshly absent, with the exact original boot/provider/GPU identities and no GPU compute process. The provider was still Running; no provider action was issued. ROOT, sealed OPS, all 123 INCOMING files, directions, prerequisites, logs, failure history and Main audit are preserved in one unique archive.

Approved off-instance storage: `outputs/preservation/teaching_normalized_study_56653769_20261019_retain4fix1`. Archive: 1282410762 bytes; SHA-256 `b7b622b6c1c042fb985a0318b2b36166b43380973e4aeb92d70303344ea785d2`. Payload: 6196 files / 3635320631 bytes; 6197 archive members; 6197 closed-file readbacks; 5890 strict JSON files and 184567 strict JSONL rows. Inventory SHA-256 `2b8b2285b12626f7a99885154bdb027faa754a38198c5c353430d927b1fdc48c`; custody-proof SHA-256 `c974a4bfa6e86337dd326e4cc3359fc4b08bca1d0a93b1276eac53cf016a6d8d`. Archive and every extracted member were size/SHA checked once by the bound byte-custody verifier. Mac storage is opaque bytes only: no model, image, feature or tensor deserialization. Old failed attempts retain their earlier separate custody and were not copied again.

## Scope, contribution and handoff

Readiness: share with caveats within the audited development-study scope; independent human scientific and submission review remain required.

Affected rubric: implementation depth, experimental design, reproducibility, quantitative evaluation and honest scientific interpretation. Main performed final integration, JSON/byte audits, preservation and records; existing production/repair owners remain credited in their frozen implementation and combined internal review records. Internal AI checks are not independent human/scientific approval.

Assumptions: frozen labels/splits, source-pinned algorithms and recorded cost categories govern this comparison. Limits: one development dataset, three trained seeds, repeated photographs, no new independent test; execution correctness is separate from positive measurement/selection/recognition/cost findings. The study does not authorize a new experiment or default-policy promotion.

Changed files: final result report plus checkpoint, status, next actions, handoff, assignment, contribution, weekly, registry and findings/methods/classes record heads. Source, protocol, models and datasets are unchanged. Self-review: all twelve fixed endpoints, all three original continuations, all nine budget brackets, complete frozen assessment equality, clean registered terminal and strict byte custody have explicit receipts. Human academic/submission review remains required.

Next handoff: review these negative/conditional findings, then undertake the already deferred tomato–Flowers documentation integration. New experiments, test access, storage purchases and future provider lifecycle decisions remain separate gates. The same completed-study heartbeat was deleted after verified custody and report handoff (app deleteStatus: deleted).

20 October17:32Shanghai compute-closeout addendum: the GPU was initially left Running at the above handoff. The Initiator then explicitly confirmed Stop and clarified that avoiding repeated Stop/Start cycles is not a blanket shutdown ban. With verified off-instance custody and inventory notification already complete, Main checked exact original identity/clean closure/empty GPU and issued one Stop at17:31:12. HTTP200/success=true was followed by independent refreshed-provider UI confirmation of exact56653769 Inactive with Start instance. No Destroy/restart/retry; instance and disk remain, and storage charges may continue. [Stop confirmation](../../outputs/phase_ii/teaching_host_56653769_20261019/stop-after-study-20261020/stop-confirmed.json). Scientific results and preserved archive bytes are unchanged.
