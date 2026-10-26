# Why the adaptive interaction assay found almost nothing

26 October 2026. This is a saved-data audit, not new training, a revised gate,
or a positive replacement result. The original study remains unchanged.

The near-zero number on the old page was **not recognition accuracy**. It counted
feedback episodes that passed the predeclared interaction-materiality rule.
The app now puts the 12 actual endpoint scores and same-seed differences first.

## Verified finding

All 2,796 original episode JSON files were independently recomputed without
loading models or images. Utility, per-photo contrast, reductions, ranges,
qualifiers and leave-one-probe-out checks reproduce the frozen assessment and
completion register. No arithmetic, denominator or percentage-unit defect was
found in those saved-data checks. This does not prove the original forward passes
or every model-state operation correct.

| Training stage | Episodes | Repeat-sign pass | Above absolute floor | Above 5% of utility range | Joint qualifier |
| --- | ---: | ---: | ---: | ---: | ---: |
| Epochs 6–20 | 756 | 756 | 113 | 4 | 1 |
| Epochs 21–40 | 1,020 | 1,020 | 0 | 0 | 0 |
| Epochs 41–60 | 1,020 | 1,020 | 0 | 4 | 0 |

The two magnitude columns are separate tests, not successive funnel populations.
The absolute floor is 10 × epsilon = 1e-7 nats. Removing that floor alone would
still leave 4/756, 0/1,020 and 4/1,020 passing the unchanged relative rule, nowhere
near 20% in each stage. The sole joint qualifier also fails leave-one-probe-out
robustness. Identical recorded repeats show determinism, not independent sampling.

## Why this is a weak assay

Probe loss is true-label NLL of the equal-probability overview/detail mixture,
not teacher KL. Probes came from the optimizer's training population, excluding
the current anchor/batch but not held out from the full training trajectory.
Their median reference NLL shrank from approximately 7.07e-5 to 4.21e-6 and
2.21e-6 nats across the three stages. This is saturation of trained-on probes,
not evidence of equally strong unseen recognition.

The varied anchor changes four independent auxiliary view-KL terms inside a
12-image batch, then the assay observes just one temporary optimizer update.
The ordinary recognition input system is unchanged. Together these facts support
a limited/weak measurement-design diagnosis; they do not establish an exclusive
causal explanation or imply every adaptive method must fail.

No scientific result is repaired by making the threshold easier after looking.
The smallest useful follow-up is a versioned, predeclared measurement calibration
using unoptimized training-internal probes and unsaturated retained states,
before another full policy sweep. A different joint-set objective would require
fresh compatible controlled fits. These are proposals, not observed improvements
or authority to start training, rent a GPU or spend money.

## Provenance and reproduction

- Frozen completion register: `docs/finishing/2026-10-20/evidence-register.json`,
  SHA-256 `78096a6a294fb38f9fa1c8696c77f53c97116fa9f37dba0f51eb1a4866568764`.
- Frozen retained assessment: `outputs/preservation/teaching_normalized_study_56653769_20261019_retain4fix1/payload/run/run/study/assessment.json`,
  SHA-256 `c4229a151f84bf8402a3175f3a84c799a0bfb12326210d3511f2d26c0b626259`.
- Episode collection: 2,796 files /94,324,464 bytes. Ordered path/size/SHA manifest
  digest `641403f99c5546184b7cbefc08d4c7964e81b573617648bb852b1ff361ccafa4`.
- Small local audit packet: `outputs/adaptive_audit/20261026/member-a-measurement-audit.{py,json,md}`.
  JSON SHA-256 `979843ceb655c07e5e6c09145caf6b8fe03ac1785463e687a736024b8bdbe149`;
  script SHA-256 `9ca53fffc445d77e5e55b58fab6fb9624e7201cca409fd92a8f93606878c0b65`.
  It records the original arithmetic, true-label loss, sampler and auxiliary-loss
  source files, including their hashes. Raw loss vectors are not duplicated in Git.

Main independently ran the packet's `--verify` recomputation: PASS, with original
assessment/register unchanged. An initial check failed; an earlier draft had a
stale self-source byte count. That metadata defect was corrected and the final
frozen packet reproduced exactly. It did not change scientific calculations.

The audit packet/raw episode archive is separate private retained evidence, not
part of the small teammate demo sidecar. Running the app needs no raw episodes,
models or training. Reproducing this deeper audit needs that retained archive.
Both team reviews are internal AI review, not independent human scientific approval.
