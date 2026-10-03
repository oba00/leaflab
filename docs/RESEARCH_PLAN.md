# When is a VLM second opinion worth it?

Portable staged research roadmap · 3 October 2026.

**Status:** design preparation and methodological review accepted; no new research
result, audit execution, inference allowance or selector promotion is implied.
This handoff refresh ships the roadmap, not authorization to execute its stages.
The current Test Bench is manual; automatic routing remains conditional research.

Canonical omitted provenance in the original project: `docs/superpowers/specs/
2026-10-03-vlm-second-opinion-research-design.md`, `docs/superpowers/plans/
2026-10-03-vlm-second-opinion-research.md`, `outputs/research_notes/
2026-10-03_second_opinion_inventory_member_c.md`, and the corresponding
`2026-10-03_second_opinion_design_review.md` (Statistics ACCEPT C0/I0/M0).
Those paths are provenance text, not links to files claimed to ship here.

## Question, contribution and alternatives

Can cheap specialist signals predict the **incremental benefit minus harm** of
a fallible VLM second opinion under source shift and a total compute budget?
Uncertainty alone is not benefit: an uncertain specialist may still outperform
Qwen on that image. Candidate contribution is one compact benefit estimator,
matched-cost controls for disagreement/transform features, and reproducible
per-source help/harm evidence. Neither a new screen nor another model name is
algorithmic novelty.

Alternatives remain explicit: a new specialist sweep is not justified by existing
failed source gates; an empirical pretrained/LoRA gain-regression paper is a
lower-compute fallback with narrower novelty; benefit-aware selection is the
chosen **proposal**, contingent on the cached audit and later validation.

Closest primary work identified in the canonical design:

- [FrugalML, NeurIPS 2020](https://proceedings.neurips.cc/paper/2020/hash/789ba2ae4d335e8a2ad283a3f7effced-Abstract.html): learned sequential predictor choices under budget.
- [Learning to Defer, ICML 2020](https://proceedings.mlr.press/v119/mozannar20b.html): prediction versus deferral.
- [Unified Routing and Cascading, ICML 2025](https://proceedings.mlr.press/v267/dekoninck25a.html): routing/cascading/quality estimation.
- [BOLT, ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/054a9c9f6249eee0093a85ccee5b3313-Abstract-Conference.html): close confidence/margin/entropy/agreement-based multimodal refinement comparator.

These references were verified in the canonical design, not re-fetched for this
packaging task. No first-router, first-budgeted-VLM or inherited guarantee claim.
A faithful earlier equivalent requires replication/extension framing. A homemade
confidence rule must not be called a reproduction of FrugalML or BOLT.

## Stages and owners

| Stage | Deliverable | Gate |
|---|---|---|
| 0: preparation | Design, inventory, closest work, methodological review | Written milestone approval; no results claimed |
| 1: cached feasibility | Complete joins, help/harm/oracle report | Sufficient evidence, blocked, no headroom, or a decision packet |
| 2: one frozen method | Feature/split/baseline/cost protocol and finite implementation/resource plan | Scientific/resource approval before fits or calls |
| 3: bounded development | One selector family plus fixed controls and ablations | Matched-cost benefit or an honest negative result |
| 4: independent validation | Locked policy on an approved unexposed panel | No post-test tuning; scope-appropriate uncertainty |
| 5: paper/product | Reproducible claims; optional accepted automatic app mode | Human submission review and separate app acceptance |

Main integrates decisions; C owns paired admission/metrics/reproducibility; A
specialist/features/group lineage; B Qwen/profile/cost. Existing Statistics reviews
one stabilized milestone; Literature checks closest work when a method protocol
is prepared. Record actual implementation, review and student contributions.

## Stage 1 — exact next milestone, saved files only

Freeze before new calculations: primary **Compact cross_source, seed 20260926**
versus retained **pretrained Qwen3-VL-4B** original-image predictions. Secondary:
**plain DINO B, base 20260926** versus the same Qwen. No best-seed/expert search.
LoRA may be a prespecified descriptive sensitivity, never a replacement primary;
Qwen8B is outside this audit.

Retain the complete 940 identities (842 PlantCity, 39 PlantSeg, 59 Imtiaz), ordered
labels `early_blight,late_blight,leaf_mold`, truth, source, split, group and image
SHA. The 580 source and 138 exposed validation retain their old roles; do not add
the 138 to selector development. The 940 panel is retrospective/exposed, not a
new confirmatory test.

Original target streams and specialist source-held files were located in the
original inventory. Complete matched Qwen source predictions and external
PNG/brightness/blur streams were **not established**. Qwen `source.json` is 718
authority items, not 718 predictions. Compact's internal ten-view aggregate is
neither ten independent images nor the app perturbation panel. This small handoff
does not claim to bundle all audit inputs: request the authenticated small-file
inventory through Main if absent; do not generate missing predictions.

Admission requires complete exact sets, consistent ordered labels/truth/groups/
digests and condition/seed/checkpoint/producer receipts. Missing, duplicate or
conflicting rows are integrity blockers, not low accuracy. Never silently take an
intersection. An absent secondary stream may be disclosed without discarding an
independently complete primary panel. Specialist stream must be complete and valid
under its producer contract. Retain every Qwen status row.

No images, tensors, models, private app stores, archive extraction, large-asset
rehashing, remote requests, GPU or installation. Reuse small authenticated files
and existing archive-verification records only. The helper must not import inference.

### Proposed implementation/output contract

C first writes a bounded analysis-only plan, then generated tests before code.
Planned **not-yet-delivered** paths are `scripts/analysis/second_opinion_feasibility.py`
and `tests/analysis/test_second_opinion_feasibility.py`. A fresh output directory
`outputs/analysis/second_opinion_feasibility_20261003/` holds `admission.json`,
`paired_rows.jsonl`, `summary.json`, `report.md`, `verification.json`. Different
existing output refuses; original inputs are never rewritten. Main must authorize
this milestone separately; these names are not runnable commands in this handoff.

Admission records exact relative path, SHA, bytes, role, producer, condition,
checkpoint/profile, ordered labels and inherited archive receipt. Normalized rows:
`image_id,image_sha256,group_id,source_id,split,label_id,specialist_condition,
specialist_predicted_label,specialist_scores,vlm_condition,vlm_status,
vlm_predicted_label`. Scores are optional for correctness cells, required for later
score rules; never invent scores from Qwen prose. Declare feature availability as
present/missing/incompatible/unverified, not new model results.

### Accounting, tests and interpretation

Four cells: both correct, Qwen-only correct (**help**), specialist-only correct
(**harm**), both incorrect. Invalid Qwen is incorrect in its historical standalone
score and separately counted. In a separately named operational simulation,
attempted invalid Qwen falls back to specialist while still consuming a call.
Do not mix raw and fallback conventions.

For routing indicator r, specialist correctness s, effective Qwen correctness v:
`net_correct_gain = sum(r * (v - s)) = corrections - harmful_overrides`.
This count identity is for accuracy, not macro-F1; derive macro-F1 from the whole
confusion matrix. Report per source: accuracy, fixed-three-class macro-F1/support,
four cells, invalid rate, help/specialist-errors, harm/specialist-correct and
disagreement. Zero denominators are null. Pooled/equal-source summaries are
secondary. Sparse cells, notably one Imtiaz leaf-mold example, limit precision.

At budgets b={0,.05,.10,.20,.40,1}, k=floor(b*N), the label-using oracle's at-most-k
accuracy ceiling is `specialist_correct + min(k,help)`. It is unattainable and not
a macro-F1 bound. Random exact-k expected accuracy gain is `(k/N)*(help-harm)`
under the same declared convention. Do not select a headline budget after plotting.

Generated tests cover four cells, invalid Qwen with correct/incorrect specialist,
raw/fallback difference, zero denominator, no/all help, k=0/N, wrong labels,
duplicate/missing/conflicting identity and malformed/nonfinite scores. Frozen
six-row example: both-correct1/help1/harm2/both-wrong2, one invalid in each latter
cell; specialist correct3, Qwen2, oracle4. Fallback-all correct3, corrections1,
harmful overrides1; the invalid call on a correct specialist costs but is not harm.
Reconstruct metrics rather than subtract rounded summaries.

After focused tests, one approved saved-file audit and one Statistics review produce
the decision packet: provenance, source consistency, headroom, feature gaps and
smallest falsifiable next experiment. Unknown latency stays unknown; do not borrow
CUDA timings or two-image MPS engineering timings. No fitting, threshold search or
confirmatory significance claim on this exposed audit.

## Stages 2–4 — conditional scientific protocol

Candidate: two L2-regularized logistic regressions estimating help and harm; rank
estimated-help minus estimated-harm, with no-switch always available. Select scaling
and regularization using development groups only. This is a candidate method, not
a new loss function or established benefit.

Feature blocks available **before Qwen**: authenticated specialist maximum score,
margin and entropy; Compact/DINO disagreement and separate score summaries;
original/control encoding changes; brightness0.85/1.15 and fixed blur responses
relative to PNG control; score distances and flips. No truth, eventual Qwen output,
target-source ID, filename/path or post-call timing as router inputs. Probe changes
do not guarantee unchanged true labels.

Controls: specialist-only, Qwen-only, uniform random, low-confidence, high-entropy,
disagreement-only, transformation-only, combined selector, block-removal ablations,
and equally trained specialist-error/difficulty estimator. All use the same pair,
fallback and budget rules. Include a faithful feasible literature baseline or
narrow claims after closest-work review.

Count base inference, extra DINO/views, preparation, router, Qwen cold load/generation,
failed calls and fallback. Equal calls are not equal cost: report measured total
wall-time frontiers as well, with frozen cold-single-image and warm-session protocols.
Historical CUDA/BF16 quality/timing cannot stand in for the app's
MPS/FP16/eager/384-square/greedy32 profile. Lock one profile before evaluation.

Cached source-held outputs permit exploratory feasibility, not automatically unbiased
selector training. Require actual paired Qwen source predictions; in-sample LoRA
outputs are not unseen decisions. Source data already influenced model selection.
Group separation must cover scaling/calibration/selector and expert fitting/selection.
Splitting concatenated OOF rows can leak outer labels through producer models:
unbiased outer estimates require nested/purged features excluding outer influence
or an approved disjoint calibration panel. Neither new generation is authorized.
Cached OOF final-development estimates must be called exploratory.

Before any new test output, freeze features, exact fits, group splits, budgets,
failure semantics, primary endpoint, practical effect threshold, numerical latency
budget and sample-size/power limits. Proposed primary contrast: combined versus
confidence-only net-correct gain at a development-fixed total-latency budget, with
macro-F1 and harms alongside. Never tune these using exposed comparison outcomes
or the new test outputs; freeze the protocol before the new test outcomes exist.

Strong general-AI claims require a separately approved untouched benchmark,
preferably non-agricultural, licenses/intake, task-appropriate specialist/labels and
untouched test separation. A three-leaf-class model cannot classify other categories.
Otherwise explicitly remain leaf-only. No new personal photos/human-rating study is
required. Use paired group-cluster intervals, stratified by source where compatible;
keep groups spanning sources intact. Seed variability differs from sampling uncertainty.
No distribution-free guarantee or equivalence follows from nonsignificance.

## Stops, paper and eventual app

Broken admission → blocked evidence, not scientific failure. Zero primary help →
no headroom for this fixed pair; do not switch seed/expert to manufacture it.
Positive headroom → decision packet, not permission to train. Failure versus matched
baselines or after full probe costs → retain negative/replication finding, no moving
goalposts or default app promotion. Every later fit/call/time/storage allowance and
cumulative budget requires a separate exact decision; no automatic rental/purchase.

Paper artifacts: closest-work matrix, exposure/provenance table, fixed help/harm
tables, cost-quality curves, matched controls/ablations, source-specific failure
analysis and reproducibility appendix with negative results. Accurate null findings
may support an empirical paper; publication is not promised. Students retain citation,
attribution, disclosure and human submission responsibilities.

Only after independent validation and result audit may a separately approved app
policy trigger Qwen automatically. It must retain original answer, call decision,
final answer, invalid/fallback and actual cost without requiring a user disease label.
Keep current manual checks unchanged meanwhile. No new architecture sweep, inference,
download, GPU/API spend, public service, Git operation or submission is authorized
by this roadmap. Academic contribution is measured evidence, not a promised gain.
