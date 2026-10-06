# App handoff verification — 6 October 2026

This refresh delivers the already accepted Describe image and Research app to
the private team checkout. It adds no new scientific result or model inference.
The original HANDOFF_MANIFEST.json / VERIFICATION.json remain the unchanged
October3 baseline; [October5 verification](VERIFICATION_20261005.md) remains
historical. Neither is rewritten as a certificate for this revision.

## Fresh Main checks from the relocated checkout

- 216 selected generated Python tests passed in12.82s: Research snapshot/API,
  app server/launcher/storage/backup, Inspector API/records/exports, descriptions
  API/backup/records/runtime/lifecycle/smoke-boundary and leaf-test API. One
  expected duplicate-ZIP-member warning arose in the malformed-backup test.
- 103 JavaScript tests passed: Research view/controller, Inspector, descriptions
  view/controller, leaf-test view/controller and shared app web boundaries.
- Owned temporary loopback HTTP check: all30 static routes/29 assets; all45
  Research comparison rows, four studies, selected checkpoints and timing;
  authentication, GET-only Research and all three byte-exact document downloads.
- The same check covered940 Inspector rows, save/idempotent reopen/restart,
  JSON/CSV/HTML exports, explicit missing previews; generated-image import,
  preview and restart recovery for both Describe image and Leaf comparison.
  Missing models refused new runs/descriptions; zero model jobs/workers.
- Original project source/evidence/catalog/experiment and live private-store
  reads were blocked in that relocated HTTP check. Only its temporary workspace
  and server were created/closed. No Torch/Transformers/NumPy/OpenCLIP imports;
  Pillow decoded the generated PNG. The user's live app/store was untouched.

Runtime was an existing Python3.11.15 environment on the owner's Mac, not a new
teammate installation. No dependency install, asset download, model load,
native acceptance, GPU/provider action or empirical result recalculation.
Generated/fake tests are not real-image quality or fresh-device certification.

## Startup without optional packages

A further isolated check used the same Python 3.11.15 executable with `-S -B`
and only this checkout's `src` on `PYTHONPATH`. Torch, Transformers, Pillow,
NumPy and pytest were unavailable. The app CLI help exited successfully;
Research comparisons and all four source studies were available, and Inspector
returned 940 rows. An owned temporary loopback server passed authentication and
all 30 static routes. Description readiness reported `missing_dependencies`
with `can_describe: false`; no model worker was created. The temporary server
and workspace were closed afterward, without touching the owner's live app.

This supports model-free browsing as documented in [SETUP](SETUP.md). It does
not certify a fresh OS installation, another device, image import without
Pillow, or real model inference. No extra packages or assets were downloaded.

## Payload and provenance gate

39 accepted source/test files are exact copies, including the generated test's
smoke-helper dependency. Seven additional evidence/documents are byte-original;
three JSON files are explicitly labeled sharing projections as described in
[RESEARCH_EVIDENCE](RESEARCH_EVIDENCE.md). All unchanged prior files and baseline
receipts are preserved. Original source gates and SHA bindings are not edited.
Historical links in the byte-original narrative may refer to owner-held omitted
records; their absence is deliberate, not a reproduction-completeness claim.

Main's packaging check passed: exact copy/projection values and identical public
Research output; all612 other prior files and both baseline receipts unchanged;
31 exact output exceptions; 670 regular small UTF-8 payload files; no recognized
credential patterns; 55 local documentation links, nine Bash blocks and one
Python snippet checked. Eight representative sensitive/bulk paths stay ignored.
This is bounded screening, not exhaustive secrets/license certification.
Member C's independent combined packaging review returned ACCEPT with zero
Critical/Important/Minor findings. C checked the58-path candidate,46 exact
copies,three projections,baseline receipts and bounded privacy patterns, without
replaying Main's runtime tests or science. Main owns the final explicit-path
private publication check; the repository commit history identifies the published
revision. Detailed local preparation/review receipts remain with the owner.

Teammates can develop and browse included evidence without model assets. New
description/classification needs the separately documented exact assets and
device checks. Human clone/start/usability and academic submission review remain
human work, not implied by these automated checks.

## Description reliability corrections

Navigation now keeps polling an active description when an older saved attempt
is displayed across page re-entry. Finish current, then stop now preserves a
cleanly finished description or its specific error instead of forcing an
interruption. Cancellation, timeouts and worker-reaping safeguards remain in
place; earlier interrupted records are not rewritten.

The four source/test changes passed independent combined review with no
findings. Fresh checks in this private checkout passed 103 selected Python
tests and 94 JavaScript tests, covering description lifecycle, records, API,
backup, server and neighboring app flows. These generated regression tests
exercise control flow, not native model quality. No model, dataset, private
workspace, dependency or scientific result was added or changed.

## Leaf comparison graceful shutdown

The analogous Leaf comparison correction preserves the normal final status
when Finish current, then stop waits for a worker to exit: completed,
completed with errors, cancelled, or interrupted according to its actual
records and exit. Committed predictions remain intact. A live worker still
holds its slot and storage reservation until reaped; cancel-mode behavior and
past records are unchanged.

The two-file source/test patch passed independent combined review without
findings. Fourteen new generated cases cover both shutdown timings, success,
row errors, crashes, incomplete work, cancellation and stubborn workers.
Fresh verification in this checkout passed 146 selected Python tests across
testbench lifecycle/records/API/exports/backup, Description lifecycle/API and
jobs/server/launcher. Verification is limited to software control flow, not
new model inference.
