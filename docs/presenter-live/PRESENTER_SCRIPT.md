# Operate the research, rather than pad the replay

Use the live local workbench when its pinned models are available. Five minutes
is a presentation budget, not a required wait or an automatically timed video.
The presenter operates; the audience does not need to learn the interface.

## 1. Run the original Tomato photograph — about 40 seconds

Action: show Tomato, run the original once, and point to the pinned result.

“LeafLab asks how to make a small image recognizer more useful. Tomato gives us
the practical problem; Flowers gives us a separate controlled teaching study.
This is a real local run with our existing frozen model, not a new training run.
The photograph and its returned scores stay together. These are scores among
three supported categories, not a guarantee about a plant in the field.”

## 2. Change pixels, not just a preset — about 40 seconds

Action: draw one crop and submit it once. Point to the actual submitted pixels
and score differences. A second moved crop is optional, not part of this route.

“I can now choose the region myself. The model stays fixed; only its input
changes. The original answer remains on the left so we can see exactly what
changed. A draft box has no prediction until I run it. A different answer is
not automatically a better answer: the source label describes the original
photograph, and this crop has no independently verified region label.”

## 3. Change the teaching — about 40 seconds

Action: use **Continue to Flowers** after the crop (its mode is labelled),
use photograph74, and compare both students once.
Point to the photograph, the two actual categories and the reference label.

“For Flowers, both compact students receive the same photograph. They have the
same architecture, but their weights came from different teaching recipes.
A already learned from a teacher’s global answer. B additionally learned from
teacher guidance matched to the student’s views. The teacher is not running
now. We are comparing the completed students, not retraining one by pressing
a switch. This selected photograph shows a correction.”

## 4. Pull apart the completed answer — about 75 seconds

Action: open **Pull apart the answer**, then drag Whole → Nine details →
Together. The visible snapping track, buttons, focused arrow keys and1/2/3
select the same outputs. These are three
discrete measured outputs, not adjustable fusion weights or another model run.

“Both whole-photo branches recognize passion flower here. A's nine pooled
details strongly favor another flower, and its final answer becomes wrong.
B's detail winner is also wrong, but its fixed combined answer matches the
source. A correct final result does not mean every branch was correct. These
are the actual captured inputs and completed vectors, not an attention map or
nine independent tile predictions.”

The displayed scores come from this photograph's completed result. Do not infer
the cause of training from this selected example. Whole/detail raw scores are
uncalibrated, and the original fixed combination averages their probabilities.

## 5. Keep a counterexample — about 45 seconds

Action: select photograph 4 and run the same two frozen students. Do not hide
the regression or replace it with the previous photograph’s result.

“Now I change the photograph, not the method. Here B makes a regression: the
ordinary student is right and the matched-view student is wrong. Pulling apart
its answer shows that both B branches agree on great masterwort, the wrong
flower for this source. Agreement is not a safety or verification badge. That is why
we cannot judge a training recipe from its most attractive example. These
photographs demonstrate behavior; they are not a new evaluation sample.”

## 6. Connect the demonstration to the complete experiment — about 35 seconds

Action: open the complete study once, then return to the same photograph and
selected branch.
Allow questions or one audience-chosen crop if time remains.

“The completed Flowers test covers 6,149 photographs and three separately fitted
seeds. Mean macro recall rose from 86.82 to 91.21 percent, about 4.40 percentage
points. We retained both corrections and regressions. The pairing-specific
explanation remains unresolved, and later negative follow-ups remain in the
evidence. The useful contribution is a measured teaching comparison with a
small deployed student, not a claim that every crop or every teaching idea
must help.”

## 7. Return to the failure — about 25 seconds

Action: return to photograph4 and leave its actual combined result visible.

“The examples make the model's behavior understandable. The full experiment
supports the average Flowers gain, while this failure keeps its limits visible.
The teacher is absent from deployment, and no training happened in this demo.”

## Delivery and recovery

Speak naturally; the time allocations are rehearsal estimates, not forced
pauses. If the route takes three or four minutes, finish there or use a genuine
question—do not stretch it with decorative inspections. An optional own-photo
run demonstrates general input handling, not new benchmark accuracy.

If a request is uncertain, recover that same request. Do not press run repeatedly.
Keep the last completed image/result explicitly labelled as previous. If the
local model is unavailable, choose saved replay explicitly and say so. Export
any useful native results before closing the local server; a browser reload is
not a new inference session or a way around its request limit.
