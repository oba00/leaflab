# Second-opinion research: completed work and remaining gates

Updated 5 October 2026. This page supersedes the earlier proposal-only roadmap.
[Current status](CURRENT_STATUS.md) indexes the selected evidence and paper
delivered with this refresh. It does not grant permission to execute another study.

## Question and implementation

Can information available **before** a Qwen call identify a likely correction
rather than a harmful override? Uncertainty alone is not incremental benefit:
an uncertain specialist can still be more accurate than the second model.

The completed source study fixed Compact `cross_source` as the primary expert,
DINO B as auxiliary evidence and pretrained Qwen3-VL-4B as the second opinion.
It used 580 exposed source-development images in 452 groups, historical held
folds of 197/193/190 images, and the ordered labels
`early_blight, late_blight, leaf_mold`. The 138 exposed validation images,
940 comparison cases and Rachin images were excluded from this study.

Pre-call feature blocks were specialist confidence/margin/entropy (S), DINO
signals and disagreement (D+A), and fixed encoding/brightness/blur responses (T).
Four configurations were S, S+D+A, S+T and S+D+A+T. Two logistic models estimated
correction probability minus harmful-override probability; matched difficulty
targets and fixed confidence/entropy/disagreement/transform controls were retained.
Truth, source IDs, Qwen answers, filenames and post-call timings were not router
features. Group/image identities supported joining, splits and deterministic ties.

The frozen accounting was 6,380 production predictions plus nine cold-timing
attempts, 16 model loads and 252 selector fits. Expert models were not trained
by this study; no final deployment selector was fitted. Call ceilings were
0/5/10/20/40/100%, applied within folds. Benefit policies could make fewer calls
when predicted benefit was nonpositive. Equal ceilings are not matched actual
calls or matched total cost.

## Completed milestones

| Milestone | Current status | What it does not establish |
|---|---|---|
| Cached 940-case feasibility audit | Completed; exposed retrospective pairing | A new untouched test or learned benefit |
| Source-only finite protocol and implementation | Completed with generated/runtime verification | General model readiness on another machine |
| Fixed 580-image collection and selector analysis | Completed; accepted descriptive negative readout | Leakage-free nested generalization |
| Paper synthesis | Draft complete; human academic review pending | Institutional approval, publication or human authorship |
| Automatic app routing | Not promoted | No hidden default Qwen override |
| Independent validation/new experiment | Not authorized by this handoff | No scheduled GPU run or turnkey training |

## Main finding

For this source cohort, specialist-only was correct on 535/580 images and
pretrained Qwen on 105/580. All Qwen strings were parser-valid; 558 predicted
early blight. That concentration is observed, not a diagnosed hardware, prompt
or mapping defect.

At the declared 20% ceiling (39+38+38=115 maximum calls):

| Strategy | Actual calls | Corrections | Harms | Net correct change |
|---|---:|---:|---:|---:|
| Specialist-only | 0 | 0 | 0 | 0 |
| Low confidence | 115 | 12 | 54 | −42 |
| Cheap S-only benefit | 3 | 0 | 3 | −3 |
| Full S+D+A+T benefit | 10 | 2 | 5 | −3 |

No realized nonzero-budget arm improved overall correctness. The full method
avoided much of the confidence rule's harm but did not beat specialist-only;
its equal correct count with the cheap control does not justify added complexity.
Keep the specialist default and preserve unsuccessful policies.

Corrections minus harms equals final correct count minus specialist correct
count. This is an accuracy accounting identity, not a macro-F1 formula or a new
routing objective. Macro-F1 must be reconstructed from the complete fixed-label
confusion matrix. Invalid/failed Qwen calls retain their status and consume cost;
operational fallback is distinct from raw standalone scoring.

## Limits that must travel with the result

Cached expert-training ancestry crosses selector evaluation folds, and
historical selection was exposed. Held-selector diagnostics are not leakage-free
nested expert-and-selector evaluation. The study emitted no bootstrap intervals;
no significance, equivalence or powered pass follows.

Source/group-weighted gains differ from pooled image gains. Transformed views,
folds and repeated policy decisions are not additional independent populations.
Recorded component-cost replay is incomplete; missing router/read/transfer/parse
costs are not zero, and overlapping durations cannot be added together. Fewer
calls do not establish lower end-to-end cost or latency.

The historical CUDA/BF16/SDPA Qwen recipe is not the app's separately admitted
MPS/FP16/eager profile. A valid label string is not an accurate diagnosis. No
healthy/OOD rejection, field validity, universal VLM conclusion or deployable
routing improvement is claimed.

## What teammates should do now

1. Use the metadata-first app and inspect the selected evidence through
   [CURRENT_STATUS.md](CURRENT_STATUS.md).
2. Read/revise the paper with the actual human authors: verify understanding,
   contribution attribution, citations and applicable AI-use disclosure.
3. Develop bounded software changes with generated fixtures and the checks in
   [SETUP.md](SETUP.md); retain the original scientific bytes.
4. Request exact missing checkpoint/provenance files only for a separately
   selected task. [TEAM_ASSET_SETUP.md](TEAM_ASSET_SETUP.md) describes owner and
   publisher routes, not a complete training-input reconstruction.

A causal study of Qwen's concentration, a new model/prompt, independent nested
evaluation or automatic routing would need a separate frozen question, population,
controls, failure/cost accounting, access decision and resource allowance.
Do not manufacture a favorable result by replacing the primary pair, training
on exposed comparisons or silently revising the historical prompt.

Main coordinates; A owns specialists/data, B VLM/runtime and C evaluation.
Learning to defer and routing/cascading have prior literature; the linked paper
provides the bounded citations. This handoff adds no first-router claim, inherited
theoretical guarantee, public release permission or immediate experimental queue.
