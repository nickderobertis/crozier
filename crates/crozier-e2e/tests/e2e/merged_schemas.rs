//! How a component built with `allOf` gets its fields, as the certified pair
//! (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) writes it for the shapes the
//! downloaded specs showed: which parent supplies a property, what a restated
//! property becomes, and which descriptions carry over. Every cause sits in one
//! document written for them, `merged_schemas.yml`, whose comments name the
//! schemas each cause owns; a test names the causes it holds by their
//! `docs/byte-match-ledger-measurements/causes.tsv` names. The document
//! compares clean with the pair's own tree in both enum modes.

use std::path::{Path, PathBuf};

use super::crozier;

const TRAIL_OFFICE: &str = include_str!("merged_schemas.yml");

/// Generate `spec` in `mode` into `dir/out-{mode}`, asserting success.
fn generate(dir: &Path, spec: &str, mode: &str) -> PathBuf {
    std::fs::write(dir.join("openapi.yml"), spec).expect("write spec");
    let out = dir.join(format!("out-{mode}"));
    crozier()
        .current_dir(dir)
        .args(["generate", "python", "--spec", "openapi.yml", "--output"])
        .arg(&out)
        .args(["--package-name", "fern", "--enum-type", mode, "--no-config"])
        .assert()
        .success();
    out
}

/// Generate the document in both enum modes, handing each package to `check`.
fn in_both_modes(check: impl Fn(&Path)) {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        check(&generate(dir.path(), TRAIL_OFFICE, mode).join("src/fern"));
    }
}

fn read(package: &Path, rel: &str) -> String {
    std::fs::read_to_string(package.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

/// The body of the first `class {name}(` in `types/{module}.py`: its docstring
/// and fields, up to the pydantic configuration every model ends with.
fn model(package: &Path, module: &str, name: &str) -> String {
    let source = read(package, &format!("types/{module}.py"));
    let start = source
        .find(&format!("class {name}("))
        .unwrap_or_else(|| panic!("no class {name}:\n{source}"));
    let class = &source[start..];
    let end = class
        .find("    if IS_PYDANTIC_V2:")
        .unwrap_or_else(|| panic!("{name} has no configuration:\n{class}"));
    class[..end].trim_end().to_owned()
}

/// `allof-union-branch-parent-lent-without-override` (a known Fern bug crozier
/// matches): `RouteSlice` loses the `id` and `name` its union's branches extend
/// `RouteBase` for. `allof-union-superseded-branch-property-types`: both
/// branches declare `metrics`, so the last one's is the field, while the first
/// one's nested type is still written.
#[test]
fn a_union_parent_lends_its_branches_last_declarations_and_not_their_bases() {
    in_both_modes(|package| {
        assert_eq!(
            model(package, "route_slice", "RouteSlice"),
            "class RouteSlice(UniversalBaseModel):
    metrics: typing.Optional[RouteSliceMetrics] = None
    surface: typing.Optional[str] = None
    active: typing.Optional[bool] = None"
        );
        assert_eq!(
            model(package, "route_slice_metrics", "RouteSliceMetrics"),
            "class RouteSliceMetrics(UniversalBaseModel):
    climb: typing.Optional[int] = None"
        );
        assert_eq!(
            model(
                package,
                "route_slice_metrics_legs_item",
                "RouteSliceMetricsLegsItem"
            ),
            "class RouteSliceMetricsLegsItem(UniversalBaseModel):
    km: typing.Optional[float] = None"
        );
    });
}

/// Two known Fern bugs crozier matches: an inline `allOf` member with a mapped
/// discriminator lends nothing, whether it holds a `oneOf`
/// (`allof-inline-typed-mapped-oneof-lends-nothing`) or its own properties
/// (`allof-inline-mapped-base-lends-nothing`).
#[test]
fn an_inline_member_with_a_mapped_discriminator_lends_nothing() {
    in_both_modes(|package| {
        assert_eq!(
            model(package, "login", "Login"),
            "class Login(UniversalBaseModel):\n    session: typing.Optional[str] = None"
        );
        assert_eq!(
            model(package, "survey", "Survey"),
            "class Survey(RouteBase):"
        );
    });
}

/// A referenced union parent lends every branch's properties:
/// `allof-ref-union-unmapped-discriminator` (the discriminator maps nothing, so
/// the tag stays a field, required as the union says, and the union's own
/// `remark` is not lent), `parent-with-properties-and-union-lends-branches`
/// (`PlanFields` lends its branches and not its own `title`) and
/// `allof-ref-anyof-lends-inline-object-branch` (the object branch lends, the
/// string one has nothing to).
#[test]
fn a_referenced_union_parent_lends_its_branches() {
    in_both_modes(|package| {
        assert_eq!(
            model(package, "run_reply", "RunReply"),
            "class RunReply(UniversalBaseModel):
    kind: str
    rate: typing.Optional[int] = None
    arrivals: typing.Optional[int] = None
    id: typing.Optional[str] = None"
        );
        let plan = model(package, "plan", "Plan");
        for (field, count) in [("plan_ref:", 1), ("group_ref:", 1), ("title", 0)] {
            assert_eq!(plan.matches(field).count(), count, "{field}\n{plan}");
        }
        assert!(plan.ends_with("\n    key: str"), "{plan}");
        assert_eq!(
            model(package, "relation", "Relation"),
            "class Relation(UniversalBaseModel):
    state: typing.Optional[str] = None
    summary: typing.Optional[str] = None
    link: typing.Optional[str] = None"
        );
    });
}

/// `mapped-union-variant-duplicate-inherited-field`: a variant that restates a
/// property of its base, one level up or two, declares it once, as the nearest
/// declaration has it.
#[test]
fn a_mapped_variant_declares_a_restated_inherited_field_once() {
    in_both_modes(|package| {
        let person = model(package, "notice", "Notice_Person");
        assert!(
            person.ends_with(
                "    done: typing.Optional[bool] = None
    email: typing.Optional[str] = None
    sent: typing.Optional[str] = None"
            ),
            "{person}"
        );
        let crowd = model(package, "notice", "Notice_Crowd");
        assert!(
            crowd.ends_with(
                "    done: typing.Optional[int] = None
    size: typing.Optional[int] = None
    sent: typing.Optional[str] = None"
            ),
            "{crowd}"
        );
    });
}

/// `allof-union-branch-untyped-enum-retypes-own-property`: a branch's
/// `mirror: {enum: [true]}` leaves the schema's own boolean a boolean.
#[test]
fn an_untyped_enum_in_a_union_branch_keeps_the_propertys_own_type() {
    in_both_modes(|package| {
        let client = read(package, "client.py");
        assert_eq!(
            client
                .matches(
                    "        url: typing.Optional[str] = OMIT,
        mirror: typing.Optional[bool] = OMIT,"
                )
                .count(),
            2,
            "sync and async:\n{client}"
        );
    });
}

/// `overlapping-parents-own-conflict-first`: the parent the schema's own
/// property conflicts with is inlined ahead of the one that only overlaps it.
/// `cyclic-parent-inlined-ancestor-order`: parents inlined to break a cycle
/// give their fields nearest first.
#[test]
fn inlined_parents_order_their_fields_as_the_pair_does() {
    in_both_modes(|package| {
        assert_eq!(
            model(package, "import_job", "ImportJob"),
            "class ImportJob(UniversalBaseModel):
    job: typing.Optional[str] = None
    verified: typing.Optional[bool] = None
    slug: typing.Optional[str] = None
    source: typing.Optional[str] = None
    archive: typing.Optional[str] = None"
        );
        assert_eq!(
            model(package, "age", "Age"),
            "class Age(UniversalBaseModel):
    value: typing.Optional[float] = None
    unit: typing.Optional[str] = None
    id: typing.Optional[str] = None
    extension: typing.Optional[typing.List[\"Extension\"]] = None"
        );
    });
}

/// `annotated-allof-scalar-follows-chain`: an annotated scalar reference is the
/// primitive at the end of its chain, nullable where that is.
#[test]
fn an_annotated_scalar_reference_is_the_primitive_its_chain_ends_at() {
    in_both_modes(|package| {
        for (module, alias) in [
            ("read_only_trail_id", "ReadOnlyTrailId = int\n"),
            ("write_only_club_id", "WriteOnlyClubId = str\n"),
            (
                "read_only_approved",
                "ReadOnlyApproved = typing.Optional[bool]\n",
            ),
        ] {
            let source = read(package, &format!("types/{module}.py"));
            assert!(source.contains(alias), "{source}");
        }
    });
}

/// `annotated-ref-copy-of-annotated-ref`: annotating a reference to an annotated
/// object copies the object, documented by the inner annotation, else by the
/// object, and never by the outer one.
/// `nullable-annotated-copy-hoists-own-nested-types`: a copy annotated as
/// nullable names its nested types after itself.
#[test]
fn an_annotated_object_reference_is_a_copy_of_the_object() {
    in_both_modes(|package| {
        assert_eq!(
            model(package, "handover", "Handover"),
            "class Handover(UniversalBaseModel):
    ranger: typing.Optional[HandoverRanger] = None
    warden: typing.Optional[HandoverWarden] = pydantic.Field(default=None)
    \"\"\"
    A warden.
    \"\"\"

    deputy: typing.Optional[HandoverDeputy] = pydantic.Field(default=None)
    \"\"\"
    A deputy.
    \"\"\""
        );
        assert_eq!(
            model(package, "handover_ranger", "HandoverRanger"),
            "class HandoverRanger(UniversalBaseModel):\n    call_sign: str"
        );
        assert_eq!(
            model(package, "sync_result", "SyncResult"),
            "class SyncResult(UniversalBaseModel):
    job: typing.Optional[SyncResultJob] = None"
        );
        assert_eq!(
            model(package, "sync_result_job", "SyncResultJob"),
            "class SyncResultJob(UniversalBaseModel):
    state: SyncResultJobState
    steps: typing.List[SyncResultJobStepsItem]"
        );
        assert_eq!(
            model(
                package,
                "sync_result_job_steps_item",
                "SyncResultJobStepsItem"
            ),
            "class SyncResultJobStepsItem(UniversalBaseModel):
    status: SyncResultJobStepsItemStatus"
        );
    });
}

/// `sole-inline-allof-element-description`: the sole inline element of an
/// `allOf` documents the type, and an element without a description leaves it
/// undocumented; a property keeps its own description over the element's.
/// `allof-sole-inline-free-form-object`: a sole element that is an object of no
/// properties is a map.
#[test]
fn a_sole_inline_element_is_the_type_it_documents() {
    in_both_modes(|package| {
        assert_eq!(
            model(package, "shelter", "Shelter"),
            "class Shelter(UniversalBaseModel):\n    beds: typing.Optional[int] = None"
        );
        for (module, name, documented) in [
            ("bridge", "Bridge", "A bridge as built."),
            (
                "shelter_list_shelters_item",
                "ShelterListSheltersItem",
                "The entry itself.",
            ),
        ] {
            let body = model(package, module, name);
            assert!(
                body.starts_with(&format!(
                    "class {name}(UniversalBaseModel):\n    \"\"\"\n    {documented}\n    \"\"\"\n"
                )),
                "{body}"
            );
        }
        let season = read(package, "types/season.py");
        // A literal alias carries no docstring.
        assert_eq!(
            season.contains("The season itself."),
            season.contains("class Season(enum.StrEnum):"),
            "{season}"
        );
        assert!(!season.contains("What the office says"), "{season}");
        let office = model(package, "office", "Office");
        assert!(
            office.ends_with("    \"\"\"\n    The badge a visitor wears.\n    \"\"\""),
            "{office}"
        );
        let posting = read(package, "types/posting.py");
        assert!(
            posting.contains(
                "Posting = typing.Dict[str, typing.Any]\n\"\"\"\nWhatever the poster writes.\n\"\"\""
            ),
            "{posting}"
        );
    });
}

/// `restated-nullable-parent-property-3-1`: restating a base's required
/// `[X, 'null']` property as `X` overrides nothing, so the base stays a base.
/// `restated-nullable-parent-property-as-union`: neither does restating it as
/// `anyOf: [null, X]`, nor `type: null` over a union that allows null, on a
/// model and on a discriminated union's variant.
#[test]
fn restating_a_required_nullable_property_without_null_is_no_override() {
    in_both_modes(|package| {
        assert_eq!(
            model(package, "stored_layout", "StoredLayout"),
            "class StoredLayout(LayoutInfo):\n    changed: bool"
        );
        assert_eq!(
            model(package, "collected_layout", "CollectedLayout"),
            "class CollectedLayout(LayoutInfo):"
        );
        // `phase: $ref` over `oneOf: [$ref, null]` does override it, and so
        // does a `null` over a `[string, 'null']`; the others are the base's.
        let current = model(package, "audit_event", "AuditEvent_Current");
        assert!(
            current.ends_with(
                "    phase: AuditPhase
    actor: str
    event: typing.Optional[str] = None"
            ),
            "{current}"
        );
        let legacy = model(package, "audit_event", "AuditEvent_Legacy");
        assert!(
            legacy.ends_with(
                "    event: typing.Optional[typing.Any] = None
    actor: str
    phase: typing.Optional[AuditPhase] = None"
            ),
            "{legacy}"
        );
    });
}

/// `nested-allof-inside-inline-member`: beside a `$ref`, an inline member's own
/// `allOf` gives its inline schemas only: `Paging`'s `page` is not lent, and
/// the untyped restatement of `title` is the field.
/// `referenced-parent-property-lends-no-description`: a base's property that is
/// a `$ref` gives a restatement no description.
#[test]
fn a_restated_property_takes_only_what_the_pair_carries_over() {
    in_both_modes(|package| {
        assert_eq!(
            model(package, "paging_problem", "PagingProblem"),
            "class PagingProblem(UniversalBaseModel):
    title: typing.Any
    trace: typing.Optional[str] = None"
        );
        assert_eq!(
            model(package, "text_prompt", "TextPrompt"),
            "class TextPrompt(UniversalBaseModel):
    kind: TextPromptKind
    label: typing.Optional[str] = None"
        );
        // The base's own field keeps it.
        let prompt = model(package, "prompt", "Prompt");
        assert!(prompt.contains("The kind of prompt."), "{prompt}");
    });
}

/// `null-in-nested-component-example`: a `null` a nested component's example
/// gives an optional field is left out of the documented call.
/// `response-sole-inline-allof-array`: a response whose schema is the `allOf` of
/// one inline array returns that array.
#[test]
fn a_documented_call_and_a_response_read_through_the_merge() {
    in_both_modes(|package| {
        let client = read(package, "client.py");
        let call = client
            .split_once("client.replace_gates(")
            .expect("the documented call")
            .1;
        let call: String = call[..call.find("\"\"\"").expect("the docstring's end")]
            .split_whitespace()
            .collect();
        assert_eq!(call, "gates=[Gate(name=\"north\",)],)");
        assert_eq!(
            client.matches(") -> typing.List[RouteSlice]:").count(),
            2,
            "sync and async:\n{client}"
        );
    });
}

sdk_env_full_schema!("merged_schemas.rs";
    a_union_parent_lends_its_branches_last_declarations_and_not_their_bases,
    an_inline_member_with_a_mapped_discriminator_lends_nothing,
    a_referenced_union_parent_lends_its_branches,
    a_mapped_variant_declares_a_restated_inherited_field_once,
    an_untyped_enum_in_a_union_branch_keeps_the_propertys_own_type,
    inlined_parents_order_their_fields_as_the_pair_does,
    an_annotated_scalar_reference_is_the_primitive_its_chain_ends_at,
    an_annotated_object_reference_is_a_copy_of_the_object,
    a_sole_inline_element_is_the_type_it_documents,
    restating_a_required_nullable_property_without_null_is_no_override,
    a_restated_property_takes_only_what_the_pair_carries_over,
    a_documented_call_and_a_response_read_through_the_merge,
);
