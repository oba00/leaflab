# A-093 — Tomato + Flowers Field Guide

Implementation verification, 28 October 2026. New local preview:
<http://127.0.0.1:52709/contact/#/tomato/guide>.

## What changed

One image workspace, Tomato first, Flowers permanently beside it. Choose a
supplied example or your own JPEG/PNG/WebP and explicitly run the existing
frozen local model. Tomato returns its real three-class answer. Flowers runs
the existing A17 ordinary and B17 matching-view students on identical original
bytes and returns both actual labels and complete 102-class scores.

The existing Flowers typography and ivory/forest/lilac/terracotta palette are
retained. A brief result reveal follows real completion; it never counts up or
simulates training. References open beside the exact result input. Research,
methods, old instruments and frozen negative findings remain same-app detours;
returning keeps the photograph and completed answer. Explicit old URLs and
older user tabs/notes/results were not replaced or refreshed.

No training, new teacher extraction, image/model download, rental, remote
operation, public upload or Git commit/push occurred for this implementation.

## Exact runtime and assets

- Python3.11.15 / Torch2.11.0 / torchvision0.26.0 / NumPy1.26.4 /
  Pillow12.2.0; CPU float32, two threads. Existing canonical environment reused.
- A: `flowers_fixed:ordinary:17`, original selected epoch15, checkpoint
  `4567916acdc75fb71ab650c79a5c12a4d83fd786c342664f59e88c40b548d41e`.
- B: `flowers_fixed:view_matched:17`, original selected epoch20, checkpoint
  `b61d25a51d2f803040626f876c0a39963330d623939f2016fb82bc7a7fde5cfd`.
- Tomato: `tomato_compact:cross_source:20260926`, checkpoint
  `cf9f5767562bd2bebb16b0c7315a21b63b4d18c95cd72d7b6f3c88273f7043ad`.
- Original flags, architecture, preprocessing, ten-view geometry/class order
  and fusion preserved; model-state checks surround inference. Two student
  forwards per Flowers pair, no teacher/controller/optimizer step.
- Metadata-only catalogue: all10 public Tomato photos, three explicitly
  selected historical Flowers examples, six Tomato training references and
  two training references per each of102 Flowers classes. Exact image
  size/SHA/membership/rights checked; no image bytes, datasets or weights in Git.
- All13 example JPEGs were read back and hash-checked. Constructing/reading the
  catalogue imported no Torch/Pillow/NumPy. The image endpoint is authenticated,
  read-only, bounded and allowlisted; it accepts no HTTP filesystem path.

## Actual model execution, not generated tests

Main checked A and B on previously exposed validation photographs17 and212.
Both predicted labels and all probability/overview-logit/detail-logit values
matched original retained CUDA validation records within
`1e-5 + 1e-5 * abs(reference)`. These are compatibility checks, not a new test
accuracy estimate. Observed two-request wall times were2.91s and2.11s on this
CPU environment; not a latency distribution or benchmark comparison.

Six predeclared demo photographs were then executed once through the real
service and checked against the existing exact source/reference records:

| Photograph | Actual A / Tomato answer | Actual B answer | Declared source reference |
| --- | --- | --- | --- |
| EPPO8363 | Late blight | — | Late blight, expert publisher |
| Bugwood5632433 | Early blight | — | Early blight, expert publisher |
| Commons61514768 | Early blight | — | Leaf mold, community publisher |
| Flowers74 | Hard-leaved pocket orchid | Passion flower | Passion flower |
| Flowers254 | Siam tulip | Water lily | Water lily |
| Flowers4 | Passion flower | Great masterwort | Passion flower |

No missing predicted category was invented. Tomato saved score vectors also
matched. These selected examples include both corrections and regressions;
they are not a representative sample or a new generalisation claim.

Compact native receipts, model/input IDs and source hashes are in the task's
private local QA folder:
`/Users/virayatta/Library/Application Support/LeafLab-FieldGuide-A093-20261028/qa/`.
No models were copied or expanded there.

## Browser execution checkpoint

Main used a new task-owned Ego workspace22, p1. Protected old user spaces and
the A-092 preview56515 were not claimed, navigated, refreshed or closed.

Observed actual browser checks:

- Fresh entry selects Tomato, with both task buttons and one explicit run.
- Actual Tomato Late-blight match and the community Leaf-mold disagreement.
- Flowers74 actual correction and4 actual regression; both labels/scores and
  the source reference remain visible. Switching tasks retains separate inputs.
-102 score rows and all10 actual prepared captures expand and load.
- Class reference comparison uses exact source pixels; Escape restores its
  actual opener. It is a training catalogue, not similarity search/attention.
- Research B−A detour preserves the selected image/result and exact guide
  return; complete study gains, losses, pairing control and older pages remain.
- A file-chooser upload of photograph212 (not a supplied example) produced both
  actual King-protea answers. UI correctly assigned no reference/correctness
  label to the upload; it did not use the known label as a prediction.
- Going offline after accepting that real request stopped polling with an
  explicit unresolved known ID and held the previous result. Restoring the
  connection and selecting recovery fetched that exact completed ID. Generated
  tests separately verify recovery is GET-only with no second POST.
- Invalid Markdown-as-image selection kept the prior result explicitly
  previous and disabled new submission; it did not run the old image silently.
- A native Space activation completed an actual Tomato request while reduced
  motion was emulated. The result appeared without the reveal animation.
- Blocking one exact reference image showed an unavailable state, not a
  substitute. Unblocking and Retry loaded that same URL and moved focus off
  the removed retry control.
- Native JSON downloads for a Flowers example and own-file result completed;
  byte/schema/model/input validation is included in final verification.

One browser harness wait used an incorrect selector (`.fg-guide` instead of
`.field-guide`); the existing space was inspected and reused, not recreated.
An observation-only fetch counter missed the already captured fetch function;
its empty count was not used as inference/retry evidence. The actual known-ID
recovery and exported result were verified separately. Neither harness issue
triggered duplicate native requests.

## Verification and final handoff

Final source typecheck passes. All982 frontend tests pass, with zero failures,
skips or cancellations. All176 affected backend tests pass, including
the native-service, strict-asset, HTTP/authentication, pinned catalogue and
PNG package-data patterns.
Two old source assertions expected the former two-instrument busy expression;
they were updated to require the new three-instrument guard, not removed.
Focused cross-tool/entry tests pass9/9; Field Guide tests pass26/26.

The final manifest contains18 assets /8,889,540bytes, below the unchanged10MiB
cap. Every actual served asset matched its expected status, bytes, SHA and MIME,
including all fonts. Both original botanical PNGs match their source bytes;
only base64 transport duplication was removed. Three actual downloaded JSON
exports passed strict JSON, model/request/input/class-vector identity checks.
`qa/delivery-verification.json` records hashes and sizes. The bundler's font URL
and large-chunk warnings remain informational: actual font serving was checked;
no claim of a clean warning-free build or advanced code splitting is made.

Existing Member C completed the single combined internal source review on
requested6.1SolMax: ACCEPT C0/I0/M1, no blocking findings. Its only minor was
PNG inclusion in future installed packages. Main verified that omission with
a failing test, added the explicit PNG package-data pattern, and passed the
final static suite. No actual wheel distribution was built/published. C's
generated/source checks are distinct from Main's native/browser evidence and
from independent human/scientific approval. A and B are finished/frozen.

Final browser deltas: Instrument Sans and explicit0–1 units are served; all10
Tomato examples and sideways browsing are labelled. The A/B reference selector
changes the catalogue photographs for the chosen actual predicted class while
preserving both answers and sending zero new native requests. Actual1440×1000
Tomato and1280×800 Flowers captures show loaded photographs, both visible task
buttons and no page-horizontal overflow. The first1440 capture caught image
loading; it was replaced only after the exact photograph loaded.

Existing native service limits remain: one worker at a time,120s bound,
8MiB input/result bounds and at most16 accepted requests per server lifetime.
Export completed results before a deliberate fresh server session. No automatic
retry, quota increase, model change or GPU request is introduced. Main's QA used
15 accepted requests; a fresh task-owned runtime restores the full budget before
the clean user handoff, without restarting any older user runtime.

The QA server69322 and its resource-tracker child69686 closed normally before
the fresh local server83777 started on the same52709 port. Native availability
for Tomato and Flowers, idle controller and no running jobs were checked with
metadata GETs only. The clean p2 opens Tomato with a loaded original photograph,
both task buttons, all10 examples, loaded fonts and zero inference so far;
the full16-request budget is available. `qa/local-runtime-handoff.json` records
the local identity without credentials. The older protected56515 URL did not
respond at post-check; no restart, takeover or other mutation was issued to it.
No claim that that historical server is still running is made; its stored build
and user tabs were left untouched.

The new task-owned build/QA/workspace uses about12MiB, within the admitted16MiB
allowance; storage reserve checks pass. Canonical weights/images/environment
were reused, not copied. Main removed its temporary dependency symlink after
verification; canonical dependencies remain. Source is unstaged/uncommitted and
not pushed. Keep this distinction from a published/team-installed release.

Browser handoff completed: workspace22 was finished once, keeping only the
clean result-p2 for the user and closing task-owned QA-p1. No later browser
operation was issued. Old user-owned/unmanaged pages were not part of this
workspace or cleanup. No internal implementation/review/compute run remains;
next is human tryout of the working local demo, not another planning cycle.

## How to demonstrate it

1. **Tomato:** “Here is the application: a small model reads a leaf photograph.
   Its category can be compared with labelled examples, but it is not a plant
   diagnosis.” Click **Read this leaf**. Show the source-label disagreement too.
2. **Flowers:** “To study better teaching under a controlled setup, we used
   Flowers. The same photo goes through two separately trained students.”
   Click **Compare A and B**. The changed category is an actual model output.
3. Show the labelled regression, then the whole-study86.82%→91.21% macro recall
   and+4.40pp finding, including1,182 corrections/417 regressions across
   seed–photo records. Neither this live pair nor Tomato inherits that mean.
4. Choose another photo; compare its output and catalogue references directly.
   Open the full study only if someone asks about controls or provenance.

## What still genuinely needs research

No new training is required to use this demo. It does **not** repair Tomato's
public-photo5/10 source-label match result, provide healthy/unknown rejection,
calibrated confidence, disease diagnosis or treatment advice. Better field
reliability requires a separately justified data/model remedy and a fresh,
properly grouped held-out check—not UI changes or repeated exposed examples.

Reference selection is a deterministic class lookup, not learned retrieval.
No new similarity/attention/explanation capability is implied. Physical
projection, native browser200% zoom, screen-reader testing and human presenter
acceptance remain separate, unperformed gates. No claim that everything is
perfect follows from generated tests or internal AI review.
