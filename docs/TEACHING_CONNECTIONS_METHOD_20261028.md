# A-090 — Teaching connections: method and claim boundary

28 October 2026 · Member B — Vision-Language Models and Prompting

Status: bounded, text-only method support for Main and Member A's UI repair.
This is not new scientific approval, a model evaluation or an implementation
review. Only this document is changed.

## What actually differs between A and B

Both recipes train the same Compact architecture with the same ten student
views: one overview and nine detail regions. They keep the same final fusion,
hard-label learning and global distillation target. They are **separately trained
checkpoints**, not one checkpoint changing when the demonstration switch moves.
The teacher is a frozen **vision-only DINOv2 ViT-B/14 plus a Flowers classifier**,
not a VLM or a language-prompted teacher. [M1, sections 1, 3–5]

Here, distillation means using teacher class-score guidance as a training
target, not copying photographs. The decisive distinction is its destination:

| Connection | A: ordinary distillation | B: view-matched distillation |
| --- | --- | --- |
| Global teacher class guidance → final fused student answer | Present | Present, unchanged |
| Corresponding teacher guidance for view j → individual student view j, for all j = 0…9 | Absent | Added for all ten views |
| Student overview/detail processing and final fusion | Present | Same procedure |

In the completed method, `G = 0.75 H + 0.25 K_global`; **A = G** and
**B = G + 0.25 V**. `K_global` supervises the final fused distribution. `V`
averages corresponding-view distillation over all ten individual student view
logits, with temperature 4. It is not the pooled detail answer copied nine
times. These are training-loss coefficients, not inference mixture weights;
adding V does not renormalize G. [M1, section 5]

Keep hard-label learning marked as retained in both modes. If expanded,
H averages the overview and pooled-detail branch cross-entropies; do not
silently replace it with cross-entropy on the fused probabilities. The final
answer averages overview and pooled-detail branch probabilities, not ten
independent teacher votes. [M1, sections 3 and 5]

## Safe page and diagram labels

Show **one actual selected student capture**, with its retained view index and
bounds. Do not duplicate that photograph under a teacher heading, even with a
"same-region illustration" disclaimer. Teacher guidance must be symbolic.

Suggested labels:

- "What was added during training?"
- "Actual saved student input · view j"
- "Training-time guidance · symbolic; score values not shown"
- "Global teacher target → final fused student answer · present in A and B"
- "B adds corresponding-view guidance for all ten student views"
- "Selected connection highlighted; the other nine remain part of B"
- "This switch changes the method diagram—not training, inference or weights"

Keep all ten student-view nodes in both modes. In A, suppress only the added
corresponding-guidance connections, not nine student inputs or the global
connection. In B, show the whole ten-view connection family, not just the
currently selected connection. One bundle label, "0.25 × mean view-guidance
loss", avoids implying ten separate unaveraged 0.25 additions. [M1, section 5]

Index matching means corresponding original-coordinate regions. Student inputs
were resized to 224 × 224; aligned teacher inputs to 448 × 448. This does not
mean identical pixels. The unchanged **global** teacher target used historical
center-crop preprocessing; do not label that target as a verified full-frame
teacher photograph or confuse it with aligned overview target 0. [M1, 3–4]

All ten targets are view-conditioned, but they **need not have ten different
numeric answers**. No such numeric diversity is demonstrated by this page.
Use indexed symbolic nodes, not invented probability bars, class names or
confidences. Guidance arrows mean loss supervision, not attention, lesion
location, feature alignment or a running teacher. Crop-teacher reliability was
not established by the completed study. [M1, sections 4–5]

## Available evidence versus unavailable display outputs

The existing retained reader admits a packaged historical **B / seed 17**
student response in a private display session. Its pin specifies:

- model ID: `flowers_fixed:view_matched:17`;
- request: `286d79f7449a47f0bad9193c066fc07d`;
- logical source: `EVIDENCE/retained-qa-flowers-response.json`;
- payload: 866,837 bytes, SHA-256
  `47a5be5e59922050cc56fd57c2c95117dde8c82e2f8edd415d772778003d702b`.

These are inspected **metadata pins**, not a fresh payload/image read in this
task. The existing reader requires the pinned source and ten admitted captures;
it must not use a user's live session or submit work. [M3–M5]

| Safe to show with its source | Not supplied as evidence to this method view |
| --- | --- |
| The selected actual student capture, index, bounds and retained response identity | Actual teacher photographs or paired A/B teacher capture sets |
| A symbolic description of the frozen A/B loss connections | The numeric teacher global/per-view targets or student per-view predictions |
| Separately labelled, fixed completed-study A/B metrics | A newly measured score, learning curve or A/B result for this selected picture |

The historical B/17 example is not a paired A/B forward comparison or an
official-test case photograph. If its recorded final fused result is exposed,
identify it as that historical result—not an answer generated by selecting A
or B. The method study retained offline teacher targets; **not loaded by this
page** does not mean those research caches never existed. Do not load those
caches, models or images to fill this diagram. [M1, section 4; M3–M5]

## Fixed result cue and explicit B−A link

A small, static cue is useful: **"Completed-study mean macro recall:
A 86.82% · B 91.21% · B−A +4.40 pp."** Both endpoints must stay visible and
unchanged in both diagram modes. This is a completed comparison of separate
fits on the same 6,149 official-test photographs: equal-class macro recall,
averaged across the three fitted seeds 17/29/43, not an ensemble or the selected
picture's accuracy. Rounded endpoints and delta come independently from source
precision; do not recompute +4.40 by subtracting printed endpoints. [M2, 1–3]

Use an explicit **"Open completed B−A comparison"** action. It must select the
actual `b-a` contrast in the existing Flowers comparison, not merely open
`tool=flowers` with a previously held C−D contrast. Preserve valid presentation
context, clearing a record ID if it belongs to another contrast. Main owns that
navigation integration. The existing comparison supplies the full results,
harms and conditional interval; no Compare values or interpretation change.

Do not animate 86.82 into 91.21, display "training" progress, or imply the
illustrated connection proves why a particular class improved. B−A supports
the complete added supervision recipe in this study, not a demonstrated causal
explanation for each prediction. [M2, section 3]

## Misconception checks for Main's bounded UI review

1. A and B both retain the global-target → fused-answer connection.
2. B adds guidance to **all ten individual views**, including overview 0;
   selecting view j highlights rather than creates that family.
3. There is one actual student image and no teacher-photo substitute.
4. No target/prediction numbers are invented, nor are ten distinct numeric
   teacher answers claimed. DINOv2 is identified as vision-only.
5. A/B selection changes the symbolic recipe only. It cannot imply a live
   teacher, training, weight swap or a paired image-level A/B measurement.
6. The study cue stays fixed; its B−A action opens B−A. The diagram does not
   establish selected-crop correctness, calibrated confidence or a class-level
   mechanism.

## Evidence, verification and handoff

Sources inspected read-only in the publisher checkout:

| ID | Source | SHA-256 of inspected text |
| --- | --- | --- |
| M1 | [Completed view-transfer methods](research/FLOWERS102_VIEW_TRANSFER_METHODS.md), sections 1, 3–5 | `9e347194aee588d9ec5648b19eda6d4990949a4f9b029be256c949983ea66697` |
| M2 | [Final-test findings](research/FLOWERS102_FINAL_TEST_FINDINGS.md), sections 1–3 | `1c48a7f76755d2ab157452c02c79c9d20ba976f582036c62ac1d240339d635b4` |
| M3 | [Retained example pins](../apps/contact/src/walk/data/pins.json), `examples.flowers` | `2a14986e52df15fae0992a77a1e01bad59dd117db356879f9d77623df4c02f68` |
| M4 | [Retained-source reader](../apps/contact/src/walk/assets.ts) | `139c7e308c03960b8112ad820212175ea6dbd94a010900fa55a911b1f3d25205` |
| M5 | [Private teaching reader](../apps/contact/src/light-table/teaching-data.ts) | `57e898cdb1ace9e8bc437b79d72c344b013a35f4be83f889a3062c91e3d13794` |

Verification status: source text and metadata inspection only. No image,
model, tensor/feature array, teacher-target cache or native run was opened;
no old audit/experiment was rerun. Numbers above quote the existing final-test
report; no outcome reconstruction or fresh performance verification is claimed.

Assumption: the completed method record and retained admission pins remain the
approved sources. A missing/mismatched display source must stay unavailable,
not be replaced by a synthetic teacher picture or inferred scores.

Rubric effects: method explanation, implementation clarity, source traceability,
reproducibility, demo/viva and academic integrity; scientific results unchanged.

Self-review: distinguishes fused-output KD from individual-view KD; keeps the
global target and hard labels in both modes; separates symbolic guidance from
actual student pixels and fixed study evidence. No novelty, deployment,
institutional, human-approval or new scientific-approval claim is made.

Files changed: only `docs/TEACHING_CONNECTIONS_METHOD_20261028.md`.
Limitations: no app/test/build/browser review, assistive-technology check or human
comprehension/projector rehearsal was performed here. Next handoff: Main
Supervisor integrates these boundaries into Member A's UI repair and its one
bounded review; Main remains the sole normal user-facing coordinator.
