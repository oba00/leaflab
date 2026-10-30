# Run the extended Decision Playground

30 October 2026. This is the version the user asked us to keep and publish
before making further additions. It is independent of the preserved Tomato /
Flowers unified workbench. No model, training, GPU, npm install or image service
is needed for this retained-results version.

## Get the source and the existing private evidence

Use the existing private repository `oba00/leaflab`, branch
`codex/team-demo-2026-10-26`. Private-repository access is needed for its release
assets too. Do not make the photographs/evidence public or bypass access checks.

The only evidence download is the already-built **44,740,109-byte** canonical
packet. The server reads it directly; do not extract another asset tree.
Reuse an existing exact copy rather than downloading it again.

```sh
git clone --branch codex/team-demo-2026-10-26 https://github.com/oba00/leaflab.git
cd leaflab
python3 -B tools/storage_guard.py --preflight --incoming-bytes 67108864
gh release download decision-playground-2026-10-30 --repo oba00/leaflab \
  --pattern LeafLab_Open_Demo_Expert_Commission_2026-10-30.zip \
  --dir outputs/decision-playground-assets
```

Do not clone over an existing checkout. If you already have this branch, update
it in your usual way while preserving local changes. The64MiB write estimate
covers this one download plus small verification/runtime metadata; storage
admission still requires25GiB reserve plus twice the incoming estimate. Test
environments/dependencies need separate admission if you do not already have them.

Verify the packet with your platform's SHA256 utility. On macOS:

```sh
shasum -a 256 outputs/decision-playground-assets/LeafLab_Open_Demo_Expert_Commission_2026-10-30.zip
```

Required SHA256:
`3a31c65d8bee3a6ebfce3ef2ef35d2cfef1a6ee479a01c4d6ca827c98639e225`

The private release keeps assets outside Git. It contains the existing curated
reference/evidence packet and presentation context, not model weights, raw
training datasets or experiment caches. Original source/photographer notices
remain applicable. Never force-add it to Git or bypass the storage hooks.

## Run

Python3.11+ is sufficient; this server uses only the standard library. From the
checkout root, choose an unused local port:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -B tools/serve_decision_playground.py \
  --archive outputs/decision-playground-assets/LeafLab_Open_Demo_Expert_Commission_2026-10-30.zip \
  --port 8768
```

Open **http://127.0.0.1:8768/studio** for the extended version.
**http://127.0.0.1:8768/** keeps the original photo bench.
Do not use the owner's machine-specific localhost port as a teammate service.
If the port is occupied, choose another; do not kill an unrelated demo server.

Start with the photo, then use **Carry the mix to two photos** or
**Open the102-flower lens**. The new tools preserve the bench underneath.
The server refuses model-execution requests; new crops are not silently scored
or replaced with saved results. No API key or provider connection is needed.

## Check the implementation

Use your existing Node/Python test environment. Node tests need Node18+; the
Python checks use pytest. They do not load model weights or real tensors.

```sh
node --test apps/decision-playground/*.test.mjs
python3 -B -m pytest tests/presentation/test_decision_playground.py \
  tests/presentation/test_ambitious_expert_packet_20261030.py -q
```

At publication:44 Node and48 Python checks passed. The archive-builder source
is included to support the generated packet checks; teammates do not need to
run the owner-specific packet builder. Do not run it as part of demo setup.

Suggested browser checks:

1. Open the ten actual captures, keep an observation and change the score mix.
2. Apply one mix to correction AND regression; restore actual50/50.
3. Choose a class, combine/remove classes, switch each fitted run and restore
   all102. The full-study anchor must remain fixed.
4. Follow an error destination; check that the selected class and counts agree.
5. Open an available exact seed17 case, then resume the lens. Missing photos
   and other-seed responses must not be invented.
6. Keep/restore/export challenges. Escape must preserve the underlying expanded
   bench and its observations. Reduced motion must preserve the same states.

## What the results mean

Only50/50 is the recorded final score fusion. Other mixtures are what-if
arithmetic, not evaluated model improvements. Class pictures are training
references, not the missing official-test case photographs. Subsets are
post-hoc descriptive views, not new benchmarks; repeated fits are not extra
independent photos. The complete study remains86.82%→91.21% mean macro recall,
independently rounded+4.40pp, with1,182 corrections AND417 regressions.

[Implementation / actual browser checks / limitations](CHALLENGE_EXTENSION_20261030.md).
No new training is required for these tools. Fresh arbitrary-crop predictions
still require separately verified existing-runtime integration. Human rehearsal,
projector readability and a completed10-minute native demonstration are not claimed.
