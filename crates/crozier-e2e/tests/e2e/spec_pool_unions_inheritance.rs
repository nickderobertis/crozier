//! The `unions-with-inheritance` group of output differences the Fern screen of the
//! downloaded specs found (Fern CLI 5.216.0 / fern-python-sdk 5.42.0): the members of
//! a tagged union, the fields each inherits and the property that tells them apart.
//! A cause a golden holds is named on that golden; each cause here is driven through
//! the compiled binary over a small document written for its shape, in both enum
//! modes, asserting what the screen measured Fern writing for that shape. Every test
//! names the causes it holds.

use std::path::{Path, PathBuf};

use super::{crozier, repo_root};

const UNIONS: &str = "unions.yml";

fn generate(spec: &str, mode: &str, out: &Path) {
    crozier()
        .args(["generate", "python", "--spec"])
        .arg(
            repo_root()
                .join("tests/support/spec_pool_unions_inheritance")
                .join(spec),
        )
        .arg("--output")
        .arg(out)
        .args(["--package-name", "fern", "--enum-type", mode, "--no-config"])
        .assert()
        .success();
}

/// Generate `spec` in both enum modes and hand each output root to `check`.
fn in_both_modes(spec: &str, check: impl Fn(&Path)) {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out: PathBuf = dir.path().join(mode);
        generate(spec, mode, &out);
        check(&out);
    }
}

fn read(root: &Path, rel: &str) -> String {
    std::fs::read_to_string(root.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

/// The module declaring the component type `name`.
fn model(root: &Path, name: &str) -> String {
    read(root, &format!("src/fern/types/{name}.py"))
}

/// The one-line fields of the class `opener` starts, up to its pydantic config.
#[track_caller]
fn fields(module: &str, opener: &str) -> Vec<String> {
    let start = module
        .find(&format!("class {opener}("))
        .unwrap_or_else(|| panic!("no class `{opener}` in\n{module}"));
    module[start..]
        .lines()
        .skip(1)
        .take_while(|line| !line.contains("if IS_PYDANTIC_V2"))
        .filter(|line| line.contains(": ") && !line.starts_with("     "))
        .map(|line| line.trim().to_owned())
        .collect()
}

#[track_caller]
fn assert_has(text: &str, needle: &str) {
    assert!(text.contains(needle), "missing {needle:?} in\n{text}");
}

#[track_caller]
fn assert_lacks(text: &str, needle: &str) {
    assert!(!text.contains(needle), "unexpected {needle:?} in\n{text}");
}

/// Cause `inheritance-union-variant-other-parents-dropped`: a mapped target
/// extending another parent than the union's base carries that parent's fields after
/// its own, nearest parent first. Where that parent is itself the base of a union,
/// its tag is no field and hoists no enum.
#[test]
fn an_inheritance_variant_carries_its_other_parents_fields() {
    in_both_modes(UNIONS, |out| {
        assert_eq!(
            fields(&model(out, "test_report"), "TestReport_Dsl"),
            [
                "kind: typing.Literal[\"dsl\"] = \"dsl\"",
                "scenarios: typing.Optional[typing.List[str]] = None",
                "revision_id: str",
                "id: str",
            ]
        );
        assert_eq!(
            fields(&model(out, "feedback_view"), "FeedbackView_Numeric"),
            [
                "type: typing.Literal[\"numeric\"] = \"numeric\"",
                "score: typing.Optional[float] = None",
                "author: typing.Optional[str] = None",
            ]
        );
        for name in ["feedback_type", "feedback_view_type"] {
            assert!(
                !out.join(format!("src/fern/types/{name}.py")).exists(),
                "{name} is the unions' tag, which no model declares"
            );
        }
    });
}

/// Cause `mapped-base-variant-repeats-base-fields`: a variant restating a property
/// of the union's base leaves it to `Base`.
#[test]
fn an_inheritance_variant_leaves_its_bases_properties_to_the_base() {
    in_both_modes(UNIONS, |out| {
        let union = model(out, "mask_request");
        assert_eq!(fields(&union, "Base"), ["image: str"]);
        assert_eq!(
            fields(&union, "MaskRequest_Alpha"),
            [
                "source: typing.Literal[\"alpha\"] = \"alpha\"",
                "threshold: typing.Optional[int] = None",
            ]
        );
    });
}

/// Causes `untyped-const-tag-any-property-not-discriminating` and
/// `referenced-union-member-has-no-tag`: neither a bare `const` nor a `$ref` to a
/// component that is itself a union tags a member, so the union stays plain and its
/// members keep every value they document.
#[test]
fn members_without_a_readable_tag_leave_the_union_plain() {
    in_both_modes(UNIONS, |out| {
        assert_has(
            &model(out, "observation_envelope_observation"),
            "ObservationEnvelopeObservation = typing.Union[PlanObservation, RunObservation]\n",
        );
        assert_has(&model(out, "plan_observation"), "    kind: ");
        assert_has(&model(out, "run_observation"), "    kind: ");

        assert_has(
            &model(out, "review_status"),
            "ReviewStatus = typing.Union[ReviewPoll, ReviewStatusStatus]\n",
        );
        let poll = model(out, "review_poll");
        assert_has(&poll, "class ReviewPoll_Pending(");
        assert_has(&poll, "class ReviewPoll_Approved(");
    });
}

/// Cause `closed-object-property-with-oneof`: the alternatives beside `type: object`
/// and `additionalProperties: false` are the property's type. A closed object with no
/// alternatives, and an open one with some, stay dictionaries.
#[test]
fn alternatives_win_over_the_closed_object_beside_them() {
    in_both_modes(UNIONS, |out| {
        assert_has(
            &model(out, "payment_method_data"),
            "PaymentMethodData = typing.Union[CardData, WalletData]\n",
        );
        assert_eq!(
            fields(&model(out, "payment_method"), "PaymentMethod"),
            [
                "data: PaymentMethodData",
                "sealed: typing.Optional[typing.Dict[str, typing.Any]] = None",
                "labels: typing.Optional[typing.Dict[str, typing.Any]] = None",
            ]
        );
    });
}

/// Cause `union-member-ref-into-other-component-section`: a member naming a
/// component response is unknown, and no class is named for it.
#[test]
fn a_member_naming_another_component_section_is_unknown() {
    in_both_modes(UNIONS, |out| {
        let response = read(out, "src/fern/routes/types/try_route_response.py");
        assert_has(
            &response,
            "TryRouteResponse = typing.Union[typing.Any, TryRouteResponseReason]\n",
        );
        assert_lacks(&response, "Success");
    });
}

/// Cause `request-union-annotated-ref-member-copied`: a body member that annotates a
/// `$ref` in a second `allOf` element copies the component under its own name.
#[test]
fn an_annotated_body_member_copies_the_component_it_names() {
    in_both_modes(UNIONS, |out| {
        let copy = read(out, "src/fern/uploads/types/upload_section_request_zero.py");
        assert_has(&copy, "class UploadSectionRequestZero(UploadBase):\n");
        assert_eq!(
            fields(&copy, "UploadSectionRequestZero"),
            [
                "template_id: str",
                "placeholders: typing.Optional[typing.List[UploadSectionRequestZeroPlaceholdersItem]] = None",
            ]
        );
    });
}

/// Cause `webhook-payload-ref-is-no-standalone-use`, a known Fern bug crozier
/// matches: a mapped member a webhook names as its payload loses its tag, and so
/// does the base, though the payload can then not be read by its own tag.
#[test]
fn a_webhook_payload_member_loses_its_tag() {
    in_both_modes(UNIONS, |out| {
        for name in ["envelope", "backfill_failed", "backfill_done"] {
            assert_lacks(&model(out, name), "event");
        }
        assert_eq!(
            fields(&model(out, "event"), "Event_BackfillFailed"),
            [
                "event: typing.Literal[\"backfill.failed\"] = \"backfill.failed\"",
                "error: typing.Optional[str] = None",
                "timestamp: str",
            ]
        );
    });
}

/// Cause `mapped-union-variant-overriding-base-field-type`: an inherited field is
/// typed, and required, as the nearest base model declaring it has it.
#[test]
fn a_wrapper_types_an_inherited_field_as_the_nearest_base_does() {
    in_both_modes(UNIONS, |out| {
        let wrapper = fields(&model(out, "failed_run"), "FailedRun_Rls1");
        let metas: Vec<&String> = wrapper.iter().filter(|f| f.starts_with("meta: ")).collect();
        assert!(!metas.is_empty(), "no `meta` in {wrapper:?}");
        assert!(
            metas.iter().all(|field| *field == "meta: PartialResetMeta"),
            "{wrapper:?}"
        );
    });
}

/// Cause `discriminant-strip-base-bare-restatement`, its limits beside the goldens
/// that hold it: a base only variants extend loses the tag whether they restate it or
/// not, and keeps it where another component extends it too or where it is declared
/// after them.
#[test]
fn only_a_base_no_other_component_extends_loses_the_tag() {
    in_both_modes(UNIONS, |out| {
        assert_eq!(
            fields(&model(out, "solid_base"), "SolidBase"),
            ["volume: typing.Optional[float] = None"]
        );
        assert_has(&model(out, "flat_base"), "    form: str\n");
        assert_has(&model(out, "late_base"), "    phase: str\n");
    });
}

/// Cause `typed-nullable-sole-allof-ref-property`: `type: object` beside `nullable:
/// true` adds nothing to a property's one reference, so the property is the
/// component and no copy of it is declared.
#[test]
fn a_typed_nullable_reference_is_the_component_it_names() {
    in_both_modes("nullable_ref.yml", |out| {
        let response = read(out, "src/fern/customers/types/find_customer_response.py");
        assert_eq!(
            fields(&response, "FindCustomerResponse"),
            [
                "code: str",
                "purchase: typing.Optional[PurchaseCalc] = None"
            ]
        );
        assert!(
            !out.join("src/fern/customers/types/find_customer_response_purchase.py")
                .exists(),
            "the component is copied"
        );
    });
}

/// Cause `xml-self-child-builder-quoted-return`: the builder of a child of the
/// model's own class returns a forward reference; the other methods stay unquoted.
#[test]
fn a_self_child_builder_returns_a_forward_reference() {
    in_both_modes("xml.yml", |out| {
        let entry = model(out, "entry");
        assert_has(&entry, ") -> \"Entry\":\n");
        assert_has(&entry, "def append(self, child: \"Entry\") -> Entry:\n");
    });
}

/// Cause `inheritance-union-self-aliased-variant`, covered by the
/// `self-aliased-variant-value` departure: a subtype that adds a description and
/// `type: object` alone keeps the tag-only wrapper, not Fern's required `value` of
/// the union itself.
#[test]
fn a_described_self_aliased_variant_keeps_the_tag_only_wrapper() {
    in_both_modes("self_alias.yml", |out| {
        let union = model(out, "fragment");
        assert_eq!(
            fields(&union, "Fragment_BasicFragment"),
            ["type: typing.Literal[\"BasicFragment\"] = \"BasicFragment\""]
        );
        assert_lacks(&union, "update_forward_refs(");
        assert_has(&model(out, "basic_fragment"), "BasicFragment = Fragment\n");
    });
}

/// The same wrapper executed: the payload the document declares for the subtype
/// parses into it and dumps back unchanged, and an unmapped tag is still refused.
// llmlint: ignore[expensive_tests_stay_behind_their_own_edge] This `sdk_env_*` journey runs only in the `sdk-env` project (tests/sdk_env/project.json: `tier:promoted`, `cache: false`), which AGENTS.md promotes out of the affected tier into its own required CI leg; crates/crozier-e2e/AGENTS.md makes `#[ignore]` the one mechanism that routes a journey to that project.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI, runs mypy/pytest); run via `just test-sdk-env`"]
fn sdk_env_a_self_aliased_variant_parses_its_declared_payload() {
    const JOURNEY: &str = r#"
import sys
sys.path.insert(0, sys.argv[1])
import pydantic
from fern import Fragment
adapter = pydantic.TypeAdapter(Fragment)
payload = {"name": "Banner", "type": "BasicFragment"}
value = adapter.validate_python(payload)
assert type(value).__name__ == "Fragment_BasicFragment", type(value)
assert adapter.dump_python(value, by_alias=True, exclude_unset=True) == payload, value
try:
    adapter.validate_python({"name": "Banner", "type": "Unmapped"})
except pydantic.ValidationError:
    print("parsed the declared payload and refused an unmapped tag")
"#;
    let python = super::runtime_python_env().expect("SDK runtime environment");
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out = dir.path().join(mode);
        generate("self_alias.yml", mode, &out);
        let run = std::process::Command::new(&python)
            .env("PYTHONDONTWRITEBYTECODE", "1")
            .args(["-c", JOURNEY])
            .arg(out.join("src"))
            .output()
            .expect("run the journey");
        assert_eq!(
            String::from_utf8_lossy(&run.stdout).trim(),
            "parsed the declared payload and refused an unmapped tag",
            "{mode}: {}",
            String::from_utf8_lossy(&run.stderr)
        );
    }
}

sdk_env_full_schema!("spec_pool_unions_inheritance.rs";
    an_inheritance_variant_carries_its_other_parents_fields,
    an_inheritance_variant_leaves_its_bases_properties_to_the_base,
    members_without_a_readable_tag_leave_the_union_plain,
    alternatives_win_over_the_closed_object_beside_them,
    a_member_naming_another_component_section_is_unknown,
    an_annotated_body_member_copies_the_component_it_names,
    a_webhook_payload_member_loses_its_tag,
    a_wrapper_types_an_inherited_field_as_the_nearest_base_does,
    only_a_base_no_other_component_extends_loses_the_tag,
    a_typed_nullable_reference_is_the_component_it_names,
    a_self_child_builder_returns_a_forward_reference,
    a_described_self_aliased_variant_keeps_the_tag_only_wrapper,
);
