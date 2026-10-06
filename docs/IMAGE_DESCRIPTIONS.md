# Describe image

Start with [SETUP](SETUP.md). **Describe image** is the home screen: choose one
JPEG, PNG or WebP (up to8MiB/20megapixels), preview it, then explicitly press
**Describe**. Export HEIC first. No label, prompt or specialist questionnaire is
required. Import/preview alone runs no model.

## What a source-only clone can do

The upload, preview, unavailable-state UI, persistence, APIs and generated tests
are included. Actual new text needs the pinned pretrained Qwen3-VL-4B-Instruct
base and a compatible macOS Apple Silicon MPS FP16 environment. Neither weights
nor an owner's device-acceptance receipt is shipped. A fresh clone must show
unavailable until its own prerequisites are satisfied; do not fake readiness.
Linux, Windows, CUDA captioning and standalone distribution are not verified.

See [TEAM_ASSET_SETUP](TEAM_ASSET_SETUP.md) for public pinned base acquisition
and exact placement. Request only necessary project-specific inputs from the
owner. Captioning does not require leaf datasets, our LoRA adapter or trained
leaf checkpoints. Do not download an entire research workspace. No paid API or
GPU rental is required for the supported local Mac workflow. The launcher does
not install or download anything automatically.

## When the local runtime is ready

Cold loading and generation share a processing state; Cancel remains available.
The final result appears only after the parent confirms worker exit. Copy the
description, or select the readonly text if clipboard permission is unavailable.
Saved descriptions reopen without inference. Output is AI-generated and may be
wrong: not identification, diagnosis, treatment advice or proof of correctness.

Leaf comparison is a separate three-class tomato-leaf task with separately
trained checkpoints. Its optional Qwen classifier is not this captioning task.
Unfamiliar/non-leaf photos are not reliably rejected. [Research](RESEARCH_VIEW.md)
is retained comparison evidence, not a new upload result.

Photos and results stay in the private local workspace, not Git. Originals may
retain camera metadata; previews are metadata-stripped. Saved description photos
remain even if their Library case is removed. There is no description-history
deletion control in this version. Storage backups include descriptions/photos,
may contain EXIF, and are not encrypted; models and external archives are omitted.
Restore targets a fresh workspace; active attempts restore interrupted.

Failed/cancelled/interrupted attempts remain visible and never auto-retry.
After a connection loss, **Check pending request** looks up the same command;
it does not resubmit. An unconfirmed request blocks new submissions, including
after reload. Session storage holds only a small command identity, not photo
bytes or generated text. One shared local worker prevents competing model jobs.

Generated tests cover engineering/lifecycle boundaries, not caption quality.
The owner's prior bounded Mac acceptance is historical, not certification of
your machine. This integration does not establish a new algorithm or novelty.
