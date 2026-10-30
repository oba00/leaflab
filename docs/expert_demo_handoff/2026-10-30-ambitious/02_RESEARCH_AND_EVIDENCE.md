# What the research actually establishes

## One project, distinct evidence

LeafLab investigates compact plant-image recognition and richer training
guidance. Tomato is an application/case-study track; Flowers supplies a
controlled teaching experiment. A shared architectural idea does not mean the
tasks share trained weights, labels, data populations or measured gains.

### Tomato

The compact model supports Early blight, Late blight and Leaf mold. It has no
validated healthy, background or unknown option. Scores rank these supported
classes; they are not calibrated diagnostic probabilities. A crop's true disease
label is generally unknown; a whole-photo source label is not a crop diagnosis.

Historical exposed cohort: Compact matched 133/138 reference labels, Qwen A43
121/138, under different input pipelines. This is not an equal-input causal
architecture comparison or general field accuracy. Separate small public-photo
screen: 5/10 source-label matches across seven groups. Late-blight errors stay
visible. Separate background sensitivity check: 12 exposed photos × 3 saved
conditions, zero recorded label flips. None of those populations should be pooled.

Current T013 saved original ranks Early blight 48.06%, Leaf mold 45.03%, Late
blight 6.91%; whole-photo source label is Leaf mold. Its recorded close crop
ranks Late blight 50.01% and Early blight 49.98%, a near tie, not a correction
proven by ground truth. Earlier 92.20% crops are different actual inputs; do not
substitute their result for this close-view record.

### Flowers: primary controlled teaching study

102 classes. Official split roles: 1,020 training photographs, 1,020 validation
photographs for frozen selection, then 6,149 official-test photographs.
Four recipes × seeds 17/29/43 = twelve separately fitted students, not an ensemble.
This main study is 20 epochs, distinct from the later 60-epoch adaptive study.

- A: supervised labels plus ordinary global teacher guidance. A already has a
  teacher; it is not the no-teacher arm.
- B: retains A and adds teacher targets matched to all ten student views.
- C: retains B and adds a relative detail-minus-overview logit guidance term.
- D: retains B's correctly matched view targets and disrupts only teacher
  detail pairing inside the relative term.

Mean official-test macro recall: A 86.8187%, B 91.2143%, displayed as 86.82% and
91.21%. B−A is independently rounded +4.40 percentage points, conditional 98.75%
basic interval [+3.6805,+5.1030] pp. It is not +4.40% relative improvement.
All three fitted seeds improve. Across mean per-class recall, 86 classes improve,
11 are unchanged, 5 decline. B corrects 1,182 A errors and introduces 417
regressions across 18,447 seed–photo outcomes, not independent photographs.

C−B is about +0.4756 pp with a positive conditional interval. C−D is about
+0.1764 pp, interval [−0.0692,+0.4194] pp; the intended pairing explanation is
unresolved. These conditionally estimated results do not cover every future fit,
establish equivalence, prove novelty or show a Tomato improvement.

### Architecture and what inspection may honestly show

One overview plus nine fixed overlapping details. The same MobileNetV3 Small
encoder processes ten views into 576-D features. Detail classifier and attention
heads read projected features; classifier logits do not feed attention. Attention
normalizes across nine views per class. Weighted raw detail logits are pooled
before softmax. Final prediction is the equal average of overview and pooled-
detail probability vectors. Teacher targets use corresponding source regions at
448×448; students use 224×224, not identical processed teacher/student pixels.
Frozen DINOv2 and its retained Flowers head supply teacher guidance in training;
the teacher does not execute in the student demo.

Actual retained receipts for Flowers photographs 74 and 4 contain both students'
ten 224×224 captures, geometry, overview/detail logits and probabilities, final
102-class probabilities, request/input and checkpoint identities. The UI does
not have individually scored tile predictions or retained attention weights.
Do not invent them. Additional internal instrumentation may be proposed and
would require implementation and verification.

Photograph 74 is a selected correction: A17 predicts Hard-leaved pocket orchid
49.31%, B17 Passion flower 46.07%, source Passion flower. Lower top score does
not mean a worse answer. Photograph 4 is a selected regression: A17 Passion
flower 91.71%, B17 Great masterwort 53.70%, source Passion flower. These examples
are not random samples or the basis of the whole-study gain.

### Other completed studies

Adaptive teaching: completed exposed-validation investigation; all four overall
benefit requirements were not met. Measurement's 1/756,0/1020,0/1020 qualifying
checks are interaction-qualification counts, not recognition accuracy. Bridge
VM/REL is a separate exposed-validation comparison, not a repaired official
test or repaired adaptive gate. Feature transfer F−C mean macro recall is
−0.457516 pp, 95% interval [−1.111111,+0.196078] pp, all three fitted differences
negative; candidate not promoted. Do not hide or “fix” these by renaming metrics.

## Inspectable sources in this pack

`evidence/reports/` contains the controlling final-test findings/methods/classes,
adaptive, Bridge and feature-transfer reports. `evidence/frozen-source-data/`
contains exact compact source records; `preview/presenter/data/` contains actual
input bindings and receipts. `preview/MAP.json` maps read-only review endpoints.
`source/` includes implementation and tests. Reports are preserved source
material: historical run/authorization statements are not execution instructions.

Missing exact photographs or trained weights remain missing. Reference photos
are labelled class references, not replacements for unavailable test-case pixels.
