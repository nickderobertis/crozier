# Spec-pool `examples` group: resolutions and comparison evidence

Evidence for the `examples` group of differences the spec-pool witness search
found between crozier and the certified pair (Fern CLI 5.216.0 with
fern-python-sdk 5.42.0): 10 root causes, 19 rows, 11 document hashes. It is a
point-in-time record that nothing re-runs. No file here holds Fern output:
only paths, line numbers, counts and attributions are kept.

Every comparison recorded here ran with the generator of the merge `0e066a6629`
(`main` at `61f3b5045d`). The later merge `efb807cf29` (`main` at `56acfcc3d8`)
brought the Cortexware fix to `src/emit.rs`, so its generator was compared again:

- the 22 document runs: each report has the same status, file count, differing
  paths and departure lines as the one in [`compare-runs/`](compare-runs/);
- the goldens: the `crozier-e2e` and `crozier-nested-discriminator-tests` suites,
  which hold each comparison to its `departures-ledger.tsv` rows, passed every
  golden comparison;
- the six goldens only the PyPI journeys compare: `crozier compare` matched each,
  applying as many departures as its row in [`goldens.tsv`](goldens.tsv).

## Causes and resolutions

The fixes are in `2eb8674240`; `98b4342219` pins the departures in
`tests/fixtures/departures-ledger.tsv`. The e2e journeys are in
`crates/crozier-e2e/tests/e2e/spec_pool_examples.rs`.

| Cause | Resolution |
| --- | --- |
| `single-ref-allof-sibling-example-ignored` | matches the pair |
| `described-allof-scalar-ref-example-lost` | matches the pair |
| `ref-union-first-ref-member-example` | matches the pair |
| `union-scalar-member-declared-example-over-leading-enum` | matches the pair |
| `allof-body-example-keyword-order` | matches the pair |
| `required-nullable-allof-ref-object-example-used` | matches the pair; its docstring `None` is the departure `docstring-required-nullable-none` |
| `optional-param-ref-to-allof-alias-minimal-call-unrecognised` | departure `minimal-worked-call-optional-parameter` |
| `query-oneof-first-ref-member-example` | departure `minimal-worked-call-optional-parameter` |
| `wrapped-docstring-call-departure-unrecognised` | departure `schema-rejected-name-example` |
| `renamed-path-param-declared-example-dropped` | departure `schema-rejected-name-example` |

## The group's documents

`crozier compare` ran once per document hash and mode against that document's
certified tree. [`compare-runs/`](compare-runs/) quotes each run's report
(`<sha>-<mode>.txt`), without the scratch path of its diff file and with the
home directory written `~`. [`compare-runs.tsv`](compare-runs.tsv) holds one
row per run.

The config of each run:

```yaml
generators:
  python:
    spec: ./openapi.<ext>          # the pool document
    output: ./sdk
    package-name: fern
    project-name: default-package-name
    enum-type: python-enums        # or literals
```

The wallet document (`f0df0b54fdeb`) matches in both modes. In the other ten,
each mode leaves the same files, and
[`residual-files.tsv`](residual-files.tsv) names the cause owning each one. All
117 belong to the `multipart-misc` or `union-nullable` group, whose fixes were
not on `main` at this head; none belongs to `examples`.

An `examples` row also names some of those files. Their changed lines were read,
and each belongs to another group:

- trigger.dev `reference.md`, `runs/client.py`: only the `filter` parameter's type;
- OpenMeter `product_catalog/client.py`: only the `key_version` type;
- PeerTube and bastyon-video `video/client.py`: only `upload_legacy`'s missing
  `videofile`; `video_playlists/client.py`: only `playlist_id`'s type;
- PeerTube and bastyon-video `reference.md`: those, the `Id` parameter types,
  the optional token request, and the `video_id` union member crozier hoists as
  a model;
- freee `reference.md`: only the `reporting_section_ids[]` query arrays;
- Waves `reference.md`: only the `id` array of `get_multiple_txs`.

The pool archive does not hold freee `8f4005a727bd`; it was read from its
pinned upstream commit `687c1673e29a807db8fe88ac4106ccd0967e407b` and its
sha256 checked.

## Every golden the change can reach

The fixes are in `src/ir.rs` and `src/emit.rs`, which every golden's generation
passes through, so all 1547 goldens of `tests/fixtures/compared-goldens.json`
were compared. [`goldens.tsv`](goldens.tsv) has one row per golden: its result,
the test (or `crozier compare`) that compared it, and its departures by id,
summed where more than one comparison reads that golden.

- **test** (1541): `crates/crozier-e2e/departures-ledger.sh` regenerated each
  golden, compared it byte for byte and recorded the departures it applied. The
  rewritten ledger is byte-identical to the committed one, so each golden's
  departures are exactly its ledger rows.
- **compare** (6): the goldens only the PyPI journeys compare
  (`JOURNEY_ONLY_GOLDENS`) ran through `crozier compare` against their committed
  `fern-expected/`. Each `matched` with exit 0. Their rows count every departure
  the compare applied.
