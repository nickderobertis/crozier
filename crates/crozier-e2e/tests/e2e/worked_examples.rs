//! The worked-example, example-validity and documentation-rendering tickets
//! of #966, each settled against a from-scratch document under [`DIR`] and the
//! certified pair's complete tree for it (Fern CLI 5.216.0, fern-python-sdk
//! 5.42.0), in both enum modes.
//!
//! Every case runs the real binary, compares its SDK with the certified tree
//! file for file under the departures ledger, and asserts the bytes each ticket
//! decides in the generated file it decides them in.

use std::path::Path;

use super::union_inheritance::{
    enum_failures_in, generate_in, literals_failures_in, literals_tree_in,
    tampered_enum_failures_in,
};
use super::{python_env_with, repo_root};

/// Where the measurements live; each case's `fern-expected/` is a compared golden.
pub(crate) const DIR: &str = "docs/fern-measurements/worked-examples";

// llmlint: ignore-block[expensive_tests_stay_behind_their_own_edge] Each journey below generates one small SDK per case and compares it whole, on the crozier-e2e edge every other golden comparison shares; splitting that edge is the drafted follow-up "Give crozier-e2e's generator-replay journeys an Nx edge narrower than e2eReads".
/// A ticket's characteristic bytes: `(ticket, file, bytes crozier writes)`.
type Check<'a> = (&'static str, &'static str, &'a str);

/// Generate `case` in both enum modes, hold each SDK whole to its certified
/// tree, and assert every check's bytes in the python-enums SDK.
pub(crate) fn holds(case: &str, checks: &[Check<'_>]) {
    let temp = tempfile::tempdir().expect("output tempdir");
    let out = temp.path().join("sdk");
    generate_in(DIR, case, "python-enums", &out);
    let mut failures = enum_failures_in(DIR, case, &out);
    for (ticket, file, bytes) in checks {
        let written = std::fs::read_to_string(out.join(file))
            .unwrap_or_else(|error| panic!("{ticket} {case}: {file}: {error}"));
        if !written.contains(bytes) {
            failures.push(format!(
                "{ticket} {case}: {file} lacks {bytes:?}:\n{written}"
            ));
        }
    }
    let overlay = temp.path().join("literals");
    generate_in(DIR, case, "literals", &overlay);
    failures.extend(literals_failures_in(DIR, case, &overlay));
    assert!(failures.is_empty(), "{}", failures.join("\n\n"));
}

/// #540: a README worked argument that is a map puts each pair on its own line
/// whatever its value type, as `reference.md` does: two numeric, string or
/// boolean pairs alike, and a one-pair map too.
#[test]
fn documentation_maps_spread_every_pair() {
    holds(
        "numeric-dict-pairs",
        &[
            (
                "#540",
                "README.md",
                "    position={\n        \"lat\": 41.5,\n        \"lon\": -70.25\n    },",
            ),
            (
                "#540",
                "README.md",
                "    toggles={\n        \"lamp\": True,\n        \"horn\": False\n    },",
            ),
            (
                "#540",
                "README.md",
                "    offset={\n        \"dx\": 3\n    },",
            ),
        ],
    );
}

/// #927: a placeholder map item of a list inside a README worked argument is
/// spread one pair per line, as `reference.md` writes it.
#[test]
fn readme_list_map_items_spread_as_the_reference_does() {
    holds(
        "readme-list-map-items",
        &[(
            "#927",
            "README.md",
            "    notes=[\n        {\n            \"key\": \"value\"\n        }\n    ],",
        )],
    );
}
/// #928: a fenced root docstring with no line ending in a backslash leaves its
/// blank lines empty; one with such a line keeps them indented, as ruff leaves
/// a docstring it cannot reflow.
#[test]
fn fenced_docstrings_leave_blank_lines_empty_unless_a_line_continues() {
    holds(
        "fenced-docstring-blanks",
        &[
            (
                "#928",
                "src/fern/client.py",
                "        notice = client.list_notices()\n\n        print(notice)\n",
            ),
            (
                "#928",
                "src/fern/client.py",
                "          --data-urlencode 'since=2020-01-01'\n        \n        echo done\n",
            ),
        ],
    );
}

/// #929: a tab in a property description is a `\t` escape inside its
/// `pydantic.Field(description=…)` literal, while the docstring beside it keeps
/// the four spaces Fern's writer puts for a tab.
#[test]
fn field_description_literals_escape_their_tabs() {
    holds(
        "field-description-tabs",
        &[
            (
                "#929",
                "src/fern/types/permit.py",
                "description=\"Exemption codes - Code\\tReason 1.\\tResident 2.\\tVisitor\")",
            ),
            (
                "#929",
                "src/fern/types/permit.py",
                "    Exemption codes - Code    Reason 1.    Resident 2.    Visitor\n",
            ),
        ],
    );
}

/// #930: a keep-chomped (`|+`) description keeps its trailing blank line where
/// it documents the argument of a body schema used only as that body, and is
/// trimmed where the schema is also a model.
#[test]
fn kept_description_blank_lines_follow_the_body_schema() {
    holds(
        "kept-blank-descriptions",
        &[
            (
                "#930",
                "src/fern/client.py",
                "            A free remark.\n\n\n        tide : typing.Optional[float]",
            ),
            (
                "#930",
                "src/fern/client.py",
                "                Give it as a basin name or a pontoon range.\n\n        depth : typing.Optional[int]",
            ),
        ],
    );
}

/// #931: a property restating a described parent field by a bare `$ref` is
/// documented by its own (absent) description, and a required typeless inline
/// body property documents nothing; the optional typeless control keeps its own.
#[test]
fn restated_and_typeless_fields_use_their_own_descriptions() {
    holds(
        "restated-reference-descriptions",
        &[
            (
                "#931",
                "src/fern/types/berth_linked.py",
                "    outline: typing.Optional[Outline] = None\n",
            ),
            (
                "#931",
                "src/fern/client.py",
                "        position : typing.Any\n\n        size : str",
            ),
            (
                "#931",
                "src/fern/client.py",
                "        colour : typing.Optional[typing.Any]\n            Its colour, if painted",
            ),
        ],
    );
}

/// #864: a worked example's string escapes are doubled in the docstring, so the
/// call Python's `help()` shows is the call the README writes (the
/// `docstring-example-escapes` departure).
#[test]
fn docstring_examples_keep_their_string_escapes() {
    holds(
        "docstring-example-escapes",
        &[(
            "#864",
            "src/fern/client.py",
            "            entry='Moored at dawn.\\\\nWind\\\\tNE 12 kn, \"steady\"',",
        )],
    );
}

/// #541: an enum example narrowed by a dropped `allOf` member's constraints
/// takes the first member they admit; #960: so does an enum whose own pattern
/// and length, or own `not`, reject its first member (the
/// `pattern-narrowed-enum-example` departure), while a first member they admit,
/// a member set none of which they admit, and an undecidable `format` keep the
/// first member, as the certified pair writes it.
#[test]
fn narrowed_enum_examples_take_a_member_the_constraints_admit() {
    holds(
        "composed-enum-constraints",
        &[(
            "#541",
            "src/fern/client.py",
            "            state=ParcelState.STAMPED,",
        )],
    );
    // `Passage.side` admits no member of its enum, so no value satisfies
    // `POST /passages`, and the member kept is the pair's.
    crate::full_schema::unsatisfiable(&["POST /passages"]);
    holds(
        "inline-enum-constraints",
        &[
            (
                "#960",
                "src/fern/client.py",
                "            window=PassageWindow.EBB,",
            ),
            (
                "#960",
                "src/fern/client.py",
                "            tide=BookMooringRequestTide.EBB,",
            ),
            (
                "#960",
                "src/fern/client.py",
                "            gate=PassageGate.LOWER,",
            ),
            (
                "#960",
                "src/fern/client.py",
                "            lane=PassageLane.EAST,",
            ),
            (
                "#960",
                "src/fern/client.py",
                "            side=PassageSide.PORT,",
            ),
            (
                "#960",
                "src/fern/client.py",
                "            pilot=PassagePilot.HARBOUR,",
            ),
        ],
    );
}

/// #937: a `format: date` property's declared unquoted YAML date is its worked
/// value, the `2000-01-23` sentinel included (the
/// `declared-timestamp-property-example` departure), and a quoted `date`
/// component example is the path argument's value, as the certified pair
/// writes it.
#[test]
fn declared_dates_are_the_worked_values() {
    holds(
        "declared-date-examples",
        &[
            (
                "#937",
                "src/fern/client.py",
                "            sailed_on=datetime.date.fromisoformat(\n                \"2031-04-02\",\n            ),",
            ),
            (
                "#937",
                "src/fern/client.py",
                "            checked_on=datetime.date.fromisoformat(\n                \"2000-01-23\",\n            ),",
            ),
            (
                "#937",
                "src/fern/client.py",
                "            day=datetime.date.fromisoformat(\n                \"2031-06-21\",\n            ),",
            ),
        ],
    );
}

/// #933: a docstring constructor for an `allOf` of two `$ref`s lists the later
/// member's fields first, whether an inline member restates their fields or
/// adds its own, which follows them; an `allOf` of a `$ref` and an inline member
/// keeps declaration order.
#[test]
fn reference_compositions_list_the_later_member_first() {
    holds(
        "composed-reference-order",
        &[
            (
                "#933",
                "src/fern/orders/client.py",
                "            buyer=Buyer(\n                pier=\"pier\",\n                slip=1,\n                name=\"name\",\n                phone=\"phone\",\n            ),",
            ),
            (
                "#933",
                "src/fern/orders/client.py",
                "            lessee=Lessee(\n                pier=\"pier\",\n                slip=1,\n                name=\"name\",\n                phone=\"phone\",\n                deck=\"deck\",\n            ),",
            ),
            (
                "#933",
                "src/fern/orders/client.py",
                "            terms=Terms(\n                kind=\"kind\",\n                due_on=\"due_on\",\n            ),",
            ),
        ],
    );
}

/// #935: an undiscriminated union whose first member declares no example is
/// worked from the first member that does, a field that member inherits from
/// its base passed from that example too.
#[test]
fn union_examples_take_the_member_declaring_one() {
    holds(
        "union-example-member",
        &[(
            "#935",
            "src/fern/watches/client.py",
            "            trigger=TideTrigger(\n                station=\"harbour-mouth\",\n                height_m=2.5,\n            ),",
        ), (
            "#935",
            "src/fern/watches/client.py",
            "            alarm=SurgeAlarm(\n                id=\"alarm-7\",\n                surge_m=1.2,\n            ),",
        )],
    );
}

/// #891: an operation whose importer builds no example passes no optional body,
/// while a required body and one beside a resolved response keep theirs. The
/// request body `plan_firing` declares required is passed though its signature
/// is optional: the pair's bare call sends none, which the operation rejects
/// (crozier#1092, the `required-body-fallback-argument` departure).
#[test]
fn unexampled_operations_omit_their_optional_bodies() {
    holds(
        "unresolved-response-optional-body",
        &[
            (
                "#1092",
                "src/fern/firings/client.py",
                "        client.firings.plan_firing(\n            request={\"string\": {\"key\": \"value\"}},\n        )",
            ),
            (
                "#891",
                "src/fern/firings/client.py",
                "        client.firings.record_firing(\n            request={\"key\": \"value\"},\n        )",
            ),
        ],
    );
}

/// #932: an optional query array of enum items is left out of the worked call,
/// a plain string array keeps its item example, and a required enum array is
/// passed.
#[test]
fn optional_enum_query_arrays_are_left_out_of_worked_calls() {
    holds(
        "optional-enum-query-arrays",
        &[
            (
                "#932",
                "src/fern/glazes/client.py",
                "        client.glazes.list_glazes(\n            palette=[\"celadon\"],\n        )",
            ),
            (
                "#932",
                "src/fern/glazes/client.py",
                "        client.glazes.list_required_glazes(\n            finish=[Finish.SATIN],\n        )",
            ),
        ],
    );
}

/// #934: where a shared `$ref` body's duplicate operation collapses, crozier's
/// `reference.md` lists the flattened arguments its methods take, in signature
/// order, where the certified pair lists a `request` it puts ahead of the query
/// parameters (the `request-alias-reference-parameters` departure).
#[test]
fn reference_lists_the_flattened_body_after_the_queries() {
    holds(
        "alias-body-reference-order",
        &[(
            "#934",
            "reference.md",
            "**crew_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` \n    \n</dd>\n</dl>\n\n<dl>\n<dd>\n\n**title:** `typing.Optional[str]` ",
        )],
    );
}

/// #936: typeless body values keep every argument the signature requires (the
/// `typeless-body-required-arguments` departure), and the docstring's call
/// passes each required nullable field, typeless or not, as `None`, as the
/// pair's own `reference.md` does (the `docstring-required-nullable-none`
/// departure).
#[test]
fn typeless_body_values_keep_required_arguments() {
    holds(
        "typeless-body-values",
        &[
            (
                "#936",
                "src/fern/locker/client.py",
                "        client.locker.update_annotations(\n            locker_id=\"lockerId\",\n            data={\"key\": \"value\"},\n        )",
            ),
            (
                "#936",
                "src/fern/locker/client.py",
                "        client.locker.create_workspace(\n            kind=\"kind\",\n            branch=None,\n            extra=None,\n        )",
            ),
        ],
    );
}

/// The `const-member-over-unparseable-datetime` departure: a required union of
/// a date-time string and the constant `now` is worked from the constant's
/// member in every writer, where the pair's `reference.md` passes
/// `datetime.datetime.fromisoformat("now")`, which raises before any request.
/// The literals overlay inherits the base's README, where crozier's literals
/// output departs at other lines than its python-enums output does; the ledger
/// holds each comparison to its own rows there (issue #1060).
#[test]
fn datetime_or_constant_unions_are_worked_from_the_constant() {
    holds(
        "datetime-const-union",
        &[
            (
                "const-member-over-unparseable-datetime",
                "reference.md",
                "from fern.batches import ExpiryExpireAfterOne\n",
            ),
            (
                "const-member-over-unparseable-datetime",
                "reference.md",
                "    expire_after=ExpiryExpireAfterOne.NOW,\n",
            ),
            (
                "const-member-over-unparseable-datetime",
                "src/fern/batches/client.py",
                "            expire_after=ExpiryExpireAfterOne.NOW,\n",
            ),
        ],
    );
}

/// The `example-contradicted-union-variant` departure: a declared example that
/// omits the first alternative's required `routeType` and satisfies the second
/// is worked as the second, where the pair constructs the first and invents the
/// discriminating value the example leaves out.
#[test]
fn declared_examples_construct_the_alternative_they_satisfy() {
    holds(
        "contradicted-union-variant",
        &[
            (
                "example-contradicted-union-variant",
                "reference.md",
                "    desired_state=WebRouteState(\n        ingress=Ingress(\n            path=\"/api/lanes/\",\n        ),\n",
            ),
            (
                "example-contradicted-union-variant",
                "src/fern/routes/client.py",
                "            desired_state=WebRouteState(\n",
            ),
        ],
    );
}

/// The `none-variant-snippet-name` departure: the class of a variant tagged
/// `none` is `GaugeAccess_None` in the package and every docstring, which the
/// pair's Markdown imports and constructs as `GaugeAccess_None_`.
#[test]
fn a_none_tagged_variant_is_constructed_by_its_class_name() {
    holds(
        "none-tagged-variant",
        &[
            (
                "none-variant-snippet-name",
                "README.md",
                "from fern import FernApi, GaugeAccess_None\n",
            ),
            (
                "none-variant-snippet-name",
                "reference.md",
                "    access=GaugeAccess_None(),\n",
            ),
        ],
    );
}

/// The `required-selector-body-arguments` departure: a flattened body whose
/// `$ref` parent's `oneOf` requires one of its own properties keeps each as an
/// optional argument sent under its wire name, where the pair's method takes
/// neither. The fixture's own schema admits no value (it requires
/// `signer_id`, which its closed selector does not declare); that the
/// argument makes a satisfiable selector's call valid is
/// `sdk_env_full_schema_validator_classifies_an_unsatisfiable_schema_beside_a_satisfiable_control`'s.
#[test]
fn required_selector_properties_stay_arguments() {
    crate::full_schema::unsatisfiable(&["POST /ballots/approve"]);
    holds(
        "required-selector-arguments",
        &[
            (
                "required-selector-body-arguments",
                "src/fern/ballots/client.py",
                "        vault_id: typing.Optional[str] = OMIT,\n        vault_alias: typing.Optional[str] = OMIT,\n",
            ),
            (
                "required-selector-body-arguments",
                "src/fern/ballots/raw_client.py",
                "\"vault_id\": vault_id,",
            ),
        ],
    );
}

/// #1057: an inline `allOf` member's `required` overrides the base it
/// composes, so the flattened body's argument stays required and every worked
/// call passes it (`inline-allof-required-override`), where the pair's is
/// optional and its calls omit a property the schema requires.
#[test]
fn inline_member_required_overrides_stay_required_arguments() {
    holds(
        "inline-required-override",
        &[
            (
                "#1057",
                "src/fern/user/client.py",
                "        password: str,\n        role_id: str,\n",
            ),
            (
                "#1057",
                "src/fern/user/client.py",
                "            role_id=\"roleId\",\n",
            ),
        ],
    );
}

/// #1058: a list whose items are themselves lists bounded by `minItems` pads
/// the inner list to its own bound (`schema-rejected-array-length-example`).
#[test]
fn nested_bounded_lists_are_padded_to_their_own_length() {
    holds(
        "nested-union-pairs",
        &[(
            "#1058",
            "README.md",
            "            \"targetAssets\",\n            \"targetAssets\"\n",
        )],
    );
}

/// #1052: a multipart `date-time` part's worked value is the valid instant it
/// declares (`declared-example-over-placeholder`), beside the required file.
#[test]
fn multipart_datetime_parts_keep_their_declared_instant() {
    holds(
        "multipart-datetime-parts",
        &[(
            "#1052",
            "README.md",
            "    file_created_at=datetime.datetime.fromisoformat(\"2024-01-01T00:00:00+00:00\"),\n",
        )],
    );
}

/// #1055: a flattened URL-encoded form's reference rows name the arguments
/// the method takes (`request-alias-reference-parameters`), where the pair
/// documents a `request` the signature does not have.
#[test]
fn urlencoded_form_reference_rows_name_the_methods_arguments() {
    holds(
        "urlencoded-form-reference",
        &[("#1055", "reference.md", "**data:** `Pet` \n")],
    );
}

/// #1048 and #1056: an inline property or array-item union whose mapping
/// names no declared component keeps the pair's tagged wrappers, each filled
/// with the fields of the member its tag recovers
/// (`dangling-mapping-variant-fields`).
#[test]
fn undeclared_mapping_targets_keep_their_members_fields() {
    holds(
        "dangling-inline-unions",
        &[(
            "#1048",
            "src/fern/types/message_content_one_item.py",
            "class MessageContentOneItem_Image(UniversalBaseModel):\n    type: typing.Literal[\"image\"] = \"image\"\n    url: str\n",
        )],
    );
}

/// #1059: a nullable member of a tagged union keeps the pair's wrapper class
/// and optional `value`, read from and written to the flat wire object
/// (`nested-discriminator-flat-wire`).
#[test]
fn nullable_tagged_members_keep_the_wrapper_on_a_flat_wire() {
    holds(
        "nullable-tagged-members",
        &[
            (
                "#1059",
                "src/fern/types/trs.py",
                "    value: typing.Optional[LinkedCrs] = None\n",
            ),
            (
                "#1059",
                "src/fern/types/trs.py",
                "        def _unflatten_value(cls, data: typing.Any) -> typing.Any:\n",
            ),
        ],
    );
}

/// #1051: a `date-time` query whose `minLength` no `Z`-suffixed instant
/// reaches is sent with its UTC offset spelled out
/// (`length-bounded-datetime-query-offset`).
#[test]
fn length_bounded_datetime_queries_spell_their_utc_offset() {
    holds(
        "length-bounded-datetime-queries",
        &[(
            "#1051",
            "src/fern/raw_client.py",
            "\"until\": serialize_datetime(until).replace(\"Z\", \"+00:00\"),",
        )],
    );
}

/// #945 and #947: list, map and union path parameters keep crozier's worked
/// values that bind to the signature (the `list-path-parameter-example`
/// departure), and the README anchors on the first operation the certified pair
/// can work.
#[test]
fn composite_path_parameters_keep_valid_worked_values() {
    holds(
        "composite-path-parameters",
        &[
            (
                "#947",
                "src/fern/berths/client.py",
                "        client.berths.get_berth(\n            berth=SlipKey(\n                slip=\"slip\",\n            ),\n        )",
            ),
            (
                "#945",
                "src/fern/berths/client.py",
                "        client.berths.get_hulls(\n            hull_ids=[\"hullIds\"],\n        )",
            ),
            (
                "#945",
                "src/fern/berths/client.py",
                "        client.berths.get_tides(\n            marks={\"key\": \"value\"},\n        )",
            ),
            ("#947", "README.md", "client.berths.get_hulls(\n"),
        ],
    );
}

/// #987: a body the method annotates `bytes` is passed bytes in every writer,
/// whether its value is the `"string"` sample or the document's declared
/// example (the `binary-body-example` departure): ASCII text keeps the quoting
/// each writer gives it behind a `b` prefix, and non-ASCII text is its UTF-8
/// octets as `\xNN` escapes, doubled in a docstring as every escape is there.
#[test]
fn binary_body_examples_are_bytes_in_every_writer() {
    holds(
        "binary-body-examples",
        &[
            (
                "#987",
                "README.md",
                "client.blobs.upload_blob(\n    request=b\"string\",\n)",
            ),
            (
                "#987",
                "src/fern/blobs/client.py",
                "            request=b\"string\",\n",
            ),
            (
                "#987",
                "src/fern/blobs/client.py",
                "            request=b'note \"quoted\" body',\n",
            ),
            (
                "#987",
                "src/fern/blobs/client.py",
                "                request=b'note \"quoted\" body',\n",
            ),
            (
                "#987",
                "src/fern/blobs/client.py",
                "            request=b\"caf\\\\xc3\\\\xa9 receipt\",\n",
            ),
            (
                "#987",
                "reference.md",
                "    request=b\"note \\\"quoted\\\" body\",\n",
            ),
            (
                "#987",
                "reference.md",
                "    request=b\"caf\\xc3\\xa9 receipt\",\n",
            ),
        ],
    );
}

/// #990: a worked call's argument line ends with its comma, which the width
/// counts: in the async docstring a list or map reaching column 81 with it is
/// spread one item per line with a trailing comma, while one ending at column
/// 80 stays on its line, as each does in the sync docstring.
#[test]
fn worked_call_arguments_count_their_comma_in_the_width() {
    holds(
        "nested-argument-widths",
        &[
            (
                "#990",
                "src/fern/bulletins/client.py",
                "                cc_addresses=[\n                    \"alpha-one@example.com\",\n                    \"second-beta-twoooo@example.com\",\n                ],\n",
            ),
            (
                "#990",
                "src/fern/bulletins/client.py",
                "                bcc_addresses=[\"alpha-on@example.com\", \"second-beta-twooo@example.com\"],\n",
            ),
            (
                "#990",
                "src/fern/bulletins/client.py",
                "                routing={\n                    \"priority\": \"high\",\n                    \"channel\": \"postal-mail-express-one-twooo\",\n                },\n",
            ),
            (
                "#990",
                "src/fern/bulletins/client.py",
                "                handling={\"priority\": \"high\", \"channel\": \"postal-mail-express-one-tww\"},\n",
            ),
            (
                "#990",
                "src/fern/bulletins/client.py",
                "            cc_addresses=[\"alpha-one@example.com\", \"second-beta-twoooo@example.com\"],\n",
            ),
        ],
    );
}
// llmlint: ignore-end[expensive_tests_stay_behind_their_own_edge]

/// One repaired or changed value to validate:
/// `(dir, case, mode, file, pointer, argument, exit, crozier's verdict)`.
type ValueCase = (
    &'static str,
    &'static str,
    &'static str,
    &'static str,
    String,
    &'static str,
    i32,
    &'static str,
);

// llmlint: ignore-block[expensive_tests_stay_behind_their_own_edge] This `sdk_env_*` journey runs only in the `sdk-env` project, which AGENTS.md promotes out of the affected tier into its own required CI leg, so no unrelated edit newly triggers it; `#[ignore]` is the one mechanism crates/crozier-e2e/AGENTS.md gives for routing a journey there.
/// Every worked call each measurement's crozier SDK documents (its docstrings,
/// `reference.md` and README), in both enum modes, binds to that SDK's
/// signatures under pyright, where the certified
/// trees' calls the departures correct do not (a missing required argument, a
/// list or map passed a string, a string passed to bytes, an escape evaluated
/// into a broken literal); and each repaired value validates against its source
/// schema with `validate.py` (`docs/departures/evidence/invalid-example-values/`)
/// where Fern's is rejected, while a declared date and Fern's placeholder both
/// validate.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI, runs mypy/pytest); run via `just test-sdk-env`"]
fn sdk_env_worked_examples_bind_and_their_repaired_values_validate() {
    let python = python_env_with(
        "crozier-worked-examples-typecheck",
        &[
            "httpx",
            "pydantic",
            "pytest",
            "pyright==1.1.414",
            "jsonschema==4.26.0",
            "PyYAML==6.0.3",
        ],
    )
    .expect("an environment holding pyright, jsonschema and PyYAML");
    let root = repo_root();
    let checker = root.join("tests/support/worked_examples_typecheck.py");
    let check = |tree: &Path| {
        std::process::Command::new(&python)
            .arg(&checker)
            .arg(tree)
            .env("PYTHONDONTWRITEBYTECODE", "1")
            .output()
            .expect("run the worked-example type check")
    };
    let temp = tempfile::tempdir().expect("output tempdir");
    let mut cases: Vec<String> = std::fs::read_dir(root.join(DIR))
        .expect("the measurements")
        .filter_map(Result::ok)
        .filter(|entry| entry.path().join("fern-expected").is_dir())
        .map(|entry| entry.file_name().to_string_lossy().into_owned())
        .collect();
    cases.sort();
    assert!(cases.len() >= 19, "{cases:?}");
    for case in &cases {
        for mode in ["python-enums", "literals"] {
            let out = temp.path().join(format!("{case}-{mode}"));
            generate_in(DIR, case, mode, &out);
            let run = check(&out);
            assert!(
                run.status.success(),
                "{case} ({mode}): {}{}",
                String::from_utf8_lossy(&run.stdout),
                String::from_utf8_lossy(&run.stderr)
            );
        }
    }
    // The required binary part's calls bind in both modes: two docstring
    // calls, the reference usage and the README's sync and async calls all pass
    // `file=b"file"` to its `FormFile` (bytes) annotation.
    let multipart = "docs/fern-measurements/bodies-responses";
    // A body composed of two `$ref`s alone: every worked call passes both
    // parents' fields and the union field's first member, and binds.
    for mode in ["python-enums", "literals"] {
        let out = temp.path().join(format!("composed-reference-body-{mode}"));
        generate_in(multipart, "composed-reference-body", mode, &out);
        let run = check(&out);
        assert!(
            run.status.success(),
            "composed-reference-body ({mode}): {}{}",
            String::from_utf8_lossy(&run.stdout),
            String::from_utf8_lossy(&run.stderr)
        );
    }
    for mode in ["python-enums", "literals"] {
        let out = temp
            .path()
            .join(format!("multipart-binary-required-part-{mode}"));
        generate_in(multipart, "multipart-binary-required-part", mode, &out);
        let readme = std::fs::read_to_string(out.join("README.md")).expect("the README");
        assert_eq!(
            readme.matches("file=b\"file\",").count(),
            2,
            "{mode}: {readme}"
        );
        let run = check(&out);
        let stdout = String::from_utf8_lossy(&run.stdout);
        assert!(
            run.status.success(),
            "{mode}: {}",
            String::from_utf8_lossy(&run.stderr)
        );
        assert!(
            stdout.contains("8 worked examples type-check"),
            "{mode}: {stdout}"
        );
    }
    // A README call passing the str Fern writes for the bytes part fails as a
    // README example, and the corrected call passes again.
    let out = temp
        .path()
        .join("multipart-binary-required-part-python-enums");
    let readme = out.join("README.md");
    let corrected = std::fs::read_to_string(&readme).expect("the README");
    std::fs::write(
        &readme,
        corrected.replacen("file=b\"file\",", "file=\"file\",", 1),
    )
    .expect("break the call");
    let run = check(&out);
    let report = String::from_utf8_lossy(&run.stderr);
    assert_eq!(run.status.code(), Some(1), "{report}");
    assert!(
        report.contains("readme_") && report.contains("\"FormFile\""),
        "{report}"
    );
    assert!(
        !report.contains("docstring_") && !report.contains("reference_"),
        "{report}"
    );
    std::fs::write(&readme, &corrected).expect("restore the call");
    assert!(
        check(&out).status.success(),
        "the corrected README call binds"
    );
    for (dir, case, says) in [
        (DIR, "composite-path-parameters", "error"),
        (DIR, "docstring-example-escapes", "error"),
        (DIR, "typeless-body-values", "missing for parameter"),
        (DIR, "binary-body-examples", "\"bytes\""),
        (multipart, "multipart-binary-required-part", "FormFile"),
    ] {
        let run = check(&root.join(dir).join(case).join("fern-expected"));
        let report = String::from_utf8_lossy(&run.stderr);
        assert_eq!(run.status.code(), Some(1), "{case}: {report}");
        assert!(report.contains(says), "{case}: {report}");
    }
    // Fern's README calls of the bytes part are checked, and fail, too.
    let run = check(
        &root
            .join(multipart)
            .join("multipart-binary-required-part/fern-expected"),
    );
    assert!(
        String::from_utf8_lossy(&run.stderr).contains("readme_"),
        "Fern's README calls are checked"
    );
    // A root without a generated package documents nothing to check.
    assert_eq!(check(&root.join(DIR)).status.code(), Some(2));

    let validator = root.join("docs/departures/evidence/invalid-example-values/validate.py");
    let line_in = |file: &Path, argument: &str| {
        let text = std::fs::read_to_string(file).ok()?;
        let number = text
            .lines()
            .position(|line| line.trim_start().starts_with(&format!("{argument}=")))?;
        Some(format!("{}:{}", file.display(), number + 1))
    };
    let validate = |source: &Path, pointer: &str, fern: &str, crozier: &str, argument: &str| {
        std::process::Command::new(&python)
            .arg(&validator)
            .arg(source)
            .arg(pointer)
            .arg(fern)
            .arg(crozier)
            .arg(argument)
            .env("PYTHONDONTWRITEBYTECODE", "1")
            .output()
            .expect("run the example validator")
    };
    let body = "/requestBody/content/application~1json/schema/properties";
    // `(dir, case, mode, file, pointer, argument, exit, crozier's verdict)`:
    // every value a ticket repairs or changes, at its docstring and its
    // `reference.md` call, against its own schema in the source document,
    // reached through `$ref`, `allOf` and `anyOf`/`oneOf` members. Exit 0 is
    // Fern's value (or its omission, `-`) rejected and crozier's accepted;
    // exit 1 is both accepted, where crozier changed the call but not the value.
    let watch = "/components/schemas/Watch/properties";
    let order = "/components/schemas/Order/properties";
    let cases: Vec<ValueCase> = vec![
        (DIR, "composed-enum-constraints", "literals", "src/fern/client.py", "/components/schemas/Parcel/properties/state".into(), "state", 0, "crozier state='stamped': accepted"),
        (DIR, "inline-enum-constraints", "literals", "src/fern/client.py", "/components/schemas/Passage/properties/window".into(), "window", 0, "crozier window='ebb': accepted"),
        (DIR, "inline-enum-constraints", "literals", "src/fern/client.py", format!("/paths/~1moorings/post{body}/tide"), "tide", 0, "crozier tide='ebb': accepted"),
        (DIR, "declared-date-examples", "python-enums", "src/fern/client.py", "/components/schemas/Voyage/properties/sailed_on".into(), "sailed_on", 1, "crozier sailed_on='2031-04-02': accepted"),
        (DIR, "declared-date-examples", "python-enums", "src/fern/client.py", "/components/schemas/Voyage/properties/checked_on".into(), "checked_on", 1, "crozier checked_on='2000-01-23': accepted"),
        // #935: the oneOf member declaring an example, a plain object and an allOf.
        (DIR, "union-example-member", "python-enums", "src/fern/watches/client.py", format!("{watch}/trigger"), "trigger", 1, "crozier trigger={'station': 'harbour-mouth', 'height_m': 2.5}: accepted"),
        (DIR, "union-example-member", "python-enums", "reference.md", format!("{watch}/trigger"), "trigger", 1, "crozier trigger={'station': 'harbour-mouth', 'height_m': 2.5}: accepted"),
        (DIR, "union-example-member", "python-enums", "src/fern/watches/client.py", format!("{watch}/alarm"), "alarm", 1, "crozier alarm={'id': 'alarm-7', 'surge_m': 1.2}: accepted"),
        (DIR, "union-example-member", "python-enums", "reference.md", format!("{watch}/alarm"), "alarm", 1, "crozier alarm={'id': 'alarm-7', 'surge_m': 1.2}: accepted"),
        // #933: each allOf of two `$ref`s, its later member's fields first.
        (DIR, "composed-reference-order", "python-enums", "src/fern/orders/client.py", format!("{order}/buyer"), "buyer", 1, "crozier buyer={'pier': 'pier', 'slip': 1, 'name': 'name', 'phone': 'phone'}: accepted"),
        (DIR, "composed-reference-order", "python-enums", "src/fern/orders/client.py", format!("{order}/charterer"), "charterer", 1, "crozier charterer={'pier': 'pier', 'slip': 1, 'name': 'name', 'phone': 'phone'}: accepted"),
        (DIR, "composed-reference-order", "python-enums", "src/fern/orders/client.py", format!("{order}/lessee"), "lessee", 1, "'deck': 'deck'}: accepted"),
        (DIR, "composed-reference-order", "python-enums", "reference.md", format!("{order}/lessee"), "lessee", 1, "'deck': 'deck'}: accepted"),
        (DIR, "composed-reference-order", "python-enums", "src/fern/orders/client.py", format!("{order}/terms"), "terms", 1, "crozier terms={'kind': 'kind', 'due_on': 'due_on'}: accepted"),
        // #947 and #945: the anyOf path parameter Fern omits, and the `$ref`
        // list and the maps Fern passes a string.
        (DIR, "composite-path-parameters", "python-enums", "src/fern/berths/client.py", "/paths/~1berths~1{berth}/get/parameters/0/schema".into(), "berth", 0, "crozier berth={'slip': 'slip'}: accepted"),
        (DIR, "composite-path-parameters", "python-enums", "reference.md", "/paths/~1berths~1{berth}/get/parameters/0/schema".into(), "berth", 0, "crozier berth={'slip': 'slip'}: accepted"),
        (DIR, "composite-path-parameters", "python-enums", "src/fern/berths/client.py", "/paths/~1hulls~1{hullIds}/get/parameters/0/schema".into(), "hull_ids", 0, "crozier hull_ids=['hullIds']: accepted"),
        (DIR, "composite-path-parameters", "python-enums", "reference.md", "/paths/~1hulls~1{hullIds}/get/parameters/0/schema".into(), "hull_ids", 0, "crozier hull_ids=['hullIds']: accepted"),
        (DIR, "composite-path-parameters", "python-enums", "src/fern/berths/client.py", "/paths/~1tides~1{marks}/get/parameters/0/schema".into(), "marks", 0, "crozier marks={'key': 'value'}: accepted"),
        (DIR, "composite-path-parameters", "python-enums", "src/fern/berths/client.py", "/paths/~1logs~1{stamps}/get/parameters/0/schema".into(), "stamps", 0, "crozier stamps={'key': '2024-01-15T09:30:00+00:00'}: accepted"),
        (DIR, "composite-path-parameters", "python-enums", "reference.md", "/paths/~1logs~1{stamps}/get/parameters/0/schema".into(), "stamps", 0, "crozier stamps={'key': '2024-01-15T09:30:00+00:00'}: accepted"),
        // #936: the required typeless property Fern omits.
        (DIR, "typeless-body-values", "python-enums", "src/fern/locker/client.py", format!("/paths/~1state/post{body}/data"), "data", 0, "crozier data={'key': 'value'}: accepted"),
        // #864: the docstring renders crozier's doubled escapes as the
        // declared string, and Fern's as a broken literal.
        (DIR, "docstring-example-escapes", "python-enums", "src/fern/client.py", format!("/paths/~1logbook/post{body}/entry"), "entry", 0, "crozier entry='Moored at dawn.\\nWind\\tNE 12 kn, \"steady\"': accepted"),
        // The required binary part: bytes, read as their octets' string.
        (multipart, "multipart-binary-required-part", "python-enums", "src/fern/uploads/client.py", "/paths/~1uploads/post/requestBody/content/multipart~1form-data/schema/properties/file".into(), "file", 1, "crozier file='file': accepted"),
    ];
    for (dir, case, mode, file, pointer, argument, code, says) in &cases {
        let crozier = temp.path().join(format!("{case}-{mode}")).join(file);
        // The literals tree is the base laid under its overlay, built for the run.
        let literals = (*mode == "literals").then(|| literals_tree_in(dir, case).0);
        let fern = literals
            .as_ref()
            .map_or_else(
                || root.join(dir).join(case).join("fern-expected"),
                |tree| tree.path().to_path_buf(),
            )
            .join(file);
        let crozier_place = line_in(&crozier, argument)
            .unwrap_or_else(|| panic!("{} passes no {argument}=", crozier.display()));
        let fern_place = line_in(&fern, argument).unwrap_or_else(|| "-".to_string());
        let run = validate(
            &root.join(dir).join(case).join("openapi.yml"),
            pointer,
            &fern_place,
            &crozier_place,
            argument,
        );
        let stdout = String::from_utf8_lossy(&run.stdout);
        assert_eq!(
            run.status.code(),
            Some(*code),
            "{case} {file} {argument}: {stdout}{}",
            String::from_utf8_lossy(&run.stderr)
        );
        assert!(stdout.contains(says), "{case} {file} {argument}: {stdout}");
    }
    // #987: each bytes body value, read as the string of its octets, against the
    // binary string schema of its own operation, at the docstring and
    // `reference.md` call that passes it; Fern's str is the same text.
    let wildcard = "/requestBody/content/*~1*/schema";
    for (file, fern_needle, crozier_needle, path, says) in [
        (
            "src/fern/blobs/client.py",
            "request='note",
            "request=b'note",
            "~1blobs~1{blob_id}~1notes",
            "crozier request='note \"quoted\" body': accepted",
        ),
        (
            "reference.md",
            "request=\"note",
            "request=b\"note",
            "~1blobs~1{blob_id}~1notes",
            "crozier request='note \"quoted\" body': accepted",
        ),
        (
            "reference.md",
            "request=\"caf",
            "request=b\"caf",
            "~1blobs~1{blob_id}~1receipts",
            "crozier request='caf\u{c3}\u{a9} receipt': accepted",
        ),
        (
            "reference.md",
            "request=\"string",
            "request=b\"string",
            "~1blobs",
            "crozier request='string': accepted",
        ),
    ] {
        let at = |tree: &Path, needle: &str| {
            let text = std::fs::read_to_string(tree.join(file)).expect("the writer's file");
            let number = text
                .lines()
                .position(|line| line.trim_start().starts_with(needle))
                .unwrap_or_else(|| panic!("{file} passes no {needle}"));
            format!("{}:{}", tree.join(file).display(), number + 1)
        };
        let run = validate(
            &root.join(DIR).join("binary-body-examples/openapi.yml"),
            &format!("/paths/{path}/post{wildcard}"),
            &at(
                &root.join(DIR).join("binary-body-examples/fern-expected"),
                fern_needle,
            ),
            &at(
                &temp.path().join("binary-body-examples-python-enums"),
                crozier_needle,
            ),
            "request",
        );
        let stdout = String::from_utf8_lossy(&run.stdout);
        assert_eq!(
            run.status.code(),
            Some(1),
            "{file} {crozier_needle}: {stdout}{}",
            String::from_utf8_lossy(&run.stderr)
        );
        assert!(stdout.contains(says), "{file} {crozier_needle}: {stdout}");
    }

    // The composite reading rejects a value of the wrong member: a trigger is
    // no alarm (neither oneOf member admits it), and a buyer, lacking the
    // inline member's `deck`, is no lessee.
    for (case, file, pointer, argument, says) in [
        (
            "union-example-member",
            "src/fern/watches/client.py",
            format!("{watch}/alarm"),
            "trigger",
            "is not valid under any of the given schemas",
        ),
        (
            "composed-reference-order",
            "src/fern/orders/client.py",
            format!("{order}/lessee"),
            "buyer",
            "'deck' is a required property",
        ),
    ] {
        let place = line_in(
            &temp.path().join(format!("{case}-python-enums")).join(file),
            argument,
        )
        .expect("the value's line");
        let run = validate(
            &root.join(DIR).join(case).join("openapi.yml"),
            &pointer,
            &place,
            &place,
            argument,
        );
        let stdout = String::from_utf8_lossy(&run.stdout);
        assert_eq!(run.status.code(), Some(1), "{case} {argument}: {stdout}");
        assert!(
            stdout.contains(&format!("crozier {argument}=")) && stdout.contains(says),
            "{case} {argument}: {stdout}"
        );
    }

    // The validator over authored lines: a `datetime.datetime.fromisoformat`
    // value is read in its RFC 3339 `T` form, across the lines its call spans;
    // any other call (a second argument, a keyword, a non-string argument,
    // another function) is no literal and exits 2, and recovers once corrected.
    let work = tempfile::tempdir().expect("validator inputs");
    let document = work.path().join("openapi.json");
    std::fs::write(
        &document,
        serde_json::json!({"openapi": "3.1.0", "info": {"title": "t", "version": "1"}, "paths": {},
            "components": {"schemas": {"At": {"type": "string", "format": "date-time"}}}})
        .to_string(),
    )
    .expect("write the document");
    let lines = |name: &str, text: &str| {
        let path = work.path().join(name);
        std::fs::write(&path, text).expect("write a client line");
        format!("{}:1", path.display())
    };
    let fern = lines(
        "fern.py",
        "    at=datetime.datetime.fromisoformat(\"2024-01-15 09:30\"),\n",
    );
    let crozier = lines(
        "crozier.py",
        "    at=datetime.datetime.fromisoformat(\n        \"2024-01-15 09:30:00+00:00\",\n    ),\n",
    );
    let validate = |left: &str, right: &str| {
        std::process::Command::new(&python)
            .arg(&validator)
            .arg(&document)
            .arg("/components/schemas/At")
            .arg(left)
            .arg(right)
            .arg("at")
            .env("PYTHONDONTWRITEBYTECODE", "1")
            .output()
            .expect("run the example validator")
    };
    let run = validate(&fern, &crozier);
    let stdout = String::from_utf8_lossy(&run.stdout);
    assert_eq!(
        run.status.code(),
        Some(0),
        "{stdout}{}",
        String::from_utf8_lossy(&run.stderr)
    );
    assert!(
        stdout.contains("crozier at='2024-01-15T09:30:00+00:00': accepted"),
        "{stdout}"
    );
    assert!(
        stdout.contains("fern at='2024-01-15T09:30': rejected"),
        "{stdout}"
    );
    for (name, text) in [
        (
            "two.py",
            "    at=datetime.datetime.fromisoformat(\"2024-01-15 09:30:00+00:00\", 1),\n",
        ),
        (
            "keyword.py",
            "    at=datetime.date.fromisoformat(date_string=\"2024-01-15\"),\n",
        ),
        ("name.py", "    at=datetime.date.fromisoformat(stamp),\n"),
        (
            "other.py",
            "    at=calendar.fromisoformat(\"2024-01-15\"),\n",
        ),
    ] {
        let refused = lines(name, text);
        let run = validate(&fern, &refused);
        let stderr = String::from_utf8_lossy(&run.stderr);
        assert_eq!(run.status.code(), Some(2), "{name}: {stderr}");
        assert!(
            stderr.contains("passes at= no literal value"),
            "{name}: {stderr}"
        );
        let corrected = lines(
            name,
            "    at=datetime.datetime.fromisoformat(\"2024-01-15 09:30:00+00:00\"),\n",
        );
        assert_eq!(
            validate(&fern, &corrected).status.code(),
            Some(0),
            "{name} corrected"
        );
    }

    // The verdicts and refusals are UTF-8 whatever the platform's code page:
    // a piped stream takes the locale's on Windows (cp1252), forced here,
    // which would rewrite a non-ASCII value the caller reads back.
    let short = work.path().join("short.json");
    std::fs::write(
        &short,
        serde_json::json!({"openapi": "3.1.0", "info": {"title": "t", "version": "1"}, "paths": {},
            "components": {"schemas": {"Word": {"type": "string", "maxLength": 4}}}})
        .to_string(),
    )
    .expect("write the document");
    let legacy = |left: &str, right: &str| {
        let run = std::process::Command::new(&python)
            .arg(&validator)
            .arg(&short)
            .arg("/components/schemas/Word")
            .arg(left)
            .arg(right)
            .arg("word")
            .env("PYTHONDONTWRITEBYTECODE", "1")
            .env("PYTHONIOENCODING", "cp1252")
            .output()
            .expect("run the example validator");
        let stdout = String::from_utf8(run.stdout).expect("the verdicts are UTF-8");
        let stderr = String::from_utf8(run.stderr).expect("the refusal is UTF-8");
        (run.status.code(), stdout, stderr)
    };
    let long = lines("long.py", "    word=\"caf\u{e9}s\",\n");
    let fits = lines("fits.py", "    word=b\"caf\\xc3\\xa9\",\n");
    let (status, stdout, stderr) = legacy(&long, &fits);
    assert_eq!(status, Some(1), "{stdout}{stderr}");
    assert!(
        stdout.contains("fern word='caf\u{e9}s': rejected")
            && stdout.contains("crozier word='caf\u{c3}\u{a9}': rejected"),
        "{stdout}"
    );
    let gone = work.path().join("caf\u{e9}-gone.py");
    let (status, stdout, stderr) = legacy(&long, &format!("{}:1", gone.display()));
    assert_eq!(status, Some(2), "{stdout}{stderr}");
    assert!(stderr.contains("caf\u{e9}-gone.py"), "{stderr}");

    // A model constructor is read as the object of its keywords, a value
    // nested in it the same way; a constructor taking a positional argument is
    // no literal. A docstring line is read as the docstring renders it: a
    // non-raw one's escapes applied, a raw one's kept.
    let schema = |name: &str, value: serde_json::Value| (name.to_string(), value);
    let composite = work.path().join("composite.json");
    std::fs::write(
        &composite,
        serde_json::json!({"openapi": "3.1.0", "info": {"title": "t", "version": "1"}, "paths": {},
        "components": {"schemas": serde_json::Map::from_iter([
            schema("Slot", serde_json::json!({"type": "object", "required": ["at", "tags"],
                "properties": {"at": {"type": "string", "format": "date-time"},
                    "tags": {"type": "array", "items": {"type": "string"}, "minItems": 1}}})),
            schema("Either", serde_json::json!({"oneOf": [{"$ref": "#/components/schemas/Slot"},
                {"type": "string", "pattern": "^a\\nb$"}]})),
        ])}})
        .to_string(),
    )
    .expect("write the document");
    let check_at = |pointer: &str, left: &str, right: &str, argument: &str| {
        std::process::Command::new(&python)
            .arg(&validator)
            .arg(&composite)
            .arg(pointer)
            .arg(left)
            .arg(right)
            .arg(argument)
            .env("PYTHONDONTWRITEBYTECODE", "1")
            .output()
            .expect("run the example validator")
    };
    let slot = lines(
        "slot.py",
        "    slot=Slot(at=datetime.datetime.fromisoformat(\"2024-01-15 09:30:00+00:00\"), tags=[\"x\"]),\n",
    );
    let empty = lines("empty.py", "    slot=Slot(at=datetime.datetime.fromisoformat(\"2024-01-15 09:30:00+00:00\"), tags=[]),\n");
    let run = check_at("/components/schemas/Either", &empty, &slot, "slot");
    let stdout = String::from_utf8_lossy(&run.stdout);
    assert_eq!(
        run.status.code(),
        Some(0),
        "{stdout}{}",
        String::from_utf8_lossy(&run.stderr)
    );
    assert!(
        stdout
            .contains("crozier slot={'at': '2024-01-15T09:30:00+00:00', 'tags': ['x']}: accepted"),
        "{stdout}"
    );
    assert!(
        stdout.contains("fern slot={'at': '2024-01-15T09:30:00+00:00', 'tags': []}: rejected"),
        "{stdout}"
    );
    // Fern's omission is no value; crozier's omission is an input it cannot read.
    assert_eq!(
        check_at("/components/schemas/Either", "-", &slot, "slot")
            .status
            .code(),
        Some(0)
    );
    assert_eq!(
        check_at("/components/schemas/Either", &slot, "-", "slot")
            .status
            .code(),
        Some(2)
    );
    let positional = lines("positional.py", "    slot=Slot(\"x\", tags=[\"x\"]),\n");
    let run = check_at("/components/schemas/Either", &empty, &positional, "slot");
    assert_eq!(
        run.status.code(),
        Some(2),
        "{}",
        String::from_utf8_lossy(&run.stderr)
    );
    assert!(String::from_utf8_lossy(&run.stderr).contains("passes slot= no literal value"));
    let docstring = |name: &str, prefix: &str, value: &str| {
        let path = work.path().join(name);
        std::fs::write(&path, format!("def f():\n    {prefix}\"\"\"\n    f(\n        either={value},\n    )\n    \"\"\"\n")).expect("write a docstring");
        format!("{}:4", path.display())
    };
    // `a\\nb` in a non-raw docstring renders `a\nb`, the string the pattern
    // admits; in a raw one it stays `a\\nb`, which it does not; `a\nb` in a
    // non-raw one renders a newline that breaks the literal.
    let doubled = docstring("doubled.py", "", "\"a\\\\nb\"");
    let raw = docstring("raw.py", "r", "\"a\\\\nb\"");
    let single = docstring("single.py", "", "\"a\\nb\"");
    let run = check_at("/components/schemas/Either", &single, &doubled, "either");
    let stdout = String::from_utf8_lossy(&run.stdout);
    assert_eq!(
        run.status.code(),
        Some(0),
        "{stdout}{}",
        String::from_utf8_lossy(&run.stderr)
    );
    assert!(
        stdout.contains("crozier either='a\\nb': accepted"),
        "{stdout}"
    );
    assert!(
        stdout.contains("its docstring renders it as no Python literal"),
        "{stdout}"
    );
    let run = check_at("/components/schemas/Either", &raw, &doubled, "either");
    let stdout = String::from_utf8_lossy(&run.stdout);
    assert_eq!(
        run.status.code(),
        Some(0),
        "{stdout}{}",
        String::from_utf8_lossy(&run.stderr)
    );
    assert!(
        stdout.contains("fern either='a\\\\nb': rejected"),
        "{stdout}"
    );
}
// llmlint: ignore-end[expensive_tests_stay_behind_their_own_edge]

// llmlint: ignore-block[expensive_tests_stay_behind_their_own_edge] This journey generates one small SDK and compares it whole, on the crozier-e2e edge every other golden comparison shares; splitting that edge is the drafted follow-up "Give crozier-e2e's generator-replay journeys an Nx edge narrower than e2eReads".
/// The `binary-body-example` departure explains only a bytes literal of the
/// declared text: written as other bytes, the worked call fails the comparison
/// of the real generated tree.
#[test]
fn the_binary_body_departure_explains_only_the_declared_text_as_bytes() {
    let case = "binary-body-examples";
    let temp = tempfile::tempdir().expect("output tempdir");
    let out = temp.path().join("sdk");
    generate_in(DIR, case, "python-enums", &out);
    let client = out.join("src/fern/blobs/client.py");
    let written = std::fs::read_to_string(&client).expect("the blobs client");
    assert!(written.contains("request=b\"string\","), "{written}");
    std::fs::write(
        &client,
        written.replacen("request=b\"string\",", "request=b\"strung\",", 1),
    )
    .expect("tamper");
    let failures = tampered_enum_failures_in(DIR, case, &out);
    assert!(
        failures
            .iter()
            .any(|failure| failure.contains("blobs/client.py")),
        "other bytes than the declared text must fail the comparison: {failures:?}"
    );
}
// llmlint: ignore-end[expensive_tests_stay_behind_their_own_edge]

sdk_env_full_schema!("worked_examples.rs";
    documentation_maps_spread_every_pair,
    readme_list_map_items_spread_as_the_reference_does,
    fenced_docstrings_leave_blank_lines_empty_unless_a_line_continues,
    field_description_literals_escape_their_tabs,
    kept_description_blank_lines_follow_the_body_schema,
    restated_and_typeless_fields_use_their_own_descriptions,
    docstring_examples_keep_their_string_escapes,
    narrowed_enum_examples_take_a_member_the_constraints_admit,
    declared_dates_are_the_worked_values,
    reference_compositions_list_the_later_member_first,
    union_examples_take_the_member_declaring_one,
    unexampled_operations_omit_their_optional_bodies,
    optional_enum_query_arrays_are_left_out_of_worked_calls,
    reference_lists_the_flattened_body_after_the_queries,
    typeless_body_values_keep_required_arguments,
    datetime_or_constant_unions_are_worked_from_the_constant,
    declared_examples_construct_the_alternative_they_satisfy,
    a_none_tagged_variant_is_constructed_by_its_class_name,
    required_selector_properties_stay_arguments,
    inline_member_required_overrides_stay_required_arguments,
    nested_bounded_lists_are_padded_to_their_own_length,
    multipart_datetime_parts_keep_their_declared_instant,
    urlencoded_form_reference_rows_name_the_methods_arguments,
    undeclared_mapping_targets_keep_their_members_fields,
    nullable_tagged_members_keep_the_wrapper_on_a_flat_wire,
    length_bounded_datetime_queries_spell_their_utc_offset,
    composite_path_parameters_keep_valid_worked_values,
    binary_body_examples_are_bytes_in_every_writer,
    worked_call_arguments_count_their_comma_in_the_width,
    the_binary_body_departure_explains_only_the_declared_text_as_bytes,
);
