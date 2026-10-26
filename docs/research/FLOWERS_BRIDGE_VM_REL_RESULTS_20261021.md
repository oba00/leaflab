# Flowers102 view-matched and relative-teaching bridge results

21 October 2026, Shanghai · A-050 · Main Supervisor integration.

## Outcome and scope

All six authorized bridge fits completed: VM and REL at seeds 17, 29 and 43,
each at fixed epoch 60/update 5,100. The twelve original R/A/N/C endpoints were
reused, not retrained or reselected. No original continuation or cost bracket
was rerun, and no official test images were accessed for this supplement.

On the already exposed Flowers102 validation photographs, VM and REL have
higher mean recognition accuracy than Nested. The primary paired contrasts
are approximately −1.99 pp for N−VM and −2.06 pp for N−REL; both conditional
97.5% intervals are below zero. REL versus VM is only +0.065 pp, with its
exploratory 95% interval spanning zero. This does not establish an additional
REL accuracy benefit or equivalence between the two bridge recipes.

The original adaptive measurement, selection, fixed-recognition and cost
hurdles remain unchanged; these supplementary findings do not rescue failed
original hurdles. They are not independent test confirmation, a causal
mechanism demonstration, general superiority or a tomato disease result.

GPU instance **56910177 is confirmed Inactive**, following verified
off-instance preservation and notification. All comparison work below used
saved JSON after that Stop; no GPU is retained for report writing.

## Frozen method and population

The [prospective protocol](../../outputs/bridge_comparisons/20261020/PROTOCOL_AND_COMPUTE.md)
defines VM as **view-matched teaching**, not a virtual-machine requirement.
Both recipes used the original Study 2 architecture, all 1,114,194 trainable
parameters, frozen BN running statistics, seed anchors, image order/keyed flips,
batch 12, optimizer and 425-update warmup/cosine schedule. Both used ten live
student recognition views per photo, without an adaptive controller or
temporary diagnostic updates. REL adds the fixed relative-teaching term to VM;
neither recipe's coefficients or checkpoint epoch were selected on these results.

Evaluation used the original 1,020 validation photos: ten per class across 102
classes, canonical ten-view evaluator, class order and first-argmax rule. Each
condition has three trained seeds, not 3,060 independent photographs. Across
six conditions there are 18,360 prediction outcomes on the same 1,020 photos.
Accuracy and macro recall coincide here because class support is balanced.

The missing-only target receipt authenticated and reused 10,200 unflipped
aligned teacher observations and 2,040 flip-matched global observations. Only
10,200 missing flipped aligned observations were newly extracted, in 2,040
teacher calls. There was no new teacher/head fitting or train+validation refit.
The original adaptive candidate views/objective differ intentionally from the
bridge recipes; equal update counts are not equal information/view/time budgets.

## Fixed-endpoint recognition

Entries under each seed are correct/1,020. Means average the three seeds;
NLL is the saved float64 mean negative log likelihood, lower being better.

| Condition | Seed 17 | Seed 29 | Seed 43 | Mean accuracy / macro recall | Mean NLL |
|---|---:|---:|---:|---:|---:|
| R, reused | 928 | 930 | 926 | 90.980% | 0.32146 |
| A, reused | 926 | 929 | 920 | 90.686% | 0.32421 |
| N, reused | 923 | 925 | 926 | 90.654% | 0.32614 |
| C, reused | 928 | 929 | 923 | 90.850% | 0.32259 |
| VM, new | 936 | 952 | 947 | 92.647% | 0.29507 |
| REL, new | 935 | 949 | 953 | 92.712% | 0.28413 |

The [complete saved analysis](../../outputs/bridge_comparisons/20261020/final-analysis/analysis.json)
contains every seed, class, confusion matrix, paired-error count and interval;
the table does not replace those records.

### Primary paired contrasts

Signs are **left minus right**, in percentage points. The frozen two-primary
family is N−VM and N−REL, evaluated through macro recall. Each primary interval
is a two-sided 97.5% percentile interval, Bonferroni-adjusted to target
approximately 95% simultaneous coverage for that two-contrast family.

| Primary contrast | Macro-recall delta | 97.5% conditional interval |
|---|---:|---:|
| N − VM | −1.993 pp | [−2.941, −1.078] pp |
| N − REL | −2.059 pp | [−3.007, −1.111] pp |

### Exploratory contrasts

These seven intervals are nominal 95%, not multiplicity-adjusted confirmations.

| Contrast | Accuracy / macro-recall delta | Nominal 95% conditional interval |
|---|---:|---:|
| VM − R | +1.667 pp | [+0.882, +2.484] pp |
| VM − A | +1.961 pp | [+1.176, +2.778] pp |
| VM − C | +1.797 pp | [+1.013, +2.614] pp |
| REL − R | +1.732 pp | [+0.915, +2.549] pp |
| REL − A | +2.026 pp | [+1.242, +2.810] pp |
| REL − C | +1.863 pp | [+1.078, +2.680] pp |
| REL − VM | +0.065 pp | [−0.458, +0.588] pp |

REL−VM NLL is −0.01094, nominal 95% interval [−0.01920, −0.00293]. This is
an exploratory log-loss finding, not proof of an accuracy gain, calibration
improvement, causal mechanism or general superiority.

### Uncertainty and limits

The accepted implementation used 10,000 PCG64 draws, seed 20261020, resampling
photographs within each class while carrying each photo's complete three-seed
outcome vector. It did not treat seed-photo rows as independent and did not
resample seeds. Intervals are conditional on these trained seeds/checkpoints
and this repeatedly exposed development population; they do not include
between-training-seed uncertainty or the effect of broader researcher choices.
The small photo count per class and repeated validation exposure remain limits.
No new held-out evaluation, equivalence margin or causal-identification design
was introduced. The Flowers development task is distinct from the tomato demo.

## Compute and cost accounting

Exactly 30,600 new optimizer updates were completed, representing 367,200
training-photo presentations and 3,672,000 live student views. New native fit
time sums to 4,251.010 s (70.850 min); the one physical shared preparation
operation is 754.180 s (12.570 min). Together, measured new scientific execution
is **5,005.190 s (83.420 min)**.

| New fit | Physical seconds |
|---|---:|
| VM17 | 698.021 |
| REL17 | 676.829 |
| VM29 | 710.658 |
| REL29 | 718.363 |
| VM43 | 725.971 |
| REL43 | 721.168 |

The shared 754.180 s already includes the 754.126 s target-supply measurement;
those are not two charges. The 1,490.243 s historical teacher allowance is sunk
descriptive work, not new billing. Hypothetical standalone totals in the JSON
include a preparation allowance for each hypothetical standalone training run and are not
measured rental totals. Original Random cost brackets do not match these bridge
budgets automatically. Different hosts/cache/controller work prevent a controlled
cross-host speedup or equal-cost recognition claim.

Provider start was 1792508972.048551; confirmed Inactive was observed at
1792521993. The upper observation-bound wall interval is 3.61693 hours.
At the inspected $0.5102962963/hour rate, simple elapsed-rate arithmetic is
approximately **$1.85**, not an invoice or an itemized transfer/tax charge.
It includes setup and preservation overhead as well as execution. The initial
forecast was 6.5–8 hours; actual fit throughput was better than that planning
estimate. Slow transfer and local storage exhaustion delayed custody closeout
after the final fit; this is recorded operational overhead, not GPU training.
The archive was recovered by copying only missing bytes, without repacking or
rerunning science. The stopped disk remains retained at the UI's approximately
$1.10/day; Stop is not Destroy and does not eliminate storage billing.

## Verification, custody and retention

Actual native exit was zero/reaped. Fresh observation authenticated exact host,
boot/GPU identity, absent registered supervisor/worker generations and empty GPU
compute before the one Stop. All six native full-state/RNG readback proofs are
authenticated in the captured results. Main's local audit authenticated 78
prediction sets, full class probabilities, fusion and float64 NLL arithmetic;
it did **not** deserialize model/checkpoint/NPZ/image payloads on the Mac.

All unique run/operations outputs and three external context records were
preserved once at [the approved custody directory](../../outputs/preservation/leaflab_bridge_56910177_20261020):
235 source files / 816,031,838 bytes; 240 archive members / 816,128,578 payload
bytes; archive 500,421,244 bytes, SHA256
`b44cbfeb1df7d7d81528fabfcc34d6cbcdfd94bbc5d05fc906d65c077b756218`.
The [byte-custody proof](../../outputs/preservation/leaflab_bridge_56910177_20261020/custody-proof.json),
[native JSON audit](../../outputs/preservation/leaflab_bridge_56910177_20261020/native-audit.json)
and [confirmed Stop receipt](../../outputs/bridge_comparisons/20261020/provider-stop-receipt.json)
are different gates, not interchangeable completion labels.

The one post-Stop [analysis publication](../../outputs/bridge_comparisons/20261020/final-analysis/complete.json)
binds analysis SHA256 `b1f5c4621d5cae96c03246da7d7dadd57ea5ea327025c1e8faaebfe065117ed6`.
Main separately checked all six mean points, nine contrast points, eighteen
seed rows, all paired-count supports and physical/shared cost decomposition;
it did not replay the bootstrap or original adaptive assessment.
The [registered Statistics review](../../outputs/bridge_comparisons/20261020/final-statistics-review.md)
accepted the saved analysis C0/I0/M0 and this narrative C0/I0/M1. Main integrated
the sole minor wording correction: standalone allowances are per hypothetical
training run, not per deployment. This is independent internal AI review, not
human or institutional scientific approval.

Storage policy is now purpose-based: retain concrete paper/submission,
reproducibility, demo/runtime and unique-result needs, not every working copy.
The [first cleanup ledger](../../outputs/bridge_comparisons/20261020/storage-cleanup.json)
records 180 archive-backed expanded duplicates removed (2,268,232,108 bytes),
with the canonical archive and currently required endpoint JSON retained.
The [public-cache ledger](../../outputs/bridge_comparisons/20261020/public-cache-cleanup.json)
records fourteen verified public/duplicate pretrained shards removed
(61,420,395,592 logical bytes). Public Qwen recovery uses recorded exact public
revisions; duplicate Gemma-kit recovery uses the retained admitted store copy.
Small metadata/licenses/configs remain. Actual free disk was about 33 GiB after
that cleanup; logical deleted bytes and observed free-space changes are not
equivalent on APFS and include background activity. Nothing was moved into Trash
as a substitute for freeing space. The bounded [second cleanup pass](../../outputs/bridge_comparisons/20261020/storage-second-pass-cleanup.json)
then removed 81 additional hash-verified archive-backed expanded binaries
(1,615,315,790 bytes), preserving their three canonical archives, inventories
and non-target metadata. Final observed free space was about 34.1 GiB. Larger
release/reliability-bank trees were retained where no trusted recovery mapping
was established; this was not a claim that every possible cache was inspected.
Canonical archives preserve scientific recovery.

## Contribution, self-review and handoff

Affected rubric areas: controlled experimental design, implementation depth,
reproducibility, evaluation/critical interpretation, technical communication and
academic integrity. No grade, novelty, student authorship or human acceptance is
inferred from automated execution or internal AI review.

Existing A/B implemented the additive target/native recipes; C supplied paired
analysis/integration; registered technical and Statistics owners supplied bounded
reviews. Main integrated, executed the approved six-fit queue, audited/preserved,
stopped compute and wrote this report. RC maintains contribution/weekly/status
records. Original scientific records and app behavior were not changed by this
results integration.

Files added by Main closeout include this report, final saved analysis and its
manifest, small audit/Stop/cleanup receipts. Self-review: six-only execution,
reuse/no-test boundary, fixed endpoints, coupled uncertainty, conditional claims,
once-only shared costs, custody and actual Stop are explicit. Remaining handoff
is narrative/figure/thesis integration and human academic/submission review, not
new training or automatic provider lifecycle action. Tomato remains the default
application task; this report does not deploy live Flowers inference.
