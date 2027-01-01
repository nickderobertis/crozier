# `unsatisfied-body-example-arguments`

Fern's worked call passes a request body's required fields and nothing else.
Where the body's schema demands more than its required properties, that call
sends a body the API's own schema rejects.

## Measurement

On 2026-12-01 every worked call of the registered goldens was sent from the
generated SDK to a Prism 5.14.2 mock of the golden's document with request
validation on; the pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) writes the
same calls. These were rejected for the shapes this departure covers:

| Golden | Call | Prism's verdict |
| --- | --- | --- |
| cradl | `patch_agents_agent_id(agent_id=…)` | body must NOT have fewer than 1 properties |
| zoonk | `account.update_current_user()` | body must NOT have fewer than 1 properties |
| webflow-v2 | `custom_fonts.update(…)` | body sent with no property, `minProperties: 1` |
| fergus | `users.patch_users_user_id(user_id=…)` | body must NOT have fewer than 1 properties |
| langchain-agent-server | `cancel_runs_post()` | `{}` matches no `oneOf` alternative of `RunsCancel` (`status`, or `thread_id` and `run_ids`) |
| peopledatalabs | `person_search()` | `{}` matches no `oneOf` alternative (`query`, or `sql`) |
| pushboy | `notifications.send_or_schedule_a_notification_to_one_user(…)` | body must have required property `title` (an `anyOf` of `title`, `body` or `silent`) |
| zulip (and its two jentic copies) | `reminders.create_message_reminder()` | Body parameter is required |
| seldon-wrapper | `internal.aggregate2()` | Body parameter is required |
| laposta | `lijst_wijzigen(list_id=…)` | Body parameter is required |
| mnahkies e2e | `post_media_types_x_www_form_urlencoded()` | Body parameter is required |
| malach-it boruta | `identity_consent.record_user_consent(…)` | Body parameter is required |
| get-a-room | `rooms.send_room_message(room_id=…, request={"key": "value"})` | additional property `key`; `text` or `attachment_ids` required |
| ecommerce-ai-skills-runtime | two run-creating calls passing `request={"key": "value"}` | additional property `key`; `workflow` and an `anyOf` arm required |
| zulip (and its two jentic copies) | `navigation_views.edit_navigation_view(fragment=…, request={"key": "value"})` | `is_pinned` or `name` required |

An SDK sends no body for a form none of whose fields is passed, so a
required form of optional fields is refused before its schema is read.

## crozier

crozier's call also passes the fields the schema demands, each written as
that field's own worked value: the first alternative whose required names are
all declared, where the call meets none; then the first other fields, in the
signature's order, until `minProperties` is met; then the first field of a
required form that would otherwise be empty. Where Fern types the body
free-form and passes its `{"key": "value"}` placeholder, crozier passes an
object of the body's required properties and its first alternative's instead,
each valued by its own example where the property's keywords accept it, else
by the value its shape builds. A body property Fern types free-form the same
way passes the object its own schema demands (VTEX's mapper registration
`properties`, an object requiring `allowsRemap` that it declares only under
`items`, passes `{"allowsRemap": "allowsRemap"}`: a name declared nowhere is
valued by itself, which nothing constrains); a property no object satisfies
keeps the placeholder, recorded unsatisfiable in the invalid-example
inventory. A required body Fern types `Optional[Any]` (braintrust's proxy
endpoints declare `{nullable: true}`), whose call Fern leaves bare so the SDK
sends no body, passes Fern's own free-form placeholder as `request`. A body
whose `if` requires a name the call does not pass is held to its `else`, so
the call also passes the `else`'s required names: Fergus's `post_jobs` body is
`if: {required: [isDraft]}`, `else: CreateNonDraftJob`, and its call adds
`description`, `customer_id` and `site_id`. A deprecated field and a form's
file part are never added. `BodyDemands` in `src/example_values.rs` reads the
schema; the rule of the same id in `src/departures.rs` recognises only a call
whose every added argument is a property of a source body that demands one.

`a_body_schema_demanding_more_than_its_required_fields_gets_them_passed` in
`crates/crozier-e2e/tests/e2e/gap_ledger_examples.rs` drives each shape
beside a control body with a required property, whose call is unchanged;
`a_free_form_body_whose_alternatives_require_properties_passes_one` drives
the free-form placeholder beside a free-form body demanding nothing, and
`a_free_form_property_whose_schema_requires_names_passes_them` the free-form
property beside a free-form sibling demanding nothing, and
`a_required_untyped_nullable_body_is_passed_its_placeholder` the required
`Optional[Any]` body beside an optional one, whose call stays bare, and
`a_body_whose_else_applies_passes_its_required_names` the conditional body
beside one whose `if` the call meets.

## Objects nested in a body

The same measurement rejected these calls for an object a body field
constructs, whose schema demands more than its required properties. The
certified pair constructs the model with its required fields alone, or with
every field its declared example sets:

| Golden | Call | Prism's verdict |
| --- | --- | --- |
| APIs.guru 9031af6a (9 calls) | `accounts.delete_account(identification=DeleteAccountRequestIdentification())` and the `track` and `events` calls | `identification` must NOT have fewer than 1 properties |
| craftgo d6e4a55a | `customers.create_customer(contact=Contact(), …)` | `contact` must have required property `email` (an `anyOf` of `email` or `phone`) |
| free5gc-namf-communication | `non_ue_n2info_subscribe(global_ran_node_list=[GlobalRanNodeId(n3iwf_id=…, g_nb_id=…, nge_nb_id=…)], …)` | the item matches all three alternatives of `GlobalRanNodeId`'s `oneOf` |
| free5gc-pdu-session (5 calls) | `update_sm_context(ue_location=UserLocation(…GlobalRanNodeId(…)))` and its siblings | the same `oneOf` |

`GlobalRanNodeId` declares `plmnId` with the three ids beside `oneOf:
[{required: [n3IwfId]}, {required: [gNbId]}, {required: [ngeNbId]}]`, and the
document's declared example sets every id, so the value satisfies all three.

crozier's constructor passes the fields the object's schema demands, chosen
as a body's are, and where the fields it passes satisfy several alternatives
of a `oneOf` of required-only alternatives it keeps the first satisfied one's
and leaves out each field only a later one requires (`BodyDemands::surplus`):
free5gc's item passes `plmn_id` and `n3iwf_id`, which match only the first
alternative. A required field is never left out. `ObjectType::demands` carries
the schema's demands into `demanded_model_fields` in `src/emit.rs`, which both
the schema-built and the example-built constructor read. The rule recognises
the constructor whose arguments are Fern's, by keyword and in order, less a
field some later `oneOf` alternative requires or plus a property of an object
schema that demands one, and the import statement that gains the type an added
argument constructs (`TrackJourneyEventRequestIdentificationAccount`, which the
formatter wraps onto lines of its own) or loses the one only a left-out
argument did (free5gc's `GNbId`).

The tests in `crates/crozier-e2e/tests/e2e/gap_ledger_golden_values.rs`
drive each nested shape, and
`nested_demanded_arguments_are_claimed_and_only_those` in
`src/departures.rs` holds the rule to them.

## A `oneOf` of open objects

rd-alliance's metadata catalog (c5da87bb) types the `rel` and `invrel` patch
bodies as lists whose items are a `oneOf` of two objects that require nothing
and allow other properties: the first declares `value` as a list of
`^msc:(m|g)\d+$` strings, the second as one such string. The certified pair
writes `request=[PatchRelationItemZero()]`, whose `{}` satisfies both, and
Prism refused it (`request.body.0 must match exactly one schema in oneOf`).

crozier's item passes the first property every other alternative declares
with another `type` (`separating_property` in `src/example_values.rs`),
built to the first alternative's keywords: `PatchRelationItemZero(value=["msc:g0"])`
matches the first alternative and not the second, whose `value` must be a
string. Where no such property exists, or the alternatives are an `anyOf`
(which `{}` satisfies), Fern's empty item stays.
`a_one_of_of_open_objects_passes_the_field_only_the_first_accepts` in
`crates/crozier-e2e/tests/e2e/gap_ledger_golden_values.rs` drives both.

## A body typed free-form for a boolean property (#1092)

`docs/fern-measurements/naming-acceptance/boolean-component-schemas` declares
`Message`, which requires `text` beside a property whose schema is the bare
boolean `true`. Both SDKs type the body unknown, a body Fern types free-form
that requires properties, and the certified pair (Fern CLI 5.216.0 /
fern-python-sdk 5.42.0) writes `request={"key": "value"}`. The whole-request
validator rejects every call (`'text' is a required property`).

crozier's normalizer keeps the object it reads as unknown
(`normalize_boolean_property_objects` in `src/openapi.rs`), so the body's
demanded object is built from its declared required properties:
`request={"text": "string"}`, which the validator accepts in all five calls.
The departure's trigger already reads this shape. The journey
`an_object_typed_unknown_for_a_boolean_property_passes_its_required_properties`
in `crates/crozier-e2e/tests/e2e/worked_call_validity.rs` holds it through
`crozier compare`, and its `sdk_env_` twin validates every documented call.

## Unions the pair's value fails as a whole (#1079, #1089)

Four shapes, measured against the certified pair's trees (Fern CLI 5.216.0 /
fern-python-sdk 5.42.0) in both enum modes with
`tests/support/worked_calls_validate.py`. The validator rejects
the pair's value in every call of each operation and accepts every call
crozier writes.

| Document | Pair | Validator on the pair's value | crozier |
| --- | --- | --- | --- |
| `crates/crozier-e2e/tests/e2e/gap_ledger_unions_redaction.yml` (#1089) | `RuleRedactionConfigZero()` | `'redaction_type' is a required property` | `RuleRedactionConfigZero(redaction_type=RuleRedactionConfigZeroRedactionType.MASK)` |
| `docs/fern-measurements/type-lowering/union-branch-flattening` (#1089) | `create_ramp(amount="amount")` | `{'amount': 'amount'} is not valid under any of the given schemas` | the same call also passing `direction` and `source` |
| `docs/fern-measurements/handed-off/remeasure/nullable-union-and-unknown-body` (#1089) | `dispatch(request={"key": "value"})` | `is valid under each of {'$ref': '#/components/schemas/Notice'}, {'$ref': '#/components/schemas/Parcel'}` | `dispatch(request={"kind": "parcel"})` |
| `docs/fern-measurements/handed-off/snippet-rendering/request-example-union-variant-fields` (and its `unusable-list/`, #1079) | an alert passing `operator` and `levels` | the alert is valid under both of `VentAlert`'s branches | the alert passing `operator` alone |

- **A property the parent requires.** `rule-redaction-config` requires
  `redaction_type` beside a `oneOf` of inline branches that each narrow it.
  The branch's model declares it as optional, so the worked value passes it
  (`parent_required` in `src/ir.rs`). The model and its signature are the
  pair's.
- **A branch requiring through `allOf`.** `BodyDemands` reads a branch's
  required names through its `allOf`, so `RampRequest`, one of whose three
  branches requires only that way, demands its first branch.
- **A tag for an unknown body.** Where the body is a discriminated `oneOf` of
  members that require nothing, `{"key": "value"}` satisfies them all.
  `tagged_object` in `src/ir.rs` passes the first member's tag, only where
  exactly one member accepts it.
- **A declared value two branches accept.** The author's example is kept, less
  the first property without which exactly one alternative accepts it
  (`exclusive_declared_value` in `src/ir.rs`). A value the union accepts, or
  rejects for another reason, is untouched.

The journeys in `crates/crozier-e2e/tests/e2e/worked_call_validity.rs` named
`a_property_a_unions_parent_requires_is_passed_to_its_branchs_model`,
`a_body_whose_branches_require_more_passes_the_first_branchs_properties`,
`an_unknown_body_several_tagged_members_accept_passes_the_first_members_tag` and
`a_declared_union_example_two_alternatives_accept_leaves_out_what_separates_them`
hold each through `crozier compare`, beside an unrelated difference that still
mismatches. Their `sdk_env_` twins validate every documented call.

## Alternatives inside an `allOf`, and the imports the arguments need

UCLA Library's harvester API (sha256 prefix `9c9e2fdb`) composes `Institution` from an
object and an `anyOf` of three alternatives requiring `email`, `phone` or `webContact`.
The stored tree (the certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0) works
`Institution(name="name", description="description", location="location",
website="website")`, which validation against the component refuses for holding none of
the three; with `email` it is valid. The rule takes the names such an alternative
demands for that model's constructor only.

Two more trees show the same defect with an import the rule did not read. PandaDoc's
`create_content_library_item_from_upload()` (`c5c97a55`) sends no form for a required
form body, and the `data` crozier passes needs an import `ruff` wraps in parentheses.
listmonk's analytics deletion (`b9bacc15`) requires a form whose one field is
`before_date`, a date: the stored tree's call sends no field, and crozier's needs
`import datetime`. Each import is accepted only where nothing but an added argument uses
it.

The journeys `comparison_rules::a_property_one_arm_demands_is_passed_to_its_own_model`,
`comparison_rules::an_added_arguments_import_is_explained_over_several_lines` and
`comparison_rules::an_added_dates_import_is_explained` hold the rule, each with a near
miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds these
gaps as `output:c5c97a55b982/unsatisfied-body-wrapped-import-unrecognised`,
`output:9c9e2fdbd572/nested-anyof-arm-argument` and
`output:b9bacc15711f/added-argument-datetime-import`.
