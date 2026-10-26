# Phase II teaching-policy v2 — correction contract

17 October 2026 · Approved source-only milestone · No native release

## Purpose and ownership

The Initiator approved the proposed v2 package following the completed native profile. Main implements the nested comparison and higher-precision probe measurement, verifies them on generated fixtures, and prepares the staged training protocol. A/B/C remain on hold. No replacement agents, GPU operation, acquisition, native image/model work or long-study release is included. The v1 core/profile and their preserved evidence remain immutable.

This specification fixes source behavior; the companion pilot protocol fixes a prospective study design for review. It does not claim a useful interaction, originality or recognition improvement. The [profile findings](PHASE_II_TEACHING_POLICY_PROFILE_FINDINGS.md) remain unchanged, including the unfavorable offline outcome.

## 1. Nested controllers

Use the same eight pre-outcome features and fixed-size menu as v1. Scale raw per-view features using only controller-fitting episodes, before computing polynomial or pair terms. The scaling population contains each candidate once per fitting episode, not once per occurrence in a selected set. Use population mean/std; replace zero std with1. Copy/freeze the resulting vectors. Assessment records never update scaling. All records from a snapshot group remain together.

For standardized feature x, m=mean(x), q=mean(x²), p=mean over unordered pairs(x_i⊙x_j), c=mean(x³):

| Controller | Design | Width for8 features |
| --- | --- | ---: |
| Additive | [1,m,q] | 17 |
| Nested | [1,m,q,p] | 25 |
| Cubic additive | [1,m,q,c] | 25 |

Shared blocks have the same order and scaler. Setting the nested pair coefficients to zero reproduces an arbitrary additive coefficient vector exactly, without refitting. This is function-class nesting, not a promise that independently regularized fits match. Since p=(k m²−q)/(k−1), the candidate is a restricted quadratic set-summary extension, not an unrestricted learned pair table.

Use float64 ridge least squares with an unpenalized intercept. Record unregularized design singular values, numerical rank, nullity and the rank threshold. Report condition number only for full column rank; otherwise report null rather than an artificial finite number. A binary feature can create exact polynomial redundancy; coefficient count is not effective capacity.

The shared declared ridge grid is {1e−8,1e−6,1e−4}. Selection uses complete, group-disjoint training-feedback episodes only, with MSE followed by larger ridge as the deterministic tie rule. Each candidate's scaler is fit on the fitting side only. The returned selected estimator remains fit on that side; any later refit on all historical episodes is explicit. No current episode, development label or test observation enters ridge selection. All grid fits/scores/pair computations and SVDs are charged. Cold-start scores are0; menu ties are lexicographic.

The scalar comparator remains permutation invariant. Purely additive utility contrasts and pair-gauge equivalence tests remain required. The cubic model is coefficient-count matched, not claimed to be equally expressive.

## 2. Precision-preserving probe contract

Accept finite matching N×102 branch logits. Convert each branch to float64 **before** log-softmax. Compute the unchanged probability-mixture formula:

`logp = logaddexp(log_softmax(overview64), log_softmax(detail64)) − log(2)`.

Select each photograph's true-class negative log probability without reduction. Retain ordered image IDs and all float64 losses. Require nonempty unique IDs, integer class labels in[0,101], finite matching shapes and aligned probe IDs across every candidate/repeat. Never accept a rounded scalar as a replacement for the per-photograph vector. Models/optimizer updates remain float32; no changed deployment fusion, temporary LR, training objective or tolerance rewrite is implied.

Utility is the mean of paired per-photograph reference-minus-candidate losses. For quartet order(Tac,Tbd,Tad,Tbc), compute each photograph's contrast as `−Lac−Lbd+Lad+Lbc`, then reduce with a stable double-precision sum. Do not form the contrast from four reference-subtracted scalar utilities. The result should also agree with the algebraically equivalent utility contrast within the declared generated arithmetic tolerance, not necessarily bit-for-bit for every magnitude.

Retain both repeated per-photograph loss tables, direct contrasts, utilities and utility ranges. This supports later sampling/measurement assessment; it does not itself establish a noise floor or sampling independence. Higher-precision reductions cannot repair float32 forward/update errors. A native numerical/materiality gate belongs to the prospective pilot, not a reinterpretation of v1's two tiny contrasts.

## 3. Episode integration

Reuse v1's registered-state `StateFork`, real AdamW step, batch/split contract and guarded commit. Add a versioned episode observer accepting an ordered per-photograph probe-loss callback. Validate16candidates,9four-view sets,reference/quartet,two distinct common-random seeds and exact probe IDs. Seal all controller scores before any temporary update. Use actual optimizer moments and LR; retain non-anchor assignments. Count attempts before calls and preserve failed work.

Return the same commit-gated outcome record plus precision measurements accessible through the supported API only after successful commit. Failure restores live state/RNG and releases no fitting record. This ordering contract is not a security boundary against hostile callbacks. No change to v1 functions is permitted.

The v2 package will include a generated CPU integration demonstration with independent synthetic learner objects, multiple synthetic anchor/snapshot episodes, per-photograph probe losses and explicit work counts. It is not a Flowers pilot, native profile, cost benchmark or recognition gain. There is no real-data loader or GPU launcher in this correction package.

## 4. Acceptance

Generated tests must cover exact nested embedding; pair-product identity; cubic additivity; known non-additive labels; candidate-order invariance; cold starts and ties; fitting-only scaling; disjoint ridge-selection groups; binary-feature rank deficiency; finite-value and dimension rejection; early-float64 scoring versus late scalar casting; independent high-precision formula; aligned per-image pairing; direct quartet cancellation; state/RNG restoration on success and failure; no feedback release or retry after failed commit; and complete counted fitting/scoring/probe work.

Run the existing61generated checks once as baseline, targeted red/green tests during implementation, then one combined affected regression and combined Main source/control self-review. Do not replay real profile assets. Package source/tests/specification/protocol/generated evidence with every member count,size,SHA verified. Preserve the old source archive and historical report hashes.

## 5. Deliverable and handoff boundary

Deliver a verified correction-source archive and a staged-pilot protocol, not a deployable training-run claim. The full image-training queue, broader crop/augmentation adapter, teacher-cache lifecycle, recognition evaluation, native cost controls and execution admission require their own implementation/readiness evidence before renting. No automatic200/400-epoch extension.

Rubric: implementation depth, control validity, reproducibility and critical reasoning. Attribution: Initiator's nested/pair-product and precision corrections; original Compact/DINOv2/KD work remains credited in the [review](PHASE_II_TEACHING_POLICY_REVIEW.md). Assumptions: existing feature semantics/state contract are retained; generated fixtures do not certify native behavior. Files changed: new v2 namespace/tests, specification/protocol/plan/readiness and compact records only. Self-review and acceptance evidence are recorded in the readiness handoff; no independent-person approval or scientific benefit is claimed.
