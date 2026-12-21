# The witness-search spec pool

The spec pool is every real-world OpenAPI document the witness searches have
fetched: the GitHub code-search and Sourcegraph identities the combination
population plan lists
([`identities.tsv.gz`](openapi-surface/witness-search-combination-populations/identities.tsv.gz),
[`search-identities.tsv`](openapi-surface/witness-search-combination-populations/search-identities.tsv)
and
[`census-identities.tsv`](openapi-surface/witness-search-combination-populations/census-identities.tsv)),
each held as its exact bytes under its SHA-256. A search reads it from disk, so a
later search reuses it instead of fetching it again.

## Where it lives

It lives on the maintainer's host, outside every checkout, under
`${XDG_CACHE_HOME:-$HOME/.cache}/crozier/spec-pool/`:

| path | what it holds |
|---|---|
| `spec-pool-<date>.tar.zst` | the pool at rest: one file per document, named by its SHA-256, compressed with zstd |
| `spec-pool-<date>.manifest.tsv` | one line per document in the archive: SHA-256, byte count, population and identity |
| `store/` | the unpacked pool, present only while a search reads it |

The acquisition tooling writes into `store/`. A document already held in
`${XDG_CACHE_HOME:-$HOME/.cache}/crozier/witness-populations/` (the population
screen's store) is hard-linked into it rather than copied.

## Unpacking it for a search, and packing it again

```sh
cd "${XDG_CACHE_HOME:-$HOME/.cache}/crozier/spec-pool"
mkdir -p store && zstd -dc spec-pool-<date>.tar.zst | tar -x -C store
# … point the search at it: population_screen.py screen --store "$PWD/store" …
rm -rf store   # the archive stays; nothing else depends on the unpacked copy
```

`population_screen.py acquire --store <dir>` skips every identity whose bytes the
store already holds. So to extend the pool, unpack it, acquire into `store/`, and
pack it again under a new date with its manifest.

## What it holds

The counts per population, the fetch dates and the archive's own SHA-256 are
recorded in the combination population record's
[pool section](openapi-surface/witness-search-combination-populations/README.md),
beside the acquisition ledger that names every document fetched or refused.
