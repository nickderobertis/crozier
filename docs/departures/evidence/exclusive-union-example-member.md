# A union's first member whose value the union rejects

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

## A member mapped to a union, whose value no alternative accepts

A discriminator may map a tag to a schema that is itself a union. Its wrapper
passes none of that union's fields. The pair writes `Course_Grill()` for the
probe [`kitchen-nested-mapping-target`](../../openapi-surface/probes/kitchen-nested-mapping-target.yml),
whose `GrillCourse` is a `oneOf` of `SteakOrder` (requiring `doneness`) and
`SkewerOrder` (requiring `count`), and `SurveyEntry_Level(value=1.1)` for a
tide-pool log (the journey's `UNSATISFIED_WRAPPED_MEMBER`) whose `WaterLevel` is
a number or a `GaugeReading` requiring `gauge`. The whole-request validator
rejects all five calls of each document on the pair's output, in both enum
modes:

```text
docstring_0 POST /tickets: body {"station": "grill"}: ['station']: 'grill' is not one of ['pastry']
docstring_0 POST /pools/{poolId}/entries: body {"value": 1.1, "entryType": "level"}: value: {'value': 1.1, 'entryType': 'level'} is not valid under any of the given schemas
```

`member_gives_way` in `src/ir.rs` reads a count of zero as a rejection only for
a member mapped to a union, whose value the wrapper's layout fixes. crozier
writes `Course_Pastry(item="item")` and
`SurveyEntry_Sighting(species="species")`, and the validator accepts all five
calls of each. A member whose own schema nests a `discriminator`, and one the
validator cannot decide, keep Fern's member. The journeys
`a_union_member_no_alternative_accepts_gives_way_to_an_exclusive_one` and
`a_wrapped_member_no_alternative_accepts_gives_way_to_an_exclusive_one` in
`crates/crozier-e2e/tests/e2e/worked_call_validity.rs` hold them through
`crozier compare`, and their `sdk_env_` twins validate every call. The
hand-written fixture
[`tidepool-survey-log`](../../openapi-surface/handwritten/tidepool-survey-log/openapi.yml)
holds the wrapped member the union accepts, which stays.
