# Contributing to the private handoff

This v2 folder supports upload-first Test Bench development and review of retained Inspector evidence. The earlier handoff remains an unchanged delivery. It was prepared without initializing Git. Do not treat its presence as permission to create a remote, upload, publish, or grant a project license; coordinate those steps with the maintainer.

## A useful development change

1. Describe the user-visible problem, the affected module, and the expected behavior.
2. Use generated fixtures for application work. Preserve the original labels, source membership, parser meanings and metric denominators.
3. Make a focused change and run the relevant selection from [SETUP.md](SETUP.md). Add a meaningful regression when fixing behavior; documentation-only edits need suitable syntax/link checks rather than duplicated tests.
4. Report changed paths, commands/results, limitations and evidence status. Keep synthetic test outputs distinct from measured research results.
5. Ask the maintainer for the affected ownership review before integrating changes to scientific protocols, evidence contracts, model interfaces or persistence.

The original project routes scientific/data changes through Member A, VLM/runtime changes through Member B, and evaluation/reproducibility changes through Member C, with Main coordinating integration. Preserve attribution and record who implemented, reviewed and integrated a contribution. Human students remain responsible for understanding and defending submitted work.

The staged second-opinion study in [RESEARCH_PLAN.md](RESEARCH_PLAN.md) is a roadmap, not permission to train a router or run the native acceptance harness. Model acquisition, inference allowances and new data remain separately gated.

## Preserve accepted bytes

Scientific JSON/JSONL, original prediction streams and provenance-bound producer source are immutable inputs to accepted comparisons. Do not reformat them, normalize line endings, redact paths, regenerate IDs or update digests to make a check pass. Several optional model loaders bind producer source bytes as well as checkpoint bytes. Propose a separately versioned experiment or data contract when a scientific change is required.

The root `.gitattributes` disables automatic text conversion by default to protect copied bytes. New handoff Markdown and development requirements use LF. `.gitignore` excludes local environments, private stores, credentials, caches, weights, images and bulk outputs; its explicit small-output exceptions are an allowlist. Ignore rules are an accident-prevention aid, not a secret scanner or a redistribution license. Do not force-add ignored material or broaden `outputs/` to solve a local convenience issue.

Retain the supplied `HANDOFF_MANIFEST.json` as the delivery baseline. Subsequent authorized code edits may change their own source hashes; that does not authorize altering frozen scientific artifacts or claiming the original manifest still describes a changed checkout.

## Local state and evidence

Use your own workspace outside this folder. Do not commit application databases, WAL/SHM files, backups, session URLs, tokens, private images or dependency environments. Do not copy a running SQLite store. Approved saved-report transfer uses the application's verified backup/restore into a fresh workspace, with a separate review of its contents.

The two included comparison Markdown reports are historical evidence summaries. Links to omitted original archives or records are historical references, not a promise that every linked file ships here. Catalog entries likewise describe optional retained assets. Missing assets should be reported honestly rather than substituted with a different checkpoint or image set.

No broad cleanup, inference, training, download, provider call or spending is needed for ordinary Test Bench/Inspector development. Optional resource or access decisions remain explicit team decisions. There is no claim here that private GitHub access clears dataset, model, third-party source or institutional requirements.
