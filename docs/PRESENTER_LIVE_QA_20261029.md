# Live presenter workbench — verified local handoff

## Final state — 29 October 2026

The accepted expert workbench now supports real, explicit input experiments
using the existing frozen CPU models. It is not another replacement theme or
a timed sequence of saved reveals. Tomato opens first. The separate original
apps, preview at56879 and user-owned browser spaces22/24 remain untouched.

Current local app: <http://127.0.0.1:60896/presenter/>. Private serving bundle:
`/Users/virayatta/Library/Application Support/LeafLab-Presenter-Live-20261029-final`.
The local server is kept running for the user; there is no rental/GPU involved.
Source remains local/uncommitted, not a newly published teammate release.

### What the presenter can actually operate

- Run the original Tomato photograph once, draw a free crop, move/resize it,
  and explicitly run that different input. Pointer, numeric bounds and focused
  arrow controls operate the same oriented integer coordinates. A draft has no
  prediction. Previous results retain their original photo/region identity.
- Run both completed Flowers students on the same supplied or uploaded bytes.
  A17 uses ordinary teaching; B17 used additional matching-view guidance during
  training. Switching photographs can expose a correction or regression. No
  teacher or training runs when the presenter operates these controls.
- Inspect that request's actual ten input captures, all class scores and model/
  input identity; export its native JSON. Open the complete study and return to
  the same selection/focus. Earlier image instruments remain an optional link.
- Explicit saved replay remains separate. A failed/uncertain native request
  never silently becomes saved evidence; recovery uses the captured ID by GET,
  without another submission. An invalid new file cannot run the old bytes.

### Actual native and browser verification

Main operated six real commands, nine student forwards, zero teacher/controller
calls, CPU float32/two threads. These are functional checks, not a new accuracy
study or performance benchmark:

| Actual operation | Observed binding/result |
|---|---|
| T013 original828×500 | Early blight0.480587; Late blight0.069072; Leaf mold0.450341 |
| Free pointer crop `[180,180,446,404]` | Returned266×224 pixels; Late blight about0.5001 |
| Moved crop plus focused arrow `[211,190,477,414]` | Returned266×224 pixels; Late blight about0.6067 |
| Supplied Flowers74 | A: hard-leaved pocket orchid; B: passion flower; retained-reference correction |
| Supplied Flowers4 | A: passion flower; B: great masterwort; retained-reference regression |
| Own-file upload of Flowers74 bytes | Same actual outputs, but source label unknown for this upload |

The original T013 reference is Leaf mold; its crops have no verified region
labels. The observed label/score changes demonstrate sensitivity, **not a
corrected diagnosis**. Raw class scores are uncalibrated. Flowers examples are
illustrations, not a new representative evaluation sample.

Actual page-scoped offline interruption after Flowers acceptance recovered the
same request, with exactly one POST. Changing candidates and invalid-file
failure retained previous results explicitly. Native exports decoded as strict
JSON. Ninety per-forward224px capture readbacks were decoded/RGB-SHA checked;
these include the equal A/B captures and repeated-photo bytes, not90 distinct
photographs. Study detour/return, current versus historical input receipts,
keyboard submission, hover/draft visibility and reduced-motion behavior passed.
Explicit saved replay → native return made no new POST. The optional preserved
tool route loaded its actual saved Tomato interface without changing the main
candidate/draft.

Actual1280×800 and1440×1000 checks had no horizontal overflow. A real Flowers
card compression/metadata-overlap bug was reproduced and corrected with scoped
nonshrinking result cards. Both result-card identities fit at1280×800. The first
three QA screenshot filenames say1440 but their actual viewport was1294×853;
later layout JSON and PNG dimensions establish the two tested sizes. Physical
projection, native zoom, assistive-technology review and human rehearsal remain
unverified.

### Code, asset and review gates

- Main's fresh proportional Python suite:112 passes across mount/staging,
  native services, static serving, app server and launcher tests. This includes
  the earlier54 new mount/staging and30 native-baseline checks; do not add those
  overlapping counts again. No full-repository frontend claim is made.
- Fresh presenter Node suite:33 passes, zero skipped. HTTP401/404/429/500/503
  after acceptance retain request ownership; only validated terminal failure
  releases it. Data-URL previews do not accumulate in the image cache. A stale
  interruption toast and empty-native receipt falling through to saved output
  were also fixed with generated regressions.
- Every served file was read back:134 UI files /9,498,277bytes plus120 retained
  sources /16,226,465bytes =254 files /25,724,742bytes. Status, size and SHA pass;
  all UI MIME types pass. No checkpoint/model copies are in this bundle or Git.
- Existing A and B delivered on requested6.1SolMax. Existing C's same combined
  source/generated review closed ACCEPT C0/I0/M0 after the ownership/cache fixes
  and targeted receipt-guard check. All owners are finished/frozen. This is
  internal engineering review, not independent human/scientific approval.

Private QA evidence is retained at
`/Users/virayatta/Library/Application Support/LeafLab-Presenter-Live-20261029/qa/`:
`final-native-verification.json`, `final-served-assets.json`, first/final network
records, six native receipts, two UI exports, layout readbacks and screenshots.
The final server consumed one native command;15 of its16-command session limit
remain. Do not restart it merely to reset the limit or repeat completed checks.

### Storage, provenance and next step

The first QA server was gracefully closed and its owned processes verified
absent. Only238 byte-identical asset/data/evidence files,25,563,216bytes, were
retired from its now-closed test bundle after checking each against the final
bundle. `duplicate-retirement.json` preserves the inventory/SHA/recovery path.
All unique results, exports, screenshots and original source/code manifests
remain; retired duplicates are recoverable from the verified final bundle.

The incoming expert ZIP still lacks its end directory. Its intact recovered UI
was adopted with complete new subset manifests/source pins, not a claim of full
upstream archive custody. The expert's reviewed preview is preserved separately.
No training, extraction, new weights/dependencies, GPU/provider action, external
upload or Git publication occurred in this implementation.

Use the [operated presenter script](presenter-live/PRESENTER_SCRIPT.md) and
[presentation slot](presenter-live/PRESENTATION_RUN_OF_SHOW.md). Five minutes is
a rehearsal budget for genuine actions/explanation, not a measured human run
or forced delay. Next: the user's desktop tryout, then align the agreed demo
with the34-main/six-backup slide concepts. Tomato's public-photo limitations and
Flowers' unresolved control/negative follow-ups remain visible. No new training
is needed to operate this demo; improving model generalization is separate work.

## Initial checkpoint — historical, superseded by the verification above

### State at the initial checkpoint

29 October 2026, implementation in progress. The user accepted the external
workbench but rejected padding a few saved reveals into five minutes. Main is
connecting real Tomato crop submission and real Flowers A17/B17 comparison to
the existing local frozen CPU runtime. This does not authorize new training,
teacher extraction, weights/downloads, GPU/provider actions or publication.

The accepted desktop composition and Tomato opening remain. Existing app
defaults, servers, user-owned browser spaces22/24 and their results are protected.
The separate reviewed preview at56879 remains unchanged.

### Initial preparation and generated checks

- Existing A on requested6.1SolMax finished the optional `/presenter/` mount,
  with43 RED→GREEN tests and70 affected serving/authentication passes. No model
  or real browser work was delegated.
- Main independently ran the43 new mount and11 staging/integration checks in
  the actual Python3.11 environment:54 pass. The MIME/retained-manifest producer
  mismatch was first reproduced by a failing test, then fixed in the producer.
- The unchanged native Tomato/Flowers service baseline passes30 tests.
- Both pinned model families pass presence/source metadata readiness. This is
  not a new actual weight admission or inference claim.
- Main's bounded staging helper verified the selected original inputs:131 UI
  members9,478,920bytes and120 bound retained sources16,226,465bytes. It has not
  yet created the live private bundle. Existing models are reused in place.
- Storage preflight for256MiB passed. Authored code/tests/docs stay in Git;
  private assets/results stay outside it. No commit or push was made.

Existing B remains active on the actual controls, with generated crop/session/
native-admission tests. Existing C's one combined review follows stabilization.

### Verification planned at that checkpoint

After B's green handoff, stage a new private bundle under
`/Users/virayatta/Library/Application Support/LeafLab-Presenter-Live-20261029`,
start a fresh task-owned native workspace, then use one new browser test space.
Operate an original, a free crop and changed crop, Flowers correction and
regression, own-file input, export and evidence return. Check real CPU/model/
input identities, all score vectors, exact crop bytes, recovery without another
POST, stale-result retention, worker closure, keyboard/motion and desktop views.
No actual inference or browser success is claimed at this checkpoint.

### Initial source and scope notes

The external ZIP lacks its final directory. Verified recovered presenter
members are usable, but full upstream archive custody is not claimed. The new
bundle receives its own complete manifest and source hashes. Original assets
and complete-study numbers are not altered.

The [approved design](superpowers/specs/2026-10-28-presenter-live-experiments-design.md),
[implementation plan](superpowers/plans/2026-10-28-presenter-live-experiments.md)
and [operated presenter script](presenter-live/PRESENTER_SCRIPT.md) govern this
change. The five-minute route is a rehearsal budget, not enforced idle time.
Physical projection and human acceptance remain separate.
