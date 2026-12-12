# A union's first member whose value two alternatives accept

**Kind:** `fern-defect`. Measured at Fern CLI 5.216.0 / fern-python-sdk 5.42.0,
#1089.

The document declares `Target`, a `oneOf` of `StarTarget` (requiring
`magnitude`) and `GalaxyTarget` (open, every property optional) with a
`$class` discriminator. Its committed golden documents the first member,
`target=Target_Star(magnitude=1.1)`, which the open `GalaxyTarget` also
accepts: JSON Schema validation reads no `discriminator`.

The committed golden [`docs/openapi-surface/handwritten/telescope-renamed-discriminant/fern-expected/`](../../openapi-surface/handwritten/telescope-renamed-discriminant/fern-expected/)
(`.fern/metadata.json`: 5.216.0 / 5.42.0), under the whole-request validator
(`crates/crozier-e2e/tests/e2e/worked_calls_validate.py`):

```text
$ python crates/crozier-e2e/tests/e2e/worked_calls_validate.py docs/openapi-surface/handwritten/telescope-renamed-discriminant/fern-expected docs/openapi-surface/handwritten/telescope-renamed-discriminant/openapi.yml
docstring_0 POST /observations: body {"target": {"$class": "star", "magnitude": 1.1}}: ['target']: {'$class': 'star', 'magnitude': 1.1} is valid under each of {'$ref': '#/components/schemas/GalaxyTarget'}, {'$ref': '#/components/schemas/StarTarget'}
docstring_2 POST /observations: body {"target": {"$class": "star", "magnitude": 1.1}}: (the same)
reference_4 POST /observations: body {"target": {"$class": "star", "magnitude": 1.1}}: (the same)
readme_6 POST /observations: body {"target": {"$class": "star", "magnitude": 1.1}}: (the same)
readme_7 POST /observations: body {"target": {"$class": "star", "magnitude": 1.1}}: (the same)
```

crozier's IR checks the chosen member's worked value (its tag and the
properties its schema requires) against every alternative with the
conservative validator (`exclusive_member` in `src/ir.rs`). Where more than
one accepts it, the example takes the first other member whose value its own
alternative alone accepts: `target=Target_Galaxy()`, which `StarTarget`
rejects for its missing `magnitude`. The validator accepts all eight calls of
crozier's tree. The region rule `exclusive_union_member` in
`src/departures/worked_arguments.rs` admits an argument constructing one
member where Fern's, between the same lines, constructs a sibling member of a
discriminated union the source document declares, and the import line naming
the one member where Fern's names the other, only where the generator's own
test holds of the two (`member_alternatives` in `src/ir.rs`): Fern's member's
value two or more alternatives accept, crozier's exactly one. Any other
member swap, such as `bodies_responses`'s `bead=BeadRef_Wood(` written where
Fern constructs another bead, still mismatches.

The journey `a_union_member_two_alternatives_accept_gives_way_to_an_exclusive_one` in
`crates/crozier-e2e/tests/e2e/worked_call_validity.rs` holds it through
`crozier compare`, beside an unrelated difference in the same file that still
mismatches; its `sdk_env_` twin validates every documented call.
