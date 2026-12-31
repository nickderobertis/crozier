# A property required through an `allOf` member, left out of the worked call

**Kind:** `fern-defect`. Measured at Fern CLI 5.216.0 / fern-python-sdk 5.42.0,
#1092.

The measurement declares `PacketCreateLabelled`, an `allOf` of
`PacketCreate` (itself an `allOf` of `PacketForCreate`, over `PacketBase`
requiring `grower`, and `StorageTarget` declaring `binId`), a member adding
`label`, and a member requiring `binId` and `name`. Its committed golden types
`bin_id` and `grower` optional and documents `client.create_packet(name="name")`.

The committed golden [`docs/fern-measurements/naming-acceptance/required-only-members/fern-expected/`](../../fern-measurements/naming-acceptance/required-only-members/fern-expected/)
(`.fern/metadata.json`: 5.216.0 / 5.42.0), under the whole-request validator
(`tests/support/worked_calls_validate.py`):

```text
$ python tests/support/worked_calls_validate.py docs/fern-measurements/naming-acceptance/required-only-members/fern-expected docs/fern-measurements/naming-acceptance/required-only-members/openapi.yml
docstring_0 POST /packets: body {"name": "name"}: value: 'binId' is a required property
docstring_1 POST /packets: body {"name": "name"}: value: 'binId' is a required property
reference_2 POST /packets: body {"name": "name"}: value: 'binId' is a required property
readme_3 POST /packets: body {"name": "name"}: value: 'binId' is a required property
readme_4 POST /packets: body {"name": "name"}: value: 'binId' is a required property
```

crozier's calls also pass every property the complete schema requires through
its `allOf` members at any depth (`BodyDemands::required` in
`src/example_values.rs`): `bin_id="binId"` and `grower="grower"`. The
signature is unchanged, and the validator accepts all five calls. The region
rule `allof_required_body_argument` in `src/departures/worked_arguments.rs`
admits only arguments of a method call that Fern's call with the same opening
line does not pass, each a property some request body requires through an
`allOf` member and not on its own root, where the rest of the example is
Fern's. An argument the catalog explained before #1092 stays that departure's:
while `markdown-omitted-required-argument`, `inline-allof-required-override`,
`unsatisfied-body-example-arguments` or `docstring-required-nullable-none`
still applies in the file, this rule waits, and it takes only what they leave
(fergus's and `inline-required-override`'s required arguments keep their
earlier departures). The departures' demanded-argument set leaves these names
out for the same reason.

The journey `a_property_required_through_all_of_is_passed` in
`crates/crozier-e2e/tests/e2e/worked_call_validity.rs` holds it through
`crozier compare`, beside an unrelated difference in the same file that still
mismatches; its `sdk_env_` twin validates every documented call.

## A union member's own `allOf`

The shift exchange documents (sha256 prefixes `356c4f64` and `9446af8a`) post a union
whose member `RegularShiftExchangePost` requires `shift_a_id` and `shift_b_id` through
its `allOf`. The stored tree (the certified pair, Fern CLI 5.216.0 / fern-python-sdk
5.42.0) works `request=RegularShiftExchangePost(comment="Lorem ipsum dolor sit amet")`.
Validated against the component:

```text
{comment}  'shift_a_id' is a required property; 'shift_b_id' is a required property
```

crozier's call passes both. The names are accepted only inside that member's
constructor.

The journey
`comparison_rules::a_union_members_all_of_requirement_is_passed_to_that_member` holds
the rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds these
gaps as `output:356c4f642257/allof-required-argument-in-union-member` and
`output:9446af8a1229/allof-required-argument-in-union-member`.
