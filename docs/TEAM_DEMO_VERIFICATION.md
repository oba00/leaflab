# A-087 — clean teammate delivery verification

26 October 2026. Main Supervisor integration; existing A/B owners and C's one
combined internal technical review. This record covers software/reproducibility
and demo/viva readiness, not new science or independent human approval.

## Source and delivery boundary

The destination is the **existing private `oba00/leaflab` repository**, default
branch `main`. Its retained starting commit is
`b62ffd6e66a412a9c6aa6ce18096a8816a0f2653`. The separate canonical research
checkout has unrelated history; the publisher was created from that remote
main and does not replace/reset/force-push canonical history. The final source
version is the commit containing this record; the named private release must
target that published version. Do not treat earlier October handoff manifests
as current test receipts.

Source scope: the current app/frontend/backend, tests, frozen scientific helper
source, authored UI illustrations/fonts/licences, compact source-bound reports,
catalog, project operating records and setup/storage tools. The initial reviewed
source union had1,014 files/20,567,205 bytes; the actual staged changed aggregate
is checked independently against the stricter storage gate. The narrow startup
fix and final guides/review are explicit later source deltas.

No weights, model arrays, source/training dataset archive, full photo archive,
raw native result/capture payload, environment, cache, credential, generated
build, ZIP or wheel belongs in Git. Exactly76 private evidence paths are ignored,
including both retained raw TXT files. They are installed separately through
the reviewed hash-bound descriptor, not made small/renamed to bypass policy.

## Independent clean setup actually exercised

Main used a new publishing checkout and a new venv, not the owner's ignored
environment or existing node_modules. Actual clean Python: **Homebrew3.11.10**;
the owner's earlier canonical Python was3.11.15. Node **23.8.0**; locked npm
installation added29 packages. `pip install -e '.[demo-test]'` installed the
pinned pytest8.4.1/Pillow12.2.0 extra. Imports pointed only to publisher `src`;
Torch and transformers were absent. No model/native worker, training,
teacher/controller prediction, new dataset acquisition or GPU/provider action
was used to establish the saved-results setup.

Actual outcomes:

- `npm ci --ignore-scripts --no-audit --no-fund`: pass from the lockfile.
- `npm run build` and separate `npm run typecheck`: pass. Expected large-chunk
  and absolute-font-URL resolution warnings were retained, not hidden. The
  authenticated server must serve the actual fonts; build warnings alone are
  neither failure nor visual acceptance.
- Full frontend `npm test`, with `LEAF_PYTHON` selecting this fresh venv:
  **774 passed,0 failed/cancelled/skipped**,5.062s.
- The14-file proportional saved/static/server/launcher/studies/catalog/storage
  suite: **414 passed,0 failed/skipped**,46.80s. This is not the whole research/ML
  suite and not a new native scientific run.
- New private evidence installer tests: attributable missing-implementation
  RED12 → GREEN12. A's exact readback preference tests: generated RED18/2P →
  GREEN20. B's focused portability checks:74P plus3 real retained fixture reads;
  synthetic tests are never counted as new performance or source results.
- Every76 private payload path remained ignored. All1,246 index entries were
  compared to working bytes with the Git blob algorithm:0 differences, so
  cloning cannot silently normalize the pinned source receipts. The final
  staged whitespace check reports retained upstream OFL CRLF/trailing spaces,
  historical pinned-report final blank lines and benign existing source
  whitespace. These are disclosed formatting warnings, not a false clean-check
  claim or a reason to mutate source/licence hashes.
  A1,014-file source credential-pattern scan found no high-confidence PAT/API
  key/private-key block. This is a bounded source scan, not an account audit.

### Real startup defect found and fixed

The first clean backend run failed the actual15s launch/reopen/shutdown test;
the isolated failure reproduced. Profiling established **35.003s** spent in
`HTTPServer.server_bind → socket.getfqdn('127.0.0.1') → gethostbyaddr` of35.022s
construction, not model loading or a scientific bottleneck.

The local-only server now calls the normal TCP bind and takes its name/actual
port from the literal bound address. It does not perform reverse DNS. Threading,
numeric loopback binding, exact Host, write Origin and private session cookies
remain unchanged. The new generated no-DNS test failed against old behavior;
after the fix that test **and the actual launch/reopen/owned-shutdown test passed
2/2 in0.75s**, then the combined414 checks passed. The15s launcher limit was not
enlarged, the failure was not skipped, and existing user services were untouched.

## Exact small private evidence delivery

Descriptor: [team_demo_assets.json](team_demo_assets.json).

- Release: `team-demo-evidence-2026-10-26` on the same private repository.
- Asset: `leaflab-team-demo-evidence-2026-10-26.zip`.
- Archive: **11,709,350 bytes**, SHA-256
  `d79cd86743b98766e543f77a77c715698a8cd694ef36d2c1e11a572e661f1a07`.
- Payload: **76 files,17,204,195 bytes**; exact installation and verification
  passed in the publishing checkout with0 pre-existing sidecar files.
- Historical10 exact JPEGs:717,276 bytes. The unnecessary60,282,880-byte TAR was
  not copied. All36 Context PNGs:2,769,018 bytes, matching frozen scored input
  SHA values; not a new prediction or revised crop.
- Includes selected public/historical photographs, scored derived inputs,
  saved readbacks/captures and required metadata. It excludes full source/
  training datasets and model archives, not literally every dataset-origin
  image. Publisher/source/reference-tier/rights notices remain authoritative.

The installer checks archive/member counts, sizes and SHA values, rejects
traversal/symlinks/nonregular/unlisted members, validates existing conflicts
before payload writes, runs storage admission and publishes without overwrite.
It is idempotent per file, not an all-files transaction or a malicious same-user
filesystem-race certification. Private membership is not public redistribution
permission. Publication/remote/readback receipts are separate Main operations;
they must be verified before claiming the release delivered, not inferred from
this local archive proof.

## Actual build and wheel completeness

Production j6 manifest: **16 assets,10,262,703 bytes**. Every emitted manifest
asset, including6 TXT assets and local fonts, was read back byte-for-byte from
the final wheel and checked against the build's SHA. The wheel's backend bytes
also matched the final no-DNS source. Botanical PNGs are inlined in JS, not
missing external raster files.

Final test wheel:7,323,559 bytes, SHA-256
`13ddb861a709d8bb1192ac922e2183877530af14cc02093c3f4172e168f13dcd`.
This generated wheel is outside Git and is not the private release asset. A
plain wheel alone does not include private research-source files or optional
models; follow [the complete setup guide](TEAM_DEMO.md).

## Browser and scientific limits

Main used a separate Ego workspace4 and the genuine publisher backend/build,
not a static prototype or a source-only rendering harness. The earlier user's
open A-086/A-084 runtimes/results were not replaced or migrated.

Checked the Tomato default opening, saved E02 crop comparison and hover,
Explain, exact detail8 selection/trace, the all-ten public diagnostic, Context
original→light replay (late-blight score99.9978%→98.1690%, same saved label),
and historical119/14/2/3 outcomes with the2-record Qwen-only group selection.
The explanation had15 rendered images and0 broken images; the exact cached
Context PNG loaded without reconstruction. Flowers showed the separate6,149
official-test population, +4.40pp B−A and the same C−D interval on labelled
common/detail scales. This is replayed evidence; no trained model changed.

The same clean browser also loaded all four adaptive Not met gates, selected
Measurement and its1/756 sparse observation, Research38/38 records, the separate
Bridge's exposed-validation comparison and the final four bounded conclusions.
The final page's local fonts were loaded and no visible image was broken. The
QA workspace was closed; the original user's demo workspace was preserved.
These are an actual saved-flow smoke, not exhaustive human/device/projector
acceptance. Unit/browser-generated fixtures
are not inference. Tomato remains three closed-set diseases with unresolved
late-blight/generalization weakness. Missing original photographs remain
explicitly unavailable. Flowers fitted-seed/control conclusions, adaptive
negative gates and supplementary Bridge scope remain unchanged and separate.

## Handoff and self-review

Affected rubric: implementation, reproducibility, provenance and demo/viva.
Files changed: reviewed app/helper/test sources, package/static inclusion,
portable launcher/fixtures, exact image readers, storage/installer/guides,
compact source records and this verification. No new scientific claim or
recognition/training fix. Assumes authorized private team access and preserved
image notices. Full Windows/Linux device, assistive-technology, physical
projection, comprehension and institutional/scientific review remain open.

One independent internal code review is [TEAM_DEMO_REVIEW.md](TEAM_DEMO_REVIEW.md);
it attributes Main's execution separately from C's source review. Main must run
the staged/preflight guard with normal hooks, preserve all old GitHub history,
verify the remote commit/private release/readback, then remove only verified
task-created redundant copies with no active consumers. The canonical research
checkout stays history-preserving; it is not silently reset to the team export.

Pre-commit staged scope:601 changed files,16,911,608 bytes; largest changed
blob2,503,336 bytes; total index1,246 files/27,267,901 bytes; common Git storage
199,570,602 bytes. Final report-wording deltas can change these small counts;
the guard is rerun on the actual final index. Both pre/post-staging admission
passed with normal hooks and exact paths, no force-add/hook override. The code,
report and private delivery checks are distinct from the later push receipt.

Next: teammates follow [TEAM_DEMO.md](TEAM_DEMO.md), not the historical default.

## Publication closed — actual remote readback

The code was normally committed as
`e35e2eddbf42e151d57338178c28709188fd1750` and fast-forward pushed to existing
private `oba00/leaflab` main. Git and the GitHub API independently returned that
commit. The private release was created once at that code commit; its tag and
single named asset were independently checked. One in-memory remote download
matched11,709,350 bytes and the declared archive SHA; all76 member byte counts/
SHA values,15 strict JSON files and46 JSONL rows passed. No second local ZIP
or expanded readback tree was created. Publication receipt:
[TEAM_DEMO_PUBLICATION.json](TEAM_DEMO_PUBLICATION.json). Later metadata-only
record commits do not change that tested code or its release asset.
