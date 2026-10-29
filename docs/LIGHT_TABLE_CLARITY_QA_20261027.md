# Desktop demo clarity — verified correction pass

27 October 2026. This supersedes the navigation/defaults in the earlier
[light-table acceptance](LIGHT_TABLE_QA_20261027.md), without replacing its history.
Existing saved results only. No training, inference, model download or GPU action.

## What changed

- **Tomato crops → Flowers teaching → findings**, with Background check explicitly
  optional. Tomato remains the fresh-entry default. Existing deep links and notes
  are preserved.
- Both Tomato photographs name their immutable saved answers. The hypothetical
  weighting remains separate. All six responses from both selected illustrations
  remain visible below the instrument, with an accessible jump above it.
- Flowers leads with the whole-study **86.82% → 91.21%, +4.40 pp** macro-recall
  comparison. All four contrasts, all 102 classes, three seeds, corrections,
  regressions and the unresolved pairing control remain inspectable.
- Background starts at source-order specimen 01 / Dark, not the largest effect.
  Original alone is reference-only. All **24 comparisons / 12 photographs** share
  one symmetric scale, including exact zero, tiny changes and increases.
- Complete retained evidence is not claimed to be an unbiased sample. Tomato's
  ten-photo public diagnostic remains one click away, including all failures.

APERTURE was considered as inspiration, not a replacement specification. Its
prominent paired study result and training-versus-prediction explanation informed
this pass. The existing Flowers theme and Tomato default stay; the proposed
largest-background-effect opening was not adopted. No archive assets or model
files were duplicated.

## Fresh verification

**916 frontend tests passed, zero failed; full TypeScript and production build
passed.** New regressions were observed failing before the corresponding fixes.
Backend behavior did not change in this pass; the previous 106 backend passes
are historical evidence, not a newly rerun result.

Main used Ego Browser **TaskSpace 6**, p1, against
**http://127.0.0.1:49824/contact/**. Prior user runtimes, tabs and unsaved work were
not replaced. APERTURE was inspected separately in p2 within the same test space.

| Actual-browser check | Observed result |
|---|---|
| Fresh entry and progression | Tomato default; explicit Flowers navigation; Continue to Flowers; findings do not require the optional check. |
| Tomato | Both cases and all six responses; ten 224px captures; capture 8 exact geometry; translucent region hover; recorded answers unchanged by 50.02% hypothetical weighting. |
| Flowers | Four contrasts, each with 102 fixed-order cells. Positive/zero/negative counts: 86/11/5, 86/10/6, 41/33/28, 30/49/23. Loss at class 2; class 20 has one correction and one regression despite zero net change. C−D still crosses zero. |
| Background | All 24 Light/Dark selections decoded matching 256px images. Every displayed delta matched the authenticated source. Original renders one reference score, not a self-comparison. |
| Notes and export | Three notes preserved across tools and refresh. Actual JSON download has `new_inference:false`, `scientific_record:false`. Restore recovered E02/crop/capture8/50.02%/open precision and B−A/class2. |
| Detours | Public diagnostic, fixed, adaptive, bridge and atlas returned the held tool and selection. Waiting for saved-source readiness restored focus to the public-check opener. Modal Escape returned notebook-opener focus. |
| Interaction | Home/End class navigation; replay settles; manual and system reduced-motion retain results with zero running spatial effects; presenter mode stays within the desktop width. |
| Desktop | No horizontal overflow at 1280×800 and 1440×1000. At 1280 both original photographs and Unfold actions fit above the 709px observation trail; E01/E02 action bottoms 693.04/694.77px. |

The instrumented connected interaction round recorded zero uncaught application
errors and zero non-GET requests. A QA logger was initially lost after navigation;
the replacement was scoped to the actual loaded document. A later hash-only
navigation retained the prior bundle; a full reload and explicit JS/CSS identity
check corrected that verification step. Neither was counted as an application pass.

Browser inspection found and corrected the all-results table burying Tomato's
photographs, short-window clipping, and the real answer pair appearing below the
hypothetical panel. Review also corrected the 12-photo / 24-comparison wording.
See [the combined internal review](LIGHT_TABLE_CLARITY_REVIEW_20261027.md).

## Build and handoff

Final isolated build: **16 assets / 10,422,604 bytes**, below the unchanged 10 MiB
allowance. Entry `index-dMt3vwvV.js`; stylesheet `style-B6_gSj8y.css`. Existing
absolute-font and large-chunk build notices remain visible; fonts are included in
the manifest and render in the browser. No dependency installation was needed.

The preview/build/workspace and four useful screenshots plus the small notebook
export are under `~/Library/Application Support/LeafLab-LightTable-20261027/`.
Earlier preview 63643 remains intact. This pass is local; no commit or push of
mixed prior work was authorized or performed. TaskSpace 6 finished exactly once,
keeping only p1 at the Tomato opening with three QA observations preserved;
the reference tab closed. Final page identity matched the JS/CSS above and its
instrumented log had no application errors or writes. Final entry HTML and CSS
HTTP bytes matched the local build. Removed only the task-created dependency
symlink; canonical installed dependencies and all older user runtimes remain.

The subsequently supplied Flowers feature-transfer proposal is assessed
[separately](research/FLOWERS_FEATURE_REPAIR_REVIEW_20261027.md). It does require
new training to test a new result; none was started. It does not change the demo
acceptance, saved study outcomes or original adaptive criteria.

## Remaining limits

No new training is needed for this demo. It does not repair the observed public
late-blight weakness or establish field accuracy. Crop reference labels and
official-test case photographs remain unavailable rather than invented. The
adaptive result remains negative and the pairing control unresolved. Physical
projection, native zoom, full assistive-technology testing and human rehearsal
remain human/device checks. Internal AI review is not independent scientific or
human acceptance.
