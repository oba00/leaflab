# Source-only selective second-opinion experiment

## Purpose and current boundary

This package tests whether a small classifier benefits from a selective Qwen
second opinion, while counting both corrected answers and harmful overrides.
It reuses the admitted Compact and DINO held-fold models and pretrained Qwen4B;
it does not retrain them, change the app or collect new images.

The package is **inactive code preparation**, not permission to run. There is no
active approval, model, image, checkpoint, private store or installer in it.
Keep the retained GPU stopped until Main has a separately authorized, finite
source-run/resource/backup/STOP decision. The earlier single generated-image
CUDA approval is consumed and cannot authorize this study. No automatic retry.

Scientific authority remains the approved
`docs/superpowers/specs/2026-10-04-source-only-second-opinion-design.md` in the
project. Local generated tests prove software behavior, not source accuracy,
paper novelty, full-run feasibility or a deployable selection policy.

## Fixed experiment

- 580 source images /452 groups, three held folds197/193/190; the138 exposed
  validation,940 comparison and Rachin/user images are excluded.
- Original Compact CPU/FP32 primary and DINO B CPU/FP32 auxiliary; five fixed
  views each. Pretrained Qwen3-VL-4B at revision
  `ebb281ec70b05090aa6165b016eac8ec08e71b17`, CUDA/BF16/SDPA, original view only.
- 16 serial loads;6,380 production predictions plus9 explicit cold predictions.
  Every issued prediction costs a slot even when it fails. Unknown/integrity
  failures cannot masquerade as ordinary fallback or complete data.
- Four fixed feature sets and help/harm/difficulty targets,216 tuning plus36
  refit slots including constant branches. No deployment refit or parameter sweep.
- Call-budget comparisons against the frozen confidence, entropy, disagreement,
  transformation and random controls; report corrections, harms and net change.
  Cached-fold ancestry leakage remains. Cost replay is estimated component cost,
  **not measured end-to-end routed latency**. No numerical cost-success gate.

## Package layout and verification

`code/` contains only the literal source closure, including historical modules
whose bytes authenticate existing model producers. Their presence does not add
training arms or authorize invoking those historical CLIs.

`package.json` binds every code path, size and SHA256; `inactive-run.json` is a
deliberately invalid example wrapper (`active:false`, `approval:null`, no run
UUID/host/roots). It cannot be passed off as an approved run manifest.

From the package directory, using an existing Python3.11 interpreter:

```sh
python code/scripts/package_second_opinion_source.py verify --destination .
python code/scripts/second_opinion_source_campaign.py --help
```

These are metadata-only operations. Do not install dependencies or download
assets as a side effect of checking the package. A missing dependency or required
original is a readiness blocker, not permission for acquisition or replacement.
The source-campaign CLI suppresses bytecode before importing its own modules so
ordinary help/check/run does not add unlisted `__pycache__` files. When importing
the package API programmatically, start the existing interpreter with `python -B`
(or `PYTHONDONTWRITEBYTECODE=1`) for the same immutable-code requirement.

## Later run prerequisites — Main/operator responsibility

Main must bind the exact package code map, original source/prepared/split records,
six fold receipts/checkpoints, recovered specialist metadata, original DINO
base/author code, Qwen snapshot/runtime/profile and their actual filesystem roots.
Use the retained originals; never duplicate whole datasets, base models or old
result archives merely to make a new run directory.

For an already recovered specialist closure on a different host, the operator
may supply `describe_specialist_assets(repository_root, base_locators=...)`
with exactly `source_root` and `weights_path`, both canonical absolute paths
without symlinks. Without this option the original layout is unchanged.
Relocation must preserve the original recovery and admission bytes separately,
derive a local admission changing only those two locators, and bind the new
plan SHA and local-admission SHA in a fresh compatibility `recovery.json` with
the explicit `base_locators`. Independently retain a relocation receipt linking
old/new plans, originals, and actual selected-member transfer verification.
This is relocation of previously recovered files, not new archive extraction
or an outer-archive rehash. No model/source/content/producer pin changes, link
workarounds, duplicate base, or automatic asset acquisition are permitted.

Before a separately approved launch, verify current host, physical GPU UUID/PCI,
software/device compatibility and real free space. Historical device observations
are not evidence about a restarted allocation. Preserve all nine named admission
bindings: source,three Compact receipts,three DINO receipts,prepared,authority.
The source reader authenticates each exact image under the approved root.

The finite run approval names one fresh UUID/output, host/device, operator and
validity interval and binds the exact manifest SHA. Its expected approval SHA
must be supplied independently by Main, not copied from an untrusted input.
Administrative JSON records document an actual human decision; creating them
does not create permission or a paid allowance. Budget and backup/STOP decisions
are external operator responsibilities; this package has no provider client.

Frozen resource ceiling: original4h cumulative admission/collection/analysis/
publication clock;600s per load;300s per prediction;24GiB device and32GiB aggregate
host RSS;512MiB aggregate new durable results;64KiB individual records/frames;
15GiB retained disk. No phase resets, replacements, resumed fit or automatic retry.
CPU specialist throughput for the whole campaign remains unmeasured. Limits are
ceilings, not an expected completion time.

## Actual native CLI — only after those prerequisites

The following argument names are exact. Main supplies real approved paths and
the independently anchored digest; the inactive example is not sufficient.

```sh
python code/scripts/second_opinion_source_campaign.py check \
  --package-root /absolute/package/code \
  --run-manifest /absolute/approved/run-manifest.json \
  --approval /absolute/approved/approval.json \
  --expected-approval-sha256 APPROVED_64_HEX_DIGEST
```

`check` does not open image/tensor payloads or query CUDA. Its successful result
still reports `assets_verified:false`, `runtime_verified:false` and no execution.
`run` has the same arguments and is the **only** native dispatch entrypoint.
Do not invoke it during local preparation. It creates a fresh private output,
serially collects all required outcomes, then runs the unchanged analysis under
the original supervisor, resource monitor and durable writer.

Main must arrange bounded supervision, independent live-result capture and
later backup/STOP verification before launch. Exiting the app does not stop
provider billing; this source code does not replace lifecycle authorization.

Writer, model and analysis startup use the same private two-phase transfer:
a small spawned child is registered before the authenticated parent bundle is
sent in checked frames. Bootstrap is capped at2MiB total,24,000 decoded bytes
per chunk (within the existing64KiB frame cap), and10 seconds or the earlier
caller deadline. Only an acknowledged activation can enter the target. The
transport is an inherited socketpair, not a listener or public authority input.
It retains the unchanged250ms genuine telemetry-gap refusal; slow parent
serialization or process scheduling is not relabelled as fresh GPU observation.
Model bootstrap uses the original600s load deadline while subsequent prediction
work retains the original campaign deadline and300s per-prediction bound.

## Outputs, interruption and truthfulness

Root authority files are `run-manifest.json`, `approval.json`, `authority.json`.
`collection/` contains the native admission header and bounded item/fold JSONL,
run identity, issued reservation/event chain and canonical attempts/loads/timings.
`analysis/manifest.json` binds the complete bounded admission,features,fits,
decisions,metrics,random-control,cost-replay and limitations records. There are no
new model weights or transformed image files to retain.

`campaign-members.jsonl` lists the exact durable result members;
`campaign.json` binds it. The collection row ID is the64hex manifest SHA; the
separate UUID remains `identity.run_uuid`. A completed computation candidate
still has `writer_completion_confirmed:false`: it is written before the writer
has exited. Only independently captured final live ACK+exit/cleanup evidence
can confirm that later event. Do not rewrite the candidate to invent history.

Read-only inspection:

```sh
python code/scripts/second_opinion_source_campaign.py inspect \
  --output /absolute/existing/study-output
```

Inspection cannot resume, repair a partial root or establish final writer exit
from files alone. An exception, lost ACK, expired clock or uncertain cleanup
preserves partial evidence and does not authorize a retry. Main diagnoses the
specific failure and routes genuine defects to the existing owner. No fabricated
scientific no-go, overwrite, duplicate worker or new sweep.

Startup failure diagnostics use closed stage codes in the independently captured
CLI stderr. If the writer has completed activation, cleanup distinguishes a
pending READY from a consumed READY; it may consume only that exact pending
handshake, then publish evidence without resuming science. Malformed handshake
or uncertain activation stays fail-closed. Where publication is possible, the
same closed failure stage is retained inside the existing supervision control
record. No raw exception/path is included. Cleanup evidence exchange and direct
reaping share a finite ten-second finalization window within the original
campaign deadline; deadline exhaustion can legitimately leave no campaign.json.

## Worker close and bounded exit evidence

After the final attempt's durable writer ACK, the parent sends model `close`,
requires the exact `closed` reply, and observes process exit. A close reply alone
is not successful cleanup. Reaping is polled in at most 20ms joins, with checks
before/after waits, for at most the existing five-second cleanup allowance and
never beyond `work_end` (the original absolute deadline minus the ten-second
finalization reserve). This is elapsed work, not an added budget or reset clock.
Successful `finish_load` requires the close ACK, observed zero exit and no live
owned descendants. Hangs, nonzero exits, cancellation, deadline exhaustion and
monitor refusals do not complete a load or authorize a retry. Shared interpreter
trackers remain observed, not signalled. The 0.25s stale rule is unchanged.

When possible, failure supervision now includes a closed `failure_lifecycle`:
`phase`, `reason`, `last_attempt_acked`, `close_sent`, `close_acked`, and
`worker_reaped`. The flags are observations, not provider/model claims. The
phases distinguish attempt writer ACK, close send/ACK, worker exit, descendants
and load writer ACK; `unconfirmed` means the operation did not return reliably,
not that its durable side effect definitely did not happen. Reasons distinguish
timeout, nonzero exit, live descendant, cancellation, deadline and check refusal.
`check_refused` does not invent a specific telemetry/resource cause from a raw
exception. CLI output retains `stage` and `cleanup` and adds closed `phase` and
`reason`. Raw exceptions, paths and secrets are never printed or persisted by
this diagnostic. The primary snapshot is preserved separately from any later
cleanup failure; if safe publication is impossible, CLI evidence may be all that
survives. Earlier archives without these optional diagnostics remain unchanged.

The 5 October local generated reproduction proved that the former one-second
gate could reject a clean delayed exit; it did not establish the suppressed
historical native cause. No repair or generated test authorizes a new rental,
native run, resume of a terminal UUID, or reinterpretation of partial evidence.

## Minimal backup

The selected-export API is in `experiments.leaf_second_opinion.source_export`.
It uses a closed regular-file TAR stream and an independently observed expected
export-manifest digest. It never transports source images, weights, caches,
environments, private stores or historical archives. No temporary server archive
is required. The verifier defaults to bounded, read-only streaming; extraction
is intentionally unsupported. Hash and semantic checks must both pass.

After the native writer has exited, do not reuse its disabled RPC context.
The read-only exporter uses a separate finite **transfer-only** context anchored
to the independently retained `campaign.json` SHA256:

Run this API code with `python -B` and only the package's `code/` and `code/src/`
on the project import path; do not use the old checkout as an import fallback.

```python
from experiments.leaf_second_opinion.source_export import (
    open_read_only_export_context, build_selected_export,
    write_export_stream, verify_export_stream,
)

# Main supplies the actual root and independently captured candidate digest.
context = open_read_only_export_context(run_root, candidate_sha256, transfer_seconds=600)
selected = build_selected_export(run_root, context.receipt, context=context)
export_receipt = write_export_stream(selected, binary_sink, context=context)
# On the receiving side, use the separately retained export_receipt digest.
verified = verify_export_stream(binary_source, export_receipt['export_sha256'])
```

The context has no native dispatch, fit, publication or resume methods. The
caller provides bounded transport/sink management and retains its receipt;
this API makes no network request and never upgrades writer completion. Its
`export_sha256` is the canonical export-header/manifest digest, not a claim
that the complete TAR byte stream was separately hashed by that field.

Retain the selected stream once on the laptop plus the small independently
captured operator/live/backup receipts. Reuse the already retained code package
and original assets. Before an authorized transfer, check actual incoming bytes
and destination space, keeping15GiB free. A partial copy is not verified backup.
No unrelated deletion or storage purchase is authorized by this guide.

Backup transport is a separate finite operator action and must not restart the
study clock, fit selectors, change publication or relabel a late computation.
Stop only the specifically authorized instance after required results are
locally retained and verified and required workers/transfers have exited.
Provider actual stopped/exited state—not SSH loss or CLI exit—is stop evidence.
Never destroy/recycle data. Storage charges may remain after compute stops.

## Academic handoff

Preserve negative outcomes, all fixed controls, correct-vs-harm accounting and
the exploratory limitations. Report source-only results separately from earlier
comparison results. No native output exists merely because this package passes
generated tests. The next scientific decision comes from the completed fixed
source study; promotion and any untouched-test claim require their own justified
protocol. Human academic review remains a submission requirement.
