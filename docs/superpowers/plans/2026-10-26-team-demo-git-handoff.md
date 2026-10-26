# A-087 — Teammate-ready demo and GitHub handoff

> Execute inline with the existing persistent owners and normal guarded Git commands. Main alone stages, commits, publishes and checks the clean build. No temporary replacement agents or new experiment.

**Goal:** Publish the current saved-results demo to the existing private `oba00/leaflab` repository with reproducible setup/test commands and the exact minimal private evidence needed for the same experience.

**Architecture:** Preserve the canonical research checkout and live A-086/A-084 workspaces. The existing GitHub main and local master have no common ancestor, so use a native isolated publishing worktree at the fetched `origin/main`; never force-push or merge unrelated histories into user work. Copy only reviewed source/tests/docs/application assets and compact admitted records. Required ignored native readbacks remain out of Git and are supplied as a bounded hash-verified private evidence sidecar on the same private repository, not models or a whole rental backup. Existing scientific readers/pins remain authoritative.

**Stack:** Existing Python3.11.15, pytest8.4.1/Pillow12.2.0 for tests; existing locked React/TypeScript/Vite/tsx frontend. Current canonical Node is23.8.0. No new model, training, GPU rental, inference or provider action.

## Admission and invariants

- User explicitly requests add/commit/push and teammates able to run/test. Main recommended/reuses the discovered existing private repository; no new repository/account/publication.
- Storage guard passed initially at256MiB, then explicitly rebudgeted and passed at512MiB: clean publishing source <=80MiB, one dependency tree <=100MiB, ignored evidence <=75MiB, one direct-from-canonical sidecar <=75MiB, generated build <=11MiB, Git/fetch/wheel/test/receipt headroom. Stop/rebudget before exceeding it; no threshold lowering.
- Before staging and committing, run `python3 tools/storage_guard.py --staged --preflight`; exact paths only. Changed blobs <=5MiB, total changed <=20MiB, staged tree <=100MiB, Git <=1GiB. No force-added directories, hook bypass, model/array/archive/cache/private-state/LFS-pointer admission.
- Current backend saved readers require ignored native evidence. Do not make generated/mocked tests substitute for real saved readbacks, silently skip failing tests, change source hashes, copy weights or put raw experiment payloads into Git. In particular raw native-session and encoded retained-Flowers payload stay outside Git.
- Build in the isolated workspace, not over a live user build. Keep scientific outputs and user unsaved work unchanged. Preserve all existing remote history and unrelated local edits.

## Work and verification

- [ ] Existing A returns a bounded exact dependency/tracked-status/byte inventory for saved Claim/public/context/teaching/catalog, with minimal-sidecar recommendation. Existing B returns frontend command/path/fixture/build-order blockers. Read-only, no native work or new package.
- [ ] Main establishes isolated publisher from `origin/main` and records exact source scope. Fix only teammate portability: package asset inclusion, launcher defaults, documented Python selection and build-before-test ordering as actually required. Add failing generated/source tests before behavior changes; keep scientific readers unchanged.
- [ ] Main builds one private sidecar directly from canonical files, with exact allowlist/count/bytes/SHA and rights/source notices; no staging tree, weights, environments, credentials or whole output trees. Safe installer rejects traversal/symlink/nonregular/unlisted/corrupt members, verifies existing identical files without overwrite, and refuses conflicting files. Reuse existing import machinery if available rather than invent another app data owner.
- [ ] Main proves setup from the publishing checkout: no owner Downloads or private runtime path; explicit Python path; locked Node dependencies; actual typecheck/build/frontend tests and proportional saved/static backend tests with provisioned exact evidence. Recorded results remain saved, no model request. Document precise OS/version/asset limits and manual browser smoke matching the prior accepted flow.
- [ ] Existing C performs one combined source/data/secret/storage/publication review after stabilization. No repeated science audit or model execution. Main runs the storage guard, stages exact reviewed paths, commits with normal hooks, pushes a fast-forward update to the existing private repository and independently verifies the remote commit. Any evidence download is private and separately verified, never admitted into Git.
- [ ] Main supplies the actual teammate clone/setup/test/start guide, commit/repository link, honest test counts and required sidecar/optional-native limits. Reconcile assignment/status/next/contribution/weekly/registry compactly. Remove only verified redundant task-created transport/dependency/publishing copies after current canonical/off-machine custody and no-consumer checks. No automatic runtime stop or user-data cleanup.

## Rubric and handoff

Implementation, reproducibility and demo/viva readiness only. No new accuracy, field reliability, teacher inference, novelty, independent-human or institutional approval. Source: user-authorized A-086 implementation and actual browser records; current source and canonical pinned readbacks; private GitHub metadata/remote main. Assumption: team has authorized private-repository access. Main owns Git and integration; A/B audit only, C final combined review, Coordinator records. A-086's human projection/native zoom/full-AT/comprehension and recognizer limitations remain separate. Escalate only a genuinely missing destination, unsafe disclosure, unrecoverable divergence or failed storage gate—not routine setup choices.
