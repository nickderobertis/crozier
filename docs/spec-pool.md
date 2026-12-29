# The witness-search spec pool

The spec pool holds every real-world OpenAPI document the witness searches have
fetched. That covers the GitHub code-search and Sourcegraph identities the combination
population plan lists
([`identities.tsv.gz`](openapi-surface/witness-search-combination-populations/identities.tsv.gz),
[`search-identities.tsv`](openapi-surface/witness-search-combination-populations/search-identities.tsv)
and
[`census-identities.tsv`](openapi-surface/witness-search-combination-populations/census-identities.tsv)),
plus what earlier searches retained. Each document is kept as its exact bytes and named by
its SHA-256. A search reads it from disk, so a later search reuses it instead of fetching
it again.

## Where it lives, and what it holds

The pool lives on the maintainer's host, outside every checkout, under
`${XDG_CACHE_HOME:-$HOME/.cache}/crozier/spec-pool/`. At rest it is compressed:

| file | what it holds |
|---|---|
| `spec-pool-2026-12-23.tar.zst` | the pool: 58,654 documents (11.2 GB unpacked, 606 MB packed), one file per document named by its SHA-256; SHA-256 `de412c1186ac0f37011db95214f4676e8695074e1fe9bcdfe89a7b070c2c8ff4` |
| `spec-pool-2026-12-23.manifest.tsv` | one line per document in that archive: SHA-256, bytes, population, and the identity (`repository:path@commit`) the acquisition ledger records for it |
| `spec-pool-2026-12-23-trees.tar.zst` | the witness searches' working trees: each candidate laid out at its repository path with the relative `$ref` siblings fetched at its commit, and the declarers the walks kept; SHA-256 `e24578cb76b0dbe6f1f6ada736920a5548f323ea0930aba7fd26d74da4423be3` |
| `readings/` | what `just spec-pool-coverage` measured of each document and golden, one file per version of the census script and one per version of `src/`; a file for an older version can be deleted |
| `documents/` | documents and sibling files `just recorded-comparisons` fetched at their pinned commits, by SHA-256 |
| `git/` | packed, blobless partial clones at the pinned commits the walks read (`jentic/jentic-public-apis`, `persona-id/persona-openapi`), with no working tree |

By population, the pool holds 52,598 GitHub code-search documents, 4,168 Sourcegraph
documents and 10 handed-off documents, plus 1,878 documents with no ledger identity. Those
1,878 were recovered from the retained worktree pools, the shared GitHub response cache or
the population store, and the population manifest names them by digest.

The acquisition ran from 2026-12-21 to 2026-12-23 through `population_screen.py acquire`
and its paced raw lane. Before it, 15,996 identities were already held in the population
store, 879 came from two earlier worktrees' retained pools, and 43 earlier-census documents
known only by digest came from the shared response cache. Every identity the plan names has
now been asked for. 1,640 answer HTTP 404 at their pinned commit and are gone. Every request
is in the combination population record's
[acquisition ledger](openapi-surface/witness-search-combination-populations/acquisition/acquisitions.jsonl).

The shape search of 2026-12-24 fetched 4,391 further documents, and recovered 49 from their
repositories' default branches, into the population store beside the pool
(`~/.cache/crozier/witness-populations/`, one file per SHA-256). They are not packed into this
archive: [`shape-identities.tsv`](openapi-surface/witness-search-combination-populations/shape-identities.tsv)
and [`continuation.tsv`](openapi-surface/witness-search-combination-populations/continuation.tsv)
name them, and `population_screen.py cached <sha256>` prints where one is kept.

What each of the 3,306 downloaded specs left untested exercises that no golden did, and
which goldens hold it, is the
[coverage record](openapi-surface/spec-pool-coverage/README.md).

## Unpacking it for a search, and packing it again

```sh
cd "${XDG_CACHE_HOME:-$HOME/.cache}/crozier/spec-pool"
mkdir -p store && zstd -dc spec-pool-2026-12-23.tar.zst | tar -x -C store
# point the search at it, e.g.:
#   population_screen.py screen --store "$PWD/store" ...
#   population_screen.py acquire --store "$PWD/store" ...
rm -rf store   # the archive stays; nothing else depends on the unpacked copy
```

`population_screen.py acquire --store <dir>` skips every identity whose bytes the store
already holds, by its SHA-256 pin. To extend the pool, unpack it, acquire into `store/`,
then pack it again under a new date with a fresh manifest and record the new counts and
SHA-256 here.
