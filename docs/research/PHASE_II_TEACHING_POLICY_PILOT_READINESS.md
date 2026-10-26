# Phase II teaching-policy pilot — implementation and readiness

17 October 2026 · Main Supervisor · Source and generated-data verification only

## 1. Decision

The complete pilot runner is implemented, packaged and verified on generated CPU fixtures. It is ready for fresh, bounded native-host admission. No GPU was started, rented or contacted during this milestone. No real image was decoded, and no retained model, checkpoint or feature tensor was executed on the Mac. The package contains no test photographs.

This supersedes the **runner-not-yet-implemented** status in the historical prospective [pilot protocol](PHASE_II_TEACHING_POLICY_PILOT_PROTOCOL.md); its scientific choices and bytes remain unchanged. Execution authority is still required. The authority template is deliberately unapproved and has no instance or deadlines.

There is still **no Phase II recognition result or demonstrated useful interaction**. This milestone establishes an executable comparison with generated acceptance evidence, not a successful learning method. Phase I findings, the original profile and v1/v2 source remain preserved.

## 2. What was built

The new `experiments/teaching_pilot` namespace connects the verified teaching-policy core and image adapter to a complete training, analysis and preservation path. The historical implementations are imported unchanged; 68 historical code members match the sealed v2 package byte for byte.

| Component | Implemented behavior |
| --- | --- |
| Inputs | Strict train/validation admission and hashes; explicit retained `val` to `validation` spelling conversion; test rejection; conservative transitive duplicate-group exclusion for probes |
| Views and targets | Fixed 16-position/scale crop pool, keyed horizontal flips, corresponding teacher/student geometry, train-only teacher cache, identity and native readback |
| Student | Fresh original Compact, full-backbone AdamW, frozen BatchNorm statistics, unchanged ten-view recognition and declared KD objective |
| Policies | Random, additive, nested interaction and cubic-additive; independent trajectories and pre-outcome information |
| Feedback | One-anchor credit with other teaching inputs fixed; actual optimizer-state temporary steps; common/same-random repeats; restoration on success and failure |
| Controller | Scores retained before outcomes; commitment before fitting; own completed history; chronological whole-snapshot groups; fit-only scaling, ridge selection/refitting and rank diagnostics |
| Assessment | Direct float64 per-photo contrasts, materiality/leave-one-out checks, prospective shadow choices, all-seed/class recognition, harms and conditional paired bootstrap |
| Cost | Separate physical, required-method, shared-teacher and diagnostic work; endpoints sealed before random continuation; actual last-below-budget checkpoints |
| Retention | Last, endpoint, cost-budget and failed states; tensor/optimizer/RNG readback, JSON audit and terminal-only inventory/archive |
| Native boundary | Linux/CUDA and pinned runtime/input/source checks, exact host/boot/GPU binding, independent timeout, exclusive output directory, no installation/download/retry/provider action |

The question remains whether interaction-aware selection helps beyond additive, extra-flexibility cubic-additive and random teaching under the declared budgets. A pairwise architecture or lower regression error alone is not success.

## 3. Frozen run scope

| Item | Prepared native configuration |
| --- | --- |
| Arms and seeds | R=random, A=additive, I=nested, C=cubic; seeds 17, 29, 43; 12 separate trajectories |
| Images | 1,020 official train; 1,020 official validation; 6,149 test images excluded |
| Matched-update training | 60 epochs, batch 12, 85 updates/epoch, 5,100 updates/trajectory; 61,200 across the queue |
| Teacher observations | 1,020 × 17 whole/candidate views × 2 flip states = 34,680, computed once and reused |
| Feedback | 233 episodes/trajectory; 2,796 across the queue |
| Temporary updates | 4,194 ordinary + 27 same-seed diagnostic = 4,221/trajectory; 50,652 across the queue |
| Probe work | 24 train photographs/temporary step; 1,215,648 probe-photograph evaluations including same-seed repeats |
| Recognition readout | Epochs 0, 5, …, 60; primary checkpoint is epoch 60, never best-validation selection |
| Cost continuation | Existing random student continues at final LR to each same-seed A/I/C budget; at most 200 total random epochs |

These are planned counts, not measured runtime or evidence that a rental window will suffice. Candidate feature inference, fitting, preparation, storage and extra random continuation also cost work. The earlier finite profile cannot supply a reliable end-to-end duration for this queue.

All arms receive the same declared full-backbone recipe, augmentation access, inference path and learning population. This is not a long-trained candidate versus a short-trained Phase I baseline. A/I/C are update-matched, not exact-cost-matched. The total-cost control is useful additional **random-view** training, not an equal-cost I-versus-A/C comparison.

## 4. Verification performed

| Evidence | Observed outcome |
| --- | --- |
| Working-source suite | 125 passed; zero failure/error/skip; 26.73 seconds |
| Fresh unpacked sealed kit | The same 125 passed; zero failure/error/skip; 26.22 seconds |
| New versus retained tests | 34 new pilot checks + 91 historical checks; not 250 distinct checks |
| Generated full orchestration | 12 tiny trajectories; 120 feedback episodes; 288 matched real optimizer updates; 2,484 temporary updates |
| Generated feedback readback | All 120 episode JSON audits passed |
| Generated cost crossing | Three random continuations completed; nine A/I/C budget states retained and verified |
| Generated scientific decision | `all_hurdles_passed=false`; no favorable outcome manufactured |
| Conservation | 68 historical code members, nine protected historical artifacts, protocol and v2 specification unchanged |
| Input admission | 1,020 train + 1,020 validation; zero test; bytes/hashes only |

The integration uses artificial arrays and tiny randomly initialized networks through the actual optimizer/runner path. Its shortened configuration has eight training examples, six epochs, batch two, two probes and 50 bootstrap draws. Its cost clock is injected for deterministic tests. These outputs are **not** Flowers accuracy, Compact throughput, hardware memory measurements or evidence of useful teaching. The native entry rejects this shortened configuration.

The 288 count covers matched endpoints; continuation adds useful generated training. The nine budget readbacks retain actual completed step-30 states in this fixture, not interpolated predictions. Full fixture evidence, including unfavorable assessment and earlier development output, remains available. No failed seed was replaced.

Evidence: [working tests](../../outputs/phase_ii/teaching_pilot_20261017/tests-final.xml), [portable tests](../../outputs/phase_ii/teaching_pilot_20261017/package-tests.xml), [generated readback](../../outputs/phase_ii/teaching_pilot_20261017/generated-final-verification.json), [generated assessment](../../outputs/phase_ii/teaching_pilot_20261017/generated-final/assessment.json), [final verification](../../outputs/phase_ii/teaching_pilot_20261017/final-verification.json).

## 5. Problems caught before sealing

Test-first implementation and focused review exposed accounting/admission errors, not scientific findings:

1. Random-arm feedback preparation was initially inseparable from required standalone work. Required preparation is now timed separately; duplicate feedback preparation remains real physical diagnostic overhead, without inflating hypothetical random-method cost.
2. Initial trajectory construction and between-stage orchestration were omitted from the first accounting pass. Initialization and between-segment gaps are now charged. Setup/platform/input admission remain separately reported, not hidden as free rental time.
3. The retained manifest spells validation `val`. The first preparation attempt rejected that spelling before creating a package. The explicit tested alias does not move images between populations, remap labels or admit test data.
4. Assessment initially emphasized I's cost contrast. It now reports A/I/C versus random at each own budget, while applying the candidate hurdle to I as declared.

Final source passed both complete suites after these repairs. Earlier generated evidence is retained, not substituted for the final receipt. No historical scientific implementation was overwritten.

## 6. Conventions fixed before outcomes

The [runbook](PHASE_II_TEACHING_POLICY_PILOT_RUNBOOK.md) and packaged README disclose stable SHA256-derived keys, integer crop boxes without replacement, retained teacher 448 aspect-preserving resize/center crop per view, student 224 bilinear views, probe chunks of 12, transitive known-candidate groups, chronological floor-based 80/20 splitting with at least one group each side, and deterministic ties.

Features never depend on the selected set being scored. The nested model embeds the additive predictor but is a restricted set-summary extension, not an unrestricted pairwise network. Every ridge-grid fit and final refit retains rank diagnostics. Current outcomes cannot enter current choices.

The numerical floor is global across same-seed checks. Leave-one-out removes the probe's contrast contribution while retaining the original episode threshold. Stage qualification is pooled across scheduled trajectories and also reported by arm/seed. These are prospective disclosed conventions, not outcome-selected explanations.

Native checkpoints retain model/optimizer/RNG tensors and receive readback. Episode/fit files retain policy history; checkpoint metadata pins completed IDs, sampler and costs. There is no automatic resume implementation or authorization. A checkpoint alone does not restore a controller without its accompanying history.

## 7. Sealed inventory

Destination: this project's `outputs/phase_ii/teaching_pilot_20261017`. Archives were checked member by member when built; archive hashes and source/generated inventories were checked again at final verification.

| Artifact | Payloads | Payload bytes | Archive bytes |
| --- | ---: | ---: | ---: |
| Source kit v1 | 98 | 1,965,328 | 547,511 |
| Retained train/validation inputs v1 | 2,058 | 443,878,566 | 418,003,298 |
| Final generated evidence | 385 | 18,692,157 | Inventoried directory |

Archives have one extra inventory member: 99 source and 2,059 input members. Inputs comprise 2,040 images and 18 retained asset/source/license/head payloads. This is private local custody, not public image redistribution or a new license claim. No environment or duplicate historical result archive is bundled.

Source archive SHA256: `d2bb33fbd46e548e04731ab710d7cb79ab6c655b8b6dadac97d06c09d9daa4e1`.

Input archive SHA256: `d964a762a6b70975eac41ad3dabea64b1b3a14107317ad469968bc52dcee6672`.

Source inventory SHA256: `bc7a0b3ea89b0eccd6860e8045ffa66f8e6205ee50e1dca12046279fabdb0469`.

Input inventory SHA256: `d9e8d25f3d23808c341a67314647f4ef5bd6278fae8cfa68481551c6bf951337`.

The local closeout supplement preserves final generated evidence, source archive, reports, record snapshots and verification controls. It references rather than duplicates the 418 MB input archive. Exact counts/digest are recorded in the adjacent `closeout-verification.json` receipt.

## 8. Remaining limits and next handoff

Next is **fresh bounded native admission of this integrated pilot**, not another tiny diagnostic campaign or main-runner implementation. Bind exact instance, original provider start, research/Stop deadlines, scope including cost continuation, package/input identities and preservation destination before one launch. No numeric spending approval or fresh host is inferred from source-only “go ahead.”

Actual native runtime/CUDA behavior, full-model state isolation, teacher arithmetic/cache provenance, memory and sustained full-path cost still need verification. Generated tests do not establish them. The independent timeout limits research execution; provider Stop and spending supervision remain Main responsibilities. The monetary template field is not a billing meter or autonomous spending guarantee.

Admission requires at least 8,820,000,000 free bytes after staging/runtime, based on conservative three-million-parameter checkpoint retention plus evidence/headroom. Raw teacher logits are 14,149,440 bytes; metadata, checkpoints, predictions and logs are additional. These are allowances, not measured storage peaks or a guarantee for an arbitrary disk.

At failure or a resource cap, preserve partial work without retry, extension or a total-cost success claim. Verify all unique bytes off-instance, notify exact instance/inventory/destination/readback, then Stop once and independently verify Stopped. Never Delete or automatically restart. Reporting afterward is local JSON work.

Flowers is development/history, including the exposed Phase I test. This pilot's test exclusion does not make historical test outcomes unseen. Known duplicate groups are conservative candidates, not complete subject identities. Teacher pretraining/head-selection exposure, conditional seed uncertainty, unequal expressive capacity, diagnostic overhead and absent new-task confirmation remain limitations.

## 9. Accountability and self-review

Main owns implementation, combined self-review, verification and handoff. A/B/C stay hold; no replacement agent or independent-person acceptance is claimed. The Initiator's fixed-size contrast/additive-equivalence correction, prior [review](PHASE_II_TEACHING_POLICY_REVIEW.md), [v2 specification](PHASE_II_TEACHING_POLICY_V2_SPEC.md) and unchanged Compact/DINO provenance remain credited. No new novelty claim is made.

Affected rubric: controlled methodology, implementation depth, reproducibility, critical interpretation and reporting—not a grade or institutional approval. Files added: pilot namespace/tests in the existing isolated worktree; sealed source/inputs and generated receipts; readiness/runbook/checkpoint. Compact records and implementation plan were updated without removing history. Protected source/reports are unchanged.

Self-review covers split isolation, selection-before-feedback, whole-snapshot grouping, optimizer restoration, fixed endpoints, retained harms, all cost contrasts, failed-work preservation and honest authority. Next owner: Main for bounded host admission. Human scientific/submission review remains necessary.
