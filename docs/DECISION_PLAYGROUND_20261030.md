# Decision Playground — independent working candidate

30 October 2026. Main's candidate for comparison with the user's external
expert. This is separate from the existing demo and editable presentation.

## Open it

[Open the Decision Playground](http://127.0.0.1:61428/).

It starts with Flowers, deliberately keeping one task in the main workbench.
The original application still opens Tomato and retains all earlier tools.
Nothing here replaces that app, changes the expert commission or edits the PPT.

The primary interaction is an image/decision bench, not a sequence of slides:

1. Click the photograph to unfold its ten actual captured inputs. Select a
   detail to see its exact pixels and original-photo bounds.
2. Move the persistent whole/detail balance. Both students' class scores,
   leading labels and score competition update from precise arithmetic.
3. Find the next actual leading-class boundary, or click a winner region.
   Restore the real 50/50 model outputs at any time.
4. Try the permanently available regression photograph. Keep observations,
   restore their exact photo/mix/capture state and export bound values.

At 50/50 the cards show actual recorded final outputs. Every other setting is
explicitly a **what-if calculation on recorded branch probabilities**, not
new inference, retraining, validated tuning or a promoted model improvement.
Selecting a tile changes the displayed pixels/geometry; no per-tile score or
attention explanation is fabricated. Training-reference class photos are
labelled examples, not retrieved neighbours or explanations of the prediction.

## What this candidate demonstrates

The full photograph and pooled details can disagree. One fixed combination
can overturn a correct whole-view answer. Changing the learned teaching recipe
and changing a score mixture are different operations; this tool keeps those
distinctions visible. It also makes score margin and stable mistakes inspectable
without claiming that a slider fixes recognition across the dataset.

For photograph 74, A's calculated leading class changes at approximately
52.434% whole contribution. The just-across state has only a 0.0470 percentage-
point lead, explicitly labelled near-tie. B's corresponding boundary is around
22.441%. For photograph 4, B has no further leading-class change toward the whole
view from 50/50; it remains a valid unfavorable result rather than a forced win.
These are computations on two intentionally selected, previously examined
examples—not accuracy estimates, crop truth or a demonstrated new algorithm.

The optional research panel separately retains the actual three-fit study:
86.82% versus 91.21% mean macro recall, independently rounded +4.40 pp, 6,149 official
test photographs, 102 classes, three separately fitted seeds, conditional 98.75%
interval [3.6805, 5.1030] pp, 1,182 corrections and 417 regressions across 18,447 seed–
photograph comparisons. Its values come from the bound retained data.

## Engineering, sources and size

Source-only code: `apps/decision-playground/`,
`tools/serve_decision_playground.py`, and
`tests/presentation/test_decision_playground.py`.

The server reads the existing verified expert ZIP directly. It does not expand
or duplicate photographs, responses, model weights or datasets. The original
byte-verified ten-view adapter checks SHA, input/request/checkpoint identity,
all 102-class vectors, logits/probabilities, fixed fusion and all ten captures.
The original source photograph additionally passes a browser SHA/dimension/decode
gate before its matching scores become ready. Selected capture previews are
hidden while decoding and guarded against obsolete selections.
The candidate adds pure mixture/envelope/geometry/export functions, not an ML
runtime. Unknown routes, external Hosts and all write methods are refused.

To run from this checkout, with an existing copy of the expert ZIP:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -B tools/serve_decision_playground.py --archive /absolute/path/LeafLab_Open_Demo_Expert_Commission_2026-10-30.zip
```

The listener chooses a loopback port unless `--port` is supplied. Current
Main-owned listener 61428/PID17787, session83511. No old app listener was restarted.
Two prior prototype listeners were stopped after exact identity checking when
local source routes were added. Those were this candidate's development
servers only, never a model or rented instance.

16 MiB additional-write admission passed before implementation, including small
screenshots/export; no assets or dependencies were downloaded. Current QA is a
few MiB outside Git, not another expanded preservation tree. Source/fonts/assets
are reused in place. No commit, push, provider action or external upload.

## Actual tests and browser checks

Main operated owned Ego35/p1; p2 was only a controlled fault fixture. Completion
kept only p1 for the user and closed the fixture; no operation after finish.
User-owned
demo tabs/workspaces were not claimed, navigated, refreshed or closed.

- 25 focused Node checks cover 102-vector arithmetic, normalization/refusal,
  stable ties, true upper-envelope regions, independent interior winner checks,
  turn/no-turn, frozen versus custom modes, exact capture geometry, bound export,
  102-row identity/escaping, direct-photo operation, reserved dock space,
  photo hash/decode admission, and correct exact-versus-numerical-tie wording.
- 17 Python checks cover source whitelist, path traversal/unknown routes,
  loopback Host restrictions, write refusal and manifest-reader delegation.
  The final proportional Python run also included the 18 unchanged expert-packet
  regression checks: 35 passed. No unchanged React/ML suite rerun is inferred.
  New behavior and repairs were observed failing before their implementations.
- Actual pointer mixing at 88.7433477404369% whole returned the same leading
  classes and scores as an independent direct calculation on the saved vectors.
  Whole-only and details-only keyboard endpoints work; tile-arrow selection,
  original-photo activation, reset, boundary jump and no-turn were operated.
- Both photographs and their failure/success badges remain available. Restoring
  observation 1 recovered photograph 74, capture 3 and exact weight
  `0.5245883114191787`, still labelled counterfactual.
- All 102 rows were actually opened. The research panel displayed source-bound
  means, difference, interval and gains/harms. Native dialog Escape/return works.
- A real browser-generated observation export contains 2 observations /20,358
  bytes. Independent source/request/checkpoint checks and 408 scalar comparisons
  passed with maximum absolute difference 0. SHA256
  `420025d0a1ca43ff71e03cc124ac2612e2a88237cdb92a5303319252487abe50`.
- Final operated Fetch API trace logged five GETs (data, both source photos and
  both receipts), zero writes and zero runtime errors. Ordinary DOM image/font
  loads are separate from that fetch instrumentation; no total-request count
  is inferred. Both source images were hash-checked and decoded before ready.
- A controlled 503 receipt fixture displayed no substitute result and Retry
  recovered the same photograph. A held photograph4 response was released after
  switching back to74; after its digest completed,74 and its own source/output
  remained selected. These were injected browser fixtures, not real model or
  service incidents. No native call was issued.
- The review's delayed/failed-photo cases were actually exercised after repair:
  while photo 4 was held, no cards appeared and the previous source image stayed
  hidden; its receipt was not requested early. Release admitted the matching
  667×500 pixels. Image failure remained neutral; Retry recovered photo 4.
  Rapid 74→4→74 with late photo/receipt completion preserved photo 74, its source
  URL and its own A/B winners. A held detail-1 preview stayed hidden; selecting
  detail 2 then releasing detail 1 preserved detail 2's displayed pixels/caption.
- Reduced motion had zero running animations while selection still worked.
  Desktop 1440×900 and 1920×1080 appearances were rendered and inspected. A 720×450
  viewport checks desktop 200%-equivalent reflow, not phone support or native
  browser zoom. The settled scrollport ends above the dock; horizontal overflow
  was absent. Settled reflow measured app bottom = dock top =252px, with an18px
  body floor. Physical projector readability remains human work.

QA files are in
`/Users/virayatta/Library/Application Support/LeafLab-Decision-Playground-20261030`.
Useful captures: `final-1440-opening.png`,
`final-1440-calculated-boundary.png`, `final-1920-recorded.png`,
`final-1920-regression.png`, `desktop-200pct-equivalent-reflow.png`.
Earlier screenshots are development evidence, not a claim of final appearance.

Actual browser checks found and fixed two usability defects: the primary
balance was initially below the fold; a fixed dock then occluded lower controls.
The final layout reserves a separately scrolling viewport above the persistent
dock. Opening the image frames its newly exposed inputs. Important badges and
score labels were enlarged. Motion follows real state changes; no fake scans,
animated score counting, fabricated attention or idle waits.

## Review, attribution and remaining limits

The existing Presentation owner completed the one bounded combined review:
[REVISE C0/I1/M1](DECISION_PLAYGROUND_REVIEW_20261030.md), frozen to its inspected
snapshot. Main closed I1 with source-photo hash/dimension/decode admission,
latest-generation publication and separately gated capture previews, plus the
slow/failure/stale browser proof above. Main closed M1 by reserving the exact
tie label for actual score equality; the higher-ID tiny-positive-lead generated
fixture now reports a numerical near-tie without changing ranking. Final25 Node
and35 Python checks pass. No second reviewer ACCEPT or human approval is claimed.
No replacement agent or scientific-owner wake. Main owns implementation, tests, actual browser
operation and final integration. Existing team/expert retain source, evidence
and Flowers visual-system authorship. UI/accessibility guidance informed native
controls, explicit focus, readable typography and reduced motion; quantitative
guidance informed common axes, stable class identities and honest scenario labels.
No human aesthetic approval, student contribution, grade or novel result follows.

All 17 protected R6 sources match their frozen size/SHA manifest; composition
SHA remains `f6945e894f9c6007c71796f6058f215050636c4ff72b83dcf5dd5464b4b267d9`.
The original PPTX, scripts and final expert ZIP hashes remain unchanged. Existing
55374,53203 and59043 preview listeners are preserved. This request leaves work
on the existing isolated branch: no merge, commit, push or worktree cleanup.

This is a working **candidate**, not a completed 10–12-minute final demonstration.
The short operator route is in [the comparison guide](DECISION_PLAYGROUND_COMPARE_20261030.md).
No long functional-duration claim is inferred from a script or fast automated
walkthrough. The external expert's concept has not arrived, so no comparison
winner is declared. Preserve both alternatives for actual user assessment.

No new training is needed for these bounded retained-data interactions. Fresh
arbitrary-image/crop answers need integration with existing frozen models and
an admitted runtime, not necessarily new training. Validated healthy/background/
unknown rejection, better Tomato field reliability or a new learned selector
would need separately designed model/data evaluation; this prototype does not
repair those deficiencies. No such run is started here.
