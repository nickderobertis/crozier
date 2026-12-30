//! The `names-imports-docs` group of output differences the Fern screen of the
//! downloaded specs found (Fern CLI 5.216.0 / fern-python-sdk 5.42.0): method,
//! module and type names, imports and forward references, docstrings, worked
//! examples and XML tests. Each cause here has no golden registered beside this
//! module, so it is driven through the compiled binary over a small document
//! written for its shape, in both enum modes, asserting what Fern writes for that
//! document. Every test names the causes it holds.

use std::path::{Path, PathBuf};

use super::crozier;

/// Copy the documents of `tests/support/spec_pool_names_imports_docs` into a
/// scratch directory, generate `spec` there in both enum modes, and hand each
/// output root to `check`.
fn in_both_modes(spec: &str, check: impl Fn(&Path)) {
    let documents = super::repo_root().join("tests/support/spec_pool_names_imports_docs");
    let dir = tempfile::tempdir().expect("tempdir");
    let source = documents.join(spec);
    let siblings = source.parent().expect("a document has a directory");
    for entry in std::fs::read_dir(siblings).expect("the documents are readable") {
        let path = entry.expect("a directory entry").path();
        if path.is_file() {
            let name = path.file_name().expect("a file has a name");
            std::fs::copy(&path, dir.path().join(name)).expect("copy document");
        }
    }
    for mode in ["python-enums", "literals"] {
        let out: PathBuf = dir.path().join(format!("out-{mode}"));
        crozier()
            .current_dir(dir.path())
            .args(["generate", "python", "--spec"])
            .arg(source.file_name().expect("a document has a name"))
            .arg("--output")
            .arg(&out)
            .args(["--package-name", "fern", "--enum-type", mode, "--no-config"])
            .assert()
            .success();
        check(&out);
    }
}

fn read(root: &Path, rel: &str) -> String {
    std::fs::read_to_string(root.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

#[track_caller]
fn assert_has(text: &str, needle: &str) {
    assert!(text.contains(needle), "missing {needle:?} in\n{text}");
}

#[track_caller]
fn assert_lacks(text: &str, needle: &str) {
    assert!(!text.contains(needle), "unexpected {needle:?} in\n{text}");
}

/// Causes `tag-prefixed-id-reserved-method-suffix`, `self-tag-module-suffix` and
/// `summary-one-letter-word-before-letter-digit-word`: `host_tags.all` under
/// `host-tags`, the tag `self`, and the summary "modify a s3 remote".
#[test]
fn derived_method_and_module_names_follow_fern() {
    in_both_modes("names.yml", |out| {
        let tags = read(out, "src/fern/host_tags/client.py");
        assert_has(&tags, "    def all_(self");
        assert_has(&tags, "client.host_tags.all_()");

        let root = read(out, "src/fern/client.py");
        assert_has(&root, "    def self_(self):");
        assert_has(&root, "from .self_.client import SelfClient");
        assert!(!out.join("src/fern/self").exists());

        let remotes = read(out, "src/fern/remotes/client.py");
        assert_has(&remotes, "    def modify_as3remote(");
    });
}

/// Causes `collapsed-union-last-member-description` and
/// `description-trailing-blank-lines`: a `oneOf` of two described strings takes the
/// last one's description, required or not, and an operation description ending in
/// three newlines keeps one blank line.
#[test]
fn documentation_keeps_the_surviving_description_and_its_blank_line() {
    in_both_modes("names.yml", |out| {
        let withdrawal = read(out, "src/fern/types/withdrawal.py");
        assert_has(
            &withdrawal,
            "    qty: str = pydantic.Field()\n    \"\"\"\n    The percentage to withdraw.\n    \"\"\"\n",
        );
        assert_has(
            &withdrawal,
            "    fee: typing.Optional[str] = pydantic.Field(default=None)\n    \"\"\"\n    The fee as a percentage.\n    \"\"\"\n",
        );

        let tags = read(out, "src/fern/host_tags/client.py");
        assert_has(
            &tags,
            "        Every host has some.\n\n\n        Parameters\n",
        );
        let reference = read(out, "reference.md");
        assert_has(&reference, "Every host has some.\n\n\n</dd>");
    });
}

/// Cause `component-typed-global-header`: a header on every operation whose schema
/// is a `$ref` keeps the component's class where the client takes and stores it.
#[test]
fn a_global_header_keeps_its_components_class() {
    in_both_modes("names.yml", |out| {
        let root = read(out, "src/fern/client.py");
        assert_has(&root, "from .types.identifier import Identifier\n");
        assert_eq!(
            root.matches("        workspace_id: typing.Optional[Identifier] = None,\n")
                .count(),
            2,
            "sync and async constructors:\n{root}"
        );
        let wrapper = read(out, "src/fern/core/client_wrapper.py");
        assert_has(&wrapper, "from ..types.identifier import Identifier\n");
        assert_has(&wrapper, "workspace_id: typing.Optional[Identifier] = None");
    });
}

/// Causes `inheritance-union-base-recursive-field` and
/// `xml-test-union-opening-on-non-model`: `Pet`, the union its `discriminator`
/// makes, has a property of its own type, and opens the union `Owner.pet` is.
#[test]
fn a_self_referring_inheritance_union_imports_and_opens_no_xml_sample() {
    in_both_modes("recursion.yml", |out| {
        let pet = read(out, "src/fern/types/pet.py");
        assert_has(&pet, "    friend: typing.Optional[\"Pet\"] = None\n");
        assert_has(&pet, "\nupdate_forward_refs(Base)\n");
        assert_lacks(&pet, "from .pet import");

        let tests = read_xml_tests(out);
        assert_has(&tests, "Owner.from_xml(\"<Owner />\")");
        assert_lacks(&tests, "<Owner><Tag />");
    });
}

/// Every generated XML test module, joined.
fn read_xml_tests(out: &Path) -> String {
    let mut text = String::new();
    let mut pending = vec![out.join("tests")];
    while let Some(dir) = pending.pop() {
        for entry in std::fs::read_dir(&dir).expect("the tests directory is readable") {
            let path = entry.expect("a directory entry").path();
            if path.is_dir() {
                pending.push(path);
            } else if path.extension().is_some_and(|extension| extension == "py") {
                text.push_str(&std::fs::read_to_string(&path).expect("a test module"));
            }
        }
    }
    text
}

/// Causes `forward-refs-names-from-base-class` and
/// `colliding-element-union-forward-names`: a model's repair call names what its
/// own fields reach, never its base; and an element union that takes a component's
/// class name, so that it names itself, adds nothing to a user's call.
#[test]
fn forward_reference_repairs_name_only_what_a_models_own_fields_reach() {
    in_both_modes("recursion.yml", |out| {
        let issue = read(out, "src/fern/types/issue.py");
        assert_has(
            &issue,
            "\nupdate_forward_refs(Issue, Extension=Extension)\n",
        );

        let layout = read(out, "src/fern/layouts/types/get_layout_response.py");
        assert_has(&layout, "\nupdate_forward_refs(GetLayoutResponse)\n");
        assert_lacks(&layout, "FieldsListGroup");
    });
}

/// Causes `annotated-allof-member-example`, `open-map-response-example-is-no-fallback`,
/// `fallback-typed-map-example-key` and `fallback-string-map-example-value`: the
/// example an annotating `allOf` member declares, inherited by an `allOf` over that
/// composition, the one-item list of an operation
/// answering a plain map with an example, and the placeholders of two required maps
/// under an operation answering text.
#[test]
fn worked_examples_take_declared_and_placeholder_values_as_fern_does() {
    in_both_modes("examples.yml", |out| {
        assert_has(
            &read(out, "src/fern/members/client.py"),
            "            group=\"group1\",\n            next_group=\"group1\",\n",
        );

        let claims = read(out, "src/fern/claims/client.py");
        assert_eq!(
            claims.matches("claim=\"organization_name\",").count(),
            2,
            "one list item in each of the sync and async calls:\n{claims}"
        );

        let flows = read(out, "src/fern/flows/client.py");
        assert_has(&flows, "\"transforms\": Transform(\n");
        assert_has(&flows, "profiles={\"profiles\": \"profiles\"},");
    });
}

/// Cause `body-enum-narrowing-ref-base-property-stays-root` where the base types the
/// property inline; the registered `biolm-lltp` golden holds the `$ref` form.
#[test]
fn a_body_enum_narrowing_its_bases_inline_property_stays_in_the_root_package() {
    in_both_modes("examples.yml", |out| {
        assert!(out.join("src/fern/types/order_kind.py").is_file());
        assert!(!out.join("src/fern/orders/types").exists());
        assert_has(
            &read(out, "src/fern/orders/raw_client.py"),
            "from ..types.order_kind import OrderKind\n",
        );
    });
}

/// Causes `external-file-schema-name-keeps-inner-dots` and
/// `sibling-file-definition-name-collision`: `plan.v1.schema.json` keeps its inner
/// dots' words, and the second and third files' own `governedJson` are types of
/// their own.
#[test]
fn sibling_schema_files_keep_their_names_and_their_definitions_apart() {
    in_both_modes("plans/openapi.yml", |out| {
        let plan = read(out, "src/fern/types/plan_v1schema.py");
        assert_has(
            &plan,
            "class PlanV1Schema(UniversalBaseModel):\n    body: GovernedJson\n",
        );
        let audit = read(out, "src/fern/types/plan_audit_v1schema.py");
        assert_has(
            &audit,
            "class PlanAuditV1Schema(UniversalBaseModel):\n    entry: DefsGovernedJson\n",
        );
        assert_has(
            &read(out, "src/fern/types/governed_json.py"),
            "    title: str\n",
        );
        assert_has(
            &read(out, "src/fern/types/defs_governed_json.py"),
            "    auditor: str\n",
        );
        assert_has(
            &read(
                out,
                "src/fern/types/plan_note_v1schema_defs_governed_json.py",
            ),
            "class PlanNoteV1SchemaDefsGovernedJson(UniversalBaseModel):\n    author: str\n",
        );
    });
}

/// Cause `sibling-file-definition-replaces-root-component`, a known Fern bug crozier
/// matches: the name the second `governedJson` takes is a component's already, and
/// the component's own `owner` is lost to the definition.
#[test]
fn a_sibling_files_prefixed_definition_replaces_a_component_of_that_name() {
    in_both_modes("plans/replaced.yml", |out| {
        let held = read(out, "src/fern/types/defs_governed_json.py");
        assert_has(&held, "    auditor: str\n");
        assert_lacks(&held, "owner");
        assert_has(
            &read(out, "src/fern/plans/client.py"),
            "        held: typing.Optional[DefsGovernedJson] = OMIT,\n",
        );
    });
}

sdk_env_full_schema!("spec_pool_names_imports_docs.rs";
    derived_method_and_module_names_follow_fern,
    documentation_keeps_the_surviving_description_and_its_blank_line,
    a_global_header_keeps_its_components_class,
    a_self_referring_inheritance_union_imports_and_opens_no_xml_sample,
    forward_reference_repairs_name_only_what_a_models_own_fields_reach,
    worked_examples_take_declared_and_placeholder_values_as_fern_does,
    a_body_enum_narrowing_its_bases_inline_property_stays_in_the_root_package,
    sibling_schema_files_keep_their_names_and_their_definitions_apart,
    a_sibling_files_prefixed_definition_replaces_a_component_of_that_name,
);
