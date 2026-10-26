# LeafLab evidence audit v1 — development protocol

## 13 October addendum — automatic disease-only v2

Human asks for an automatic AI workflow, not a human-review project. The new
`leaf_evidence_disease_audit_v2` reuses published native PlantSeg disease annotations
without claiming new human review.19existing validation originals (5earlyblight,
3lateblight,11leafmold),3retained VLM conditions,12trials each =684calls. No training.
Omit leaf-only/background-only interventions; they need whole-leaf definitions.
Equal-area controls sample outside the disease annotation across the image, not
verified healthy leaf tissue. This is a distinct control domain/protocol, not a
silent revision of v1 or historical results. Report these limits explicitly.
No hand-drawing prerequisite or invented automated whole-leaf mask. Optional v1
annotation tooling remains separate. Original14-trial protocol below is preserved.
No untouched test is opened; final confirmation and targeted adaptation are not
finished by this development audit. Native connector now implemented/generated-
tested; actual audit outputs still await an authorized GPU run.

Question: **Does adaptation improve disease recognition through visual evidence,
or change label behaviour and background dependence?**

This is the approved first engineering milestone, not a completed study or a
claim of novel masking/LoRA. The user-supplied literature review motivates it;
its external references are leads, not independently verified citations here.

## Paired design

Use the same reviewed development originals and conditions throughout. Keep
sources separate, retain original-leaf group IDs, and never count altered views
as independent samples. Preserve existing split assignments and all historical
results. This version refuses held-test inputs. The untouched confirmation cohort,
sample-size rationale and final inferential protocol remain prospective.

Each image/condition receives eight visual trials with canonical label order:
original, whole-leaf only, background only, disease removed, equal-area non-disease
removed, disease-focused crop, uniform blank, and different-label/group mismatch.
Add five other original-image label permutations and one original-image mapped
A/B/C prompt: **14 trials total**. Do not cross image and wording interventions.

Both masks require explicit review/uncertainty. Control removal samples non-disease
leaf pixels deterministically using the original file hash; pixels are gray128.
Disease crop is the tight mask bounding box. Controls are area-matched only.
Changed shape/texture, crop scale, incomplete symptom masks and unusual blank
inputs limit any interpretation. Ground-truth regions are audit inputs, not a
deployable localization claim. No attention-to-lesion relabelling.

## Separate reported outcomes

| Outcome | Definition and denominator |
|---|---|
| Recognition | Correct canonical-original answers / all original images; missing and invalid are unanswered, not dropped. Per-class recall and supported-class macro-F1 accompany counts. |
| Intervention sensitivity | Label flips / pairs with valid original and valid intervention answers; not intervention accuracy. |
| Disease-control contrast | Mean of `flip(disease_removed) − flip(control_removed)` on leaves with all three outputs valid. |
| Adaptation evidence change | After-minus-before contrast on the **same** leaves with all six outputs valid; corrected-original higher/same/lower counts also shown. |
| Option-order stability | Identical parsed labels across all six permutations / leaves with all six valid. |
| Answer-ID behaviour | Canonical-name and mapped-ID answers agree / pairs with both valid. |
| Recognition change | Corrected/regressed/unchanged counts where both models return valid canonical-original answers. |

Report all missing/invalid/failed counts and pair denominators. Absent support is
unavailable, not zero. Label changes are categorical sensitivities, not calibrated
probabilities, likelihood differences, causality or statistical significance.
No automatic winner or improved-grounding verdict. No view-level confidence
intervals. Future uncertainty must cluster by original leaf and account for source
and multiple comparisons. Any region-selective training extension is conditional
on the audit, not part of this implementation.

## Reproducibility and boundaries

Pin source image/mask bytes, model/checkpoint/recipe, prepared pixels, exact prompts,
all raw outputs and strict parse status. Six permutations use the retained exact
label parser, not case/punctuation repair. Preserve failed/incomplete runs; no hidden
retry. Main validates source/generated behaviour; human annotation review and a
real prompt-capable native connector are still required. The generated demo is
separately labelled and cannot count as research evidence.

Implementation and file handoff: [operator contract](../../experiments/leaf_evidence_audit/README.md),
[demo guide](../guides/leaflab-evidence-audit.md),
[design](../superpowers/specs/2026-10-13-leaf-evidence-audit-design.md).
Rubric: research question, controlled methodology, implementation depth, evaluation
and communication. Assumption: reviewed masks identify relevant but not necessarily
exhaustive disease evidence. No empirical benefit or independent acceptance claimed.
