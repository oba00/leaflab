# Flowers 102: the dense variants lose detail recognition; keep original Compact

15 October 2026 · Saved validation logits only · Coverage variant closed

## Summary

**Keep original full Compact (A), including its pooled-crop detail representation. Close coverage (C) without a rescue sweep or promotion of another dense control.** This follows the Initiator's supplied decision and the completed controlled experiment.

The requested saved-logit comparison is complete:

- The large branch-level loss is in **detail recognition**: A **81.21%**, dense B **71.99%**, coverage C **71.24%**. B and C lose detail accuracy in every seed. Their overview branches remain much closer to A on average.
- Within A, **112 of 394 final errors (28.43%)** discard a correct branch answer. The other **282 (71.57%)** have both branch top predictions wrong as well as the final answer wrong.
- Existing fusion also gets **408 predictions right despite at least one wrong branch**. Changing fusion must preserve that useful behavior, not merely count possible corrections.

These totals are **seed–photograph records**: three evaluations of the same 1,020 validation photographs, not 3,060 independent photographs. This is a localization of observed failures, not a causal diagnosis, a new recognizer, or an accuracy-gain claim.

## 1. What was compared

For each selected A/B/C checkpoint and seed 17, 29 and 43, the retained JSON contains 102 overview logits, 102 detail logits and 102 fused probabilities per photograph. We calculated each branch's top prediction and joined the same image IDs, labels and image hashes across conditions.

“Overview” below means the **internal overview branch of that jointly trained checkpoint**. It is not the separately trained overview-only baseline. The encoder is shared across views, so changing detail aggregation during training can also change overview recognition.

| Condition | Mean overview accuracy | Mean detail accuracy | Mean final accuracy |
| --- | ---: | ---: | ---: |
| A — Original pooled-crop Compact | 83.17% | 81.21% | **87.12%** |
| B — Dense spatial attention | 82.52% | 71.99% | 84.87% |
| C — Aligned coverage | 83.24% | 71.24% | 84.84% |
| B minus A | −0.65 pp | **−9.22 pp** | −2.25 pp |
| C minus A | +0.07 pp | **−9.97 pp** | −2.29 pp |

“pp” means percentage points. Each validation class has ten photographs, so macro recall equals accuracy here; it is not separate evidence of success.

### Every selected checkpoint

Counts are correct predictions out of 1,020. The selected epoch is retained provenance, not a new selection made by this audit.

| Condition | Seed | Selected epoch | Overview correct | Detail correct | Final correct |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 17 | 19 | 855 | 827 | 883 |
| A | 29 | 16 | 850 | 831 | 902 |
| A | 43 | 10 | 840 | 827 | 881 |
| B | 17 | 9 | 830 | 713 | 862 |
| B | 29 | 17 | 854 | 734 | 861 |
| B | 43 | 10 | 841 | 756 | 874 |
| C | 17 | 17 | 851 | 733 | 867 |
| C | 29 | 13 | 859 | 714 | 861 |
| C | 43 | 18 | 837 | 733 | 868 |

**Interpretation:** the branch outputs support locating the larger degradation in the dense detail pathway, rather than a comparable collapse of both branches. In C, overview accuracy changes by only +0.07 pp on average while detail accuracy falls by 9.97 pp. B's overview change is less uniform: seed 17 loses 25 correct answers, whereas seeds 29 and 43 gain four and one.

This does **not** isolate why detail recognition worsened. Shared-encoder training, nonlinear aggregation and separately selected epochs remain intertwined. These records do not establish overfitting, attention dilution, weak local descriptors or optimization difficulty as the cause. Nor can branch losses be added together to explain final losses: final prediction depends on both score distributions.

## 2. Paired corrections and regressions confirm the detail loss

A correction means A's corresponding branch was wrong and the candidate branch was right on the same image. A regression is the reverse. Counts below sum the three seeds; the individual case IDs and all per-seed comparisons are retained in the [machine-readable audit](../../outputs/flowers102/coverage_branch_audit_20261015/branch-audit.json).

| Candidate versus A | Branch | Corrections | Regressions | Net correct |
| --- | --- | ---: | ---: | ---: |
| B | Overview | 128 | 148 | −20 |
| B | Detail | 229 | 511 | **−282** |
| B | Final | 130 | 199 | −69 |
| C | Overview | 136 | 134 | +2 |
| C | Detail | 221 | 526 | **−305** |
| C | Final | 130 | 200 | −70 |

Neither detail variant simply preserves A's predictions with slightly different scores. Both introduce many more wrong branch decisions than they correct. The final combination partly compensates for those weaker detail branches, but does not restore A's final accuracy.

The earlier five-condition conclusion is unchanged: the 69-correct-answer A→B loss and one-answer B→C loss are an aggregate arithmetic decomposition, not proof that the same individual failures caused both differences. D and E remain completed controls, not replacement candidates; this bounded branch audit deliberately covers only the requested A/B/C comparison.

## 3. Original Compact: fusion opportunities and successes

The following eight rows form a mutually exclusive partition. “Correct” refers to the top predicted class matching the recorded validation label.

| Overview | Detail | Final | Seed 17 | Seed 29 | Seed 43 | Sum |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Wrong | Wrong | Wrong | 91 | 88 | 103 | 282 |
| Wrong | Wrong | Correct | 0 | 4 | 2 | 6 |
| Wrong | Correct | Wrong | 24 | 18 | 15 | 57 |
| Wrong | Correct | Correct | 50 | 60 | 60 | 170 |
| Correct | Wrong | Wrong | 22 | 12 | 21 | 55 |
| Correct | Wrong | Correct | 80 | 85 | 67 | 232 |
| Correct | Correct | Wrong | 0 | 0 | 0 | 0 |
| Correct | Correct | Correct | 753 | 753 | 752 | 2,258 |
| **Total** | | | **1,020** | **1,020** | **1,020** | **3,060** |

Useful subtotals, not additional disjoint rows:

| Question | Seed 17 | Seed 29 | Seed 43 | Sum |
| --- | ---: | ---: | ---: | ---: |
| How many final errors? | 137 | 118 | 139 | 394 |
| Final wrong despite a correct branch? | 46 | 30 | 36 | **112** |
| Both branch top labels and final wrong? | 91 | 88 | 103 | **282** |
| Final correct despite at least one wrong branch? | 130 | 149 | 129 | **408** |

### What fusion could potentially address

In 112 records, the correct answer is already a branch's top label but is not the final answer. This is a concrete, limited failure pattern: **28.43% of A's final errors**. Neither branch has a monopoly on these cases: 55 lose a correct overview answer and 57 lose a correct detail answer.

The labels identify this group retrospectively. They do **not** establish that an automatic rule can recognize it on an unseen photograph, or that all 112 cases can be recovered without regressions. No fusion weight, gate, threshold or selector was fitted or searched in this audit.

### What a fusion change must preserve

The current combination is correct in 408 records with at least one wrong branch. This includes six records where neither branch's top label is right, but their averaged probability distribution gives the right class the highest final score. Fusion is therefore more than choosing one branch's hard answer.

A's final mean accuracy exceeds its own overview branch by **3.95 pp** and its detail branch by **5.92 pp**. Simply removing detail or always choosing overview is not supported by these results.

### What remains a recognition problem

In 282 records, both branch top labels and the final label are wrong. These form **71.57% of final errors**, the larger remaining failure group. Choosing between those two existing top labels cannot correct them.

This is **not** a ceiling for all score-based fusion: lower-ranked class scores could matter, as the six existing both-top-labels-wrong/final-correct cases demonstrate. It also does not prove that labels are wrong, detail is missing, or a new representation is necessary. The audit did not establish any such cause.

The A branch pattern counts exactly reproduce the earlier [same-checkpoint branch findings](FLOWERS102_PAIRED_BRANCH_FINDINGS.md). They are not a newly discovered fusion effect. The additional evidence here is the matched A/B/C branch comparison and its paired detail regressions.

## 4. Decision and next limitation

1. **Coverage is closed.** Retain its complete source, mathematics, controls, negative results and provenance. No coverage v3, weight sweep, shuffled-weight promotion or protected-test search follows.
2. **Preserve A's pooled-crop representation and current fusion.** Both contribute to the strongest retained recognizer; the dense replacement did not improve it.
3. **The larger observed remaining limitation is joint branch recognition failure, not fusion alone.** A fusion-specific proposal would target the smaller correct-branch/lost-final subset and must also protect current fusion successes. It must not be sold as a solution to every remaining error.
4. **No new training mechanism is selected by this audit.** It identifies a measurable target, but not an inference-time signal that separates safe corrections from harmful changes, nor a cause of the both-branch failures. Counts alone are insufficient to justify another paid run or replacement architecture.

The next candidate, if proposed separately, should state which of those two groups it addresses and how that mechanism can work without knowing the evaluation label. An existing fusion design note remains a proposal, not an approved or demonstrated improvement. No further open-ended inspection or automatic experiment was started.

## 5. How this audit was performed and verified

The [reproducible analysis](../../outputs/flowers102/coverage_branch_audit_20261015/analyze.py) uses only the Python standard library and retained JSON. It reads the nine selected prediction files, nine result files, input-manifest JSON and completed native tensor-audit receipt. It does not deserialize checkpoint tensors.

Checks passed:

- Every one of the 20 source JSON files matches its retained custody size and SHA-256.
- Each prediction set has exactly 1,020 unique validation IDs, the same labels and image hashes, and 102 classes with ten examples each.
- Each selected-checkpoint hash and epoch agrees with its saved result and inventory identity.
- All overview/detail/probability vectors have 102 finite entries; final probability normalization and saved predicted labels reconcile.
- The declared formula, `p_final = 0.5 × softmax(overview_logits) + 0.5 × softmax(detail_logits)`, reconstructs saved probabilities within the existing audit tolerance. Maximum absolute difference: **2.124 × 10⁻⁷**. The tolerance was not changed.
- Per-fit final counts match the completed results. Paired corrections minus regressions equal the corresponding count difference.
- A separate set-based calculation reconciles the mutually exclusive error/success groups. A further readback verifies the report tables against the saved audit and the earlier A branch counts.

The output contains all 9,180 condition–seed–image records, source pins, selected epochs, paired case IDs and the analysis-script identity. Output SHA-256: `ab50e87a05dbb02c645f767f6aea9c87a2d76c177285ffe44aaf445867ed337f`.

No images were opened or decoded, no tensors/models loaded, no GPU/provider operations performed, no downloads made and no trained source or checkpoint changed. Only predicted-class spatial attention and values were retained by the completed experiment; this audit makes no full rival-class attention claim and does not reconstruct such maps.

## 6. Limits, provenance and handoff

These are exposed validation results: validation selected checkpoints and has informed design discussion. They are not independent confirmation or held-test performance. The same photographs recur across seeds; three seeds do not make three independent datasets. The existing split/duplicate limitations remain those documented in the [coverage methods](FLOWERS102_COVERAGE_METHODS.md). All 6,149 protected test outcomes remain unopened.

The completed run and original A–E conclusions remain in [full findings](FLOWERS102_COVERAGE_FINDINGS.md) and [methods](FLOWERS102_COVERAGE_METHODS.md). Its verified off-instance archive is unchanged: 124 payload files, 739,854,726 raw bytes, with [Mac readback](../../outputs/preservation/flowers102_coverage_56068662_20261015/mac-readback.json). Instance **56068662 was independently verified Exited/Stopped on 15 October at 10:14:46 UTC**, not deleted; see [Stop receipt](../../outputs/preservation/flowers102_coverage_56068662_20261015/provider-stop.json). It was not restarted for this analysis. The tomato demo is unchanged.

Attribution: the Initiator supplied the coverage-closure decision and four-question saved-logit audit request in attachment `53eed61f-6cdc-4780-b05a-2e2fb2eb1175`. Main performed this bounded local analysis and reporting; supplied coverage mathematics and original experiment attribution remain in the methods. Main's self-review is **not independent-person approval** or institutional review.

Rubric impact: controlled experimental interpretation, technical reasoning, reproducibility and honest discussion of negative results—not a proven new-method contribution. Files added: this report and the JSON-only analysis/audit under `outputs/flowers102/coverage_branch_audit_20261015/`. Project decisions, status, next actions, contribution, weekly and owner records are updated additively. No prior result is replaced.

Next handoff: human review of these findings. Coverage remains closed, original Compact retained, and no new GPU or test run is queued.
