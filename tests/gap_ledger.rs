//! In-process twins of the certified-pair gap-ledger journeys
//! (`crates/crozier-e2e/tests/e2e/gap_ledger_{bodies,refusals,unions}.rs`,
//! Fern CLI 5.216.0 / fern-python-sdk 5.42.0). The e2e drives the compiled
//! binary, which coverage does not measure; these call the library over the
//! same documents (`tests/support/gap_ledger/`) and the same real temp files,
//! so the shapes they fixed count toward the crate's coverage floor.

use std::collections::HashMap;
use std::path::PathBuf;

use crozier::settings::EnumType;
use crozier::{render_files, GenerateArgs};

/// Render `spec` as package `fern` in `enum_type`, path -> contents, or the
/// refusal's message.
fn try_render(
    spec: &str,
    enum_type: EnumType,
    fern_strict: bool,
) -> Result<HashMap<String, String>, String> {
    let dir = tempfile::tempdir().expect("tempdir");
    let path = dir.path().join("openapi.yml");
    std::fs::write(&path, spec).unwrap();
    render_files(GenerateArgs {
        spec: path,
        output: PathBuf::from("unused"),
        package_name: Some("fern".to_string()),
        project_name: None,
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Packaged,
    })
    .map(|files| {
        files
            .into_iter()
            .map(|file| (file.path.to_string_lossy().into_owned(), file.contents))
            .collect()
    })
    .map_err(|error| error.to_string())
}

fn render(spec: &str, enum_type: EnumType) -> HashMap<String, String> {
    try_render(spec, enum_type, false).unwrap_or_else(|error| panic!("refused: {error}"))
}

fn file<'a>(files: &'a HashMap<String, String>, path: &str) -> &'a str {
    files
        .get(path)
        .unwrap_or_else(|| panic!("no {path} among {:?}", files.keys().collect::<Vec<_>>()))
}

/// The text of `method`'s body in `source`, from its `def` to the next `def`.
fn method_body<'a>(source: &'a str, method: &str) -> &'a str {
    let start = source
        .find(&format!("def {method}("))
        .unwrap_or_else(|| panic!("no `def {method}(` in\n{source}"));
    let rest = &source[start..];
    let end = rest[4..].find("    def ").map_or(rest.len(), |at| at + 4);
    &rest[..end]
}

#[track_caller]
fn assert_has(text: &str, needle: &str) {
    assert!(text.contains(needle), "missing {needle:?} in\n{text}");
}

/// `spec` is refused in both modes with `class` and `diagnostic`, and generates
/// once `from` becomes `to`.
#[track_caller]
fn assert_refused_until(spec: &str, class: &str, diagnostic: &str, from: &str, to: &str) {
    for strict in [false, true] {
        let error = try_render(spec, EnumType::PythonEnums, strict)
            .err()
            .unwrap_or_else(|| panic!("generated, wanted {class} (strict: {strict})"));
        assert_has(&error, class);
        assert_has(&error, diagnostic);
    }
    assert!(spec.contains(from), "the shape no longer holds {from:?}");
    let near_miss = spec.replace(from, to);
    for strict in [false, true] {
        let files = try_render(&near_miss, EnumType::PythonEnums, strict)
            .unwrap_or_else(|error| panic!("near miss refused (strict: {strict}): {error}"));
        assert!(!files.is_empty());
    }
}

#[test]
fn an_inline_union_named_like_a_later_component_is_refused_by_its_first_members_example() {
    assert_refused_until(
        include_str!("support/gap_ledger/refusal_union_taken.yml"),
        "example-unexpected-property",
        "GET /events components/schemas/Event/properties/source collides with EventSource",
        "login: {type: string, example: ceo@example.com}",
        "login: {type: string}",
    );
}

#[test]
fn a_variant_property_named_like_a_later_variant_is_refused_by_its_missing_property() {
    assert_refused_until(
        include_str!("support/gap_ledger/refusal_variant_taken.yml"),
        "example-missing-required-property",
        "POST /stream components/schemas/StreamEvent variant property usage collides with \
         variant StreamEventMessageUsage",
        "enum: [message.usage]",
        "enum: [message.cost]",
    );
}

#[test]
fn a_required_discriminant_string_shadowing_a_later_members_enum_is_refused() {
    let spec = include_str!("support/gap_ledger/refusal_shadowed_enum.yml");
    assert_refused_until(
        spec,
        "example-not-enum-value",
        "GET /tasks/{id} components/schemas/TaskPing property action example \"action\" \
         shadows a later member's enum",
        "      required: [action]\n",
        "",
    );
    // A base that discriminates on nothing is generated too.
    let undiscriminated = spec.replace("      discriminator: {propertyName: action}\n", "");
    assert!(try_render(&undiscriminated, EnumType::PythonEnums, true).is_ok());
}

#[test]
fn an_error_example_no_union_member_accepts_is_refused() {
    assert_refused_until(
        include_str!("support/gap_ledger/refusal_union_error.yml"),
        "example-missing-required-property",
        "POST /tags response 400 examples/badRequest first member statusCode",
        "message: [Duplicate tags were found]",
        "message: Duplicate tags were found",
    );
}

#[test]
fn a_lone_allof_ref_urlencoded_body_sends_the_model_fields_in_reference_order() {
    let files = render(
        include_str!("support/gap_ledger/body_form_alias.yml"),
        EnumType::PythonEnums,
    );
    let method = method_body(
        file(&files, "src/fern/routes/client.py"),
        "form_url_encoded",
    );
    assert_has(
        method,
        "        data: Pet,\n        slice: typing.Sequence[str],\n        string: str,\n",
    );
    let call = method_body(
        file(&files, "src/fern/routes/raw_client.py"),
        "form_url_encoded",
    );
    assert_has(call, "\"slice\": slice,");
    assert_has(
        file(&files, "reference.md"),
        "    data=Pet(\n        id=1000000,\n        name=\"name\",\n    ),\n",
    );
}

#[test]
fn a_schemaless_multipart_beside_a_urlencoded_form_sends_the_form_fields() {
    let files = render(
        include_str!("support/gap_ledger/body_schemaless_multipart.yml"),
        EnumType::PythonEnums,
    );
    let method = method_body(file(&files, "src/fern/skills/client.py"), "create_skill");
    assert_has(
        method,
        "        display_title: str,\n        collection: str,\n        readonly: typing.Optional[bool] = OMIT,\n",
    );
    let call = method_body(
        file(&files, "src/fern/skills/raw_client.py"),
        "create_skill",
    );
    assert_has(
        call,
        "\"content-type\": \"application/x-www-form-urlencoded\"",
    );
}

#[test]
fn a_body_naming_an_alias_of_an_alias_takes_the_model_fields() {
    let files = render(
        include_str!("support/gap_ledger/body_alias_chain.yml"),
        EnumType::PythonEnums,
    );
    let method = method_body(
        file(&files, "src/fern/libraries/client.py"),
        "get_library_catalog",
    );
    assert_has(method, "        owner_id: typing.Optional[str] = OMIT,\n");
    let reference = file(&files, "reference.md");
    for call in [
        "client.diffs.populate_diff(\n    owner_id=\"o-1\",\n    diff_id=\"d-1\",\n    correlation_id=\"c-1\",\n    principal=\"alice\",\n)",
        "client.libraries.get_library_catalog(\n    owner_id=\"o-1\",\n    correlation_id=\"c-1\",\n    principal=\"alice\",\n)",
    ] {
        assert_has(reference, call);
    }
}

#[test]
fn a_nullable_inline_object_body_is_one_optional_model() {
    let files = render(
        include_str!("support/gap_ledger/body_nullable_inline_object.yml"),
        EnumType::PythonEnums,
    );
    let method = method_body(file(&files, "src/fern/pulls/client.py"), "merge");
    assert_has(
        method,
        "        request: typing.Optional[PullsMergeRequestBody] = None,\n",
    );
    assert_has(
        method,
        "            request=PullsMergeRequestBody(\n                commit_title=\"Expand enum\",\n            ),\n",
    );
    assert_has(
        file(&files, "src/fern/pulls/types/pulls_merge_request_body.py"),
        "    merge_method: typing.Optional[PullsMergeRequestBodyMergeMethod] = None\n",
    );
}

#[test]
fn a_sole_member_beside_null_is_the_component_and_a_plain_unions_member_keeps_its_tag() {
    let spec = include_str!("support/gap_ledger/unions_nullable_components.yml");
    let files = render(spec, EnumType::PythonEnums);
    assert_has(
        file(&files, "src/fern/types/reasoning_effort.py"),
        "class ReasoningEffort(enum.StrEnum):",
    );
    assert!(!files.contains_key("src/fern/types/reasoning_effort_zero.py"));
    assert_has(
        file(&files, "src/fern/types/metadata.py"),
        "Metadata = typing.Optional[typing.Dict[str, typing.Optional[str]]]",
    );
    assert_has(
        file(&files, "src/fern/types/response_prompt_variables.py"),
        "ResponsePromptVariables = typing.Optional[typing.Dict[str, typing.Optional[ResponsePromptVariablesValue]]]",
    );
    assert_has(
        file(&files, "src/fern/types/output_item.py"),
        "OutputItem = typing.Union[CallOutputResource, CompactionBody]",
    );
    let literals = render(spec, EnumType::Literals);
    assert_has(
        file(&literals, "src/fern/types/reasoning_effort.py"),
        "ReasoningEffort = typing.Union[typing.Literal[\"none\", \"low\", \"high\"], typing.Any]",
    );
}

#[test]
fn length_alternatives_composed_unions_and_mapped_members_lower_as_the_pair_does() {
    let spec = include_str!("support/gap_ledger/unions_lowering.yml");
    let files = render(spec, EnumType::PythonEnums);
    let types = |name: &str| file(&files, &format!("src/fern/types/{name}.py"));
    assert_has(
        types("extent"),
        "    bbox: typing.Optional[typing.List[typing.List[float]]] = None",
    );
    assert_has(
        types("two_level_mixed_all_of_any_of"),
        "TwoLevelMixedAllOfAnyOf = typing.Union[str, int]",
    );
    assert_has(
        types("three_level_mixed_refs"),
        "ThreeLevelMixedRefs = typing.Union[Class1, int]",
    );
    assert_has(
        types("three_level_mixed_one_of_all_of_any_of_zero"),
        "ThreeLevelMixedOneOfAllOfAnyOfZero = typing.Union[str, int]",
    );
    assert_has(
        types("input_hints_value_item"),
        "class InputHintsValueItem_CmtWithSecret(UniversalBaseModel):",
    );
    assert_has(
        types("serialized_role_company_id"),
        "class SerializedRoleCompanyId(enum.StrEnum):",
    );
    assert!(!files
        .keys()
        .any(|path| path.starts_with("src/fern/user/types/")));
    assert_has(
        types("content"),
        "class Content_Array(UniversalBaseModel):\n    value: ContentDirectory\n",
    );
    assert_has(
        types("branch_creation_details"),
        "class BranchCreationDetails_Inherit(Base):",
    );
    let literals = render(spec, EnumType::Literals);
    assert_has(
        file(&literals, "src/fern/types/serialized_role_company_id.py"),
        "SerializedRoleCompanyId = typing.Union[typing.Literal[\"foo\", \"bar\"], typing.Any]",
    );
}
