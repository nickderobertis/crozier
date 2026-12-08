//! The union, discriminator and composition gaps the certified-pair gap ledger
//! measured on unregistered documents (`spike-gap-ledger`, Fern CLI 5.216.0 /
//! fern-python-sdk 5.42.0), each driven through the compiled binary over a
//! small document written for its shapes. Every expected line is the one the
//! certified pair writes for the witness shape the document reproduces.

use std::path::{Path, PathBuf};

use super::crozier;

/// Mistral's moderation `input`: a list of role-discriminated messages or a
/// list of lists of them.
const NESTED_ARRAYS: &str = include_str!("gap_ledger_unions_nested_arrays.yml");
/// infinity's embeddings, Mistral's `AudioChunk` and TokenHub's multipart image
/// edit: binary strings among union alternatives.
const BINARY_ALTERNATIVES: &str = include_str!("gap_ledger_unions_binary_alternatives.yml");
/// airflow, The Blue Alliance, uptimerobot, inspect_ai, epilot, resistant.ai,
/// Mistral and PayPal: map values, nested arrays and tags.
const MAP_VALUES: &str = include_str!("gap_ledger_unions_map_values.yml");
/// WhosAtMyFeeder, HCP Terraform, volt.io, Bosch Rexroth, epilot, Open
/// Finance, TokenHub, OpenAI, Uploadcare, izanami, CrowdStrike and HyperDX:
/// `allOf`, `oneOf` and discriminator compositions.
const COMPOSITIONS: &str = include_str!("gap_ledger_unions_compositions.yml");
/// CrowdStrike's AI Guard `rule-redaction-config`: a union whose last variant
/// and sibling `redaction_type` enum both spell one class.
#[cfg(unix)]
const REDACTION: &str = include_str!("gap_ledger_unions_redaction.yml");
/// The Rebecca API's union query parameter and echopoint's flow nodes.
const QUERY_AND_BASES: &str = include_str!("gap_ledger_unions_query_and_bases.yml");
/// A mapped union over variants extending a base and an extras model.
const INSIGHTS: &str = include_str!("gap_ledger_unions_insights.yml");
/// A `oneOf` selector parent composed into two flattened bodies.
#[cfg(unix)]
const SELECTORS: &str = include_str!("gap_ledger_unions_selectors.yml");

/// The OpenAI responses document's nullable components and its
/// `CompactionBody`, a selector member the pair's plain unions also list.
const NULLABLE_COMPONENTS: &str =
    include_str!("../../../../tests/support/gap_ledger/unions_nullable_components.yml");
/// OGC Moving Features' `bbox`, tonik's `allOf` beside an inline union, Ergo's
/// `InputHints`, entity-manager's `companyId` and `readOnly` body object,
/// fastergh's `ReposGetContentResponse` and xata's `BranchCreationDetails`.
const LOWERING: &str = include_str!("../../../../tests/support/gap_ledger/unions_lowering.yml");

/// Generate `spec` in `mode` into a fresh directory under `dir`.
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

fn read(root: &Path, rel: &str) -> String {
    std::fs::read_to_string(root.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

fn assert_has(text: &str, needle: &str) {
    assert!(text.contains(needle), "missing {needle:?} in:\n{text}");
}

fn assert_lacks(text: &str, needle: &str) {
    assert!(!text.contains(needle), "unexpected {needle:?} in:\n{text}");
}

#[test]
fn an_array_of_arrays_of_discriminated_items_keeps_its_tagged_leaf() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), NESTED_ARRAYS, "python-enums");
    let input = read(
        &out,
        "src/fern/classifiers/types/chat_moderation_request_input.py",
    );
    assert_has(
        &input,
        "typing.List[ChatModerationRequestInputZeroItem], typing.List[typing.List[ChatModerationRequestInputOneItemItem]]",
    );
    let leaf = read(
        &out,
        "src/fern/classifiers/types/chat_moderation_request_input_one_item_item.py",
    );
    assert_has(
        &leaf,
        "class ChatModerationRequestInputOneItemItem_System(UniversalBaseModel):",
    );
    assert_has(
        &leaf,
        "class ChatModerationRequestInputOneItemItem_User(UniversalBaseModel):",
    );
    assert_has(&leaf, "pydantic.Field(discriminator=\"role\")");
    let root = read(&out, "src/fern/__init__.py");
    assert_has(
        &root,
        "\"ChatModerationRequestInputOneItemItem_User\": \".classifiers\",",
    );
}

#[test]
fn binary_and_same_type_alternatives_convert_as_the_pair_reads_them() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), BINARY_ALTERNATIVES, "python-enums");
    let types = out.join("src/fern/types");
    // A binary string among JSON alternatives is the `str` it is declared as.
    assert_has(
        &read(&types, "embedding_object_embedding.py"),
        "EmbeddingObjectEmbedding = typing.Union[typing.List[float], str, typing.List[typing.List[float]]]",
    );
    assert_has(
        &read(&types, "edit_request_image.py"),
        "EditRequestImage = typing.Union[str, typing.List[str]]",
    );
    // A string-or-binary union collapses onto its last alternative, `bytes`.
    let chunk = read(&types, "audio_chunk.py");
    assert_has(&chunk, "    input_audio: bytes\n");
    assert!(!types.join("audio_chunk_input_audio.py").exists());
    // Element alternatives that all convert to `str` are `str`, nothing hoisted.
    assert_has(
        &read(&types, "audio_input_input.py"),
        "AudioInputInput = typing.Union[typing.List[str], str]",
    );
    assert!(!types.join("audio_input_input_zero_item.py").exists());
    // The documented call still binds: `image` is a parameter and the example a
    // `str`, as the alias now declares.
    let client = read(&out, "src/fern/client.py");
    assert_has(&client, "image: EditRequestImage,");
    assert_has(&client, "image=\"image\",");
}

#[test]
fn map_values_beside_null_and_nested_unions_lower_as_the_pair_does() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), MAP_VALUES, "python-enums");
    let types = out.join("src/fern/types");
    let collection = read(&types, "collection.py");
    for line in [
        "    expressions: typing.Optional[typing.Dict[str, typing.Optional[CollectionExpressionsValue]]] = None\n",
        "    tagged: typing.Optional[typing.Dict[str, typing.Optional[CollectionTaggedValue]]] = None\n",
        "    headers: typing.Optional[typing.Dict[str, typing.Optional[CollectionHeadersValue]]] = None\n",
        "    team_data: typing.Optional[typing.Dict[str, typing.Optional[CollectionTeamDataValue]]] = None\n",
        "    cells: typing.Optional[typing.List[typing.List[typing.Optional[CollectionCellsItemItem]]]] = None\n",
        "    integrations: typing.Optional[typing.List[Alias]] = None\n",
    ] {
        assert_has(&collection, line);
    }
    // One composition beside `null` is that composition: no `…ValueZero`.
    let expressions = read(&types, "collection_expressions_value.py");
    assert_has(
        &expressions,
        "class CollectionExpressionsValue_Alias(UniversalBaseModel):",
    );
    assert!(!types.join("collection_expressions_value_zero.py").exists());
    assert!(!types.join("collection_tagged_value_zero.py").exists());
    assert_has(
        &read(&types, "collection_headers_value.py"),
        "CollectionHeadersValue = typing.Union[str, float]",
    );
    assert_has(
        &read(&types, "collection_team_data_value.py"),
        "class CollectionTeamDataValue(UniversalBaseModel):\n    wins: int\n",
    );
    // A map of an inline enum among union members is the enum `…Value`.
    assert_has(
        &read(&types, "collection_scales_value.py"),
        "typing.Dict[str, CollectionScalesValueTwoValue]",
    );
    assert_has(
        &read(&types, "collection_scales_value_two_value.py"),
        "class CollectionScalesValueTwoValue(enum.StrEnum):",
    );
    // A map of arrays of an inline union names the element `…Item`.
    assert_has(
        &read(&types, "collection_filter.py"),
        "typing.Dict[str, typing.List[CollectionFilterOneValueItem]]",
    );
    assert_has(
        &read(&types, "collection_filter_one_value_item.py"),
        "CollectionFilterOneValueItem = typing.Union[str, Condition]",
    );
    // A `$ref` with a sibling discriminator is the reference.
    assert!(!types.join("collection_integrations_item.py").exists());
    // A digit-leading tag keeps its digit after the union's prefix.
    assert_has(
        &read(&types, "details.py"),
        "class Details_3DsCardsNotSupported(UniversalBaseModel):",
    );
    // A response map of a `$ref` beside `null` is that reference, optional.
    let client = read(&out, "src/fern/event/client.py");
    assert_has(&client, ") -> typing.Dict[str, typing.Optional[Status]]:");
    assert!(!out.join("src/fern/event/types").exists());
}

#[test]
fn response_and_body_compositions_lower_as_the_pair_does() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), COMPOSITIONS, "python-enums");
    let types = out.join("src/fern/types");
    let client = read(&out, "src/fern/client.py");
    // A `type: array` beside a composition of arrays is the declared array.
    assert_has(&client, ") -> typing.List[GetEventsResponseItem]:");
    assert_has(
        &read(&types, "get_events_response_item.py"),
        "GetEventsResponseItem = typing.Union[Cat, Dog]",
    );
    assert!(!types.join("get_events_response.py").exists());
    // An `allOf` annotating one object `$ref` is a flat, documented copy.
    assert_has(
        &read(&types, "get_account_response.py"),
        "class GetAccountResponse(UniversalBaseModel):\n    \"\"\"\n    The account envelope.\n    \"\"\"\n\n    data: typing.Optional[str] = None\n",
    );
    // An inline `allOf` composing a union lends the branches' properties.
    let item = read(&types, "list_beneficiaries_response_item.py");
    assert_has(&item, "    iban: typing.Optional[str] = None\n");
    assert_has(&item, "    sort_code: typing.Optional[str] = None\n");
    // A one-member `oneOf` of an `allOf` object is flattened into keywords, and
    // the documented call names only parameters of the method.
    assert_has(
        &client,
        "        action: str,\n        address: typing.Optional[str] = OMIT,\n",
    );
    assert_has(
        &client,
        "        client.create_task(\n            action=\"action\",\n        )\n",
    );
    assert_lacks(&client, "request: OneOfTask");
    // A body redeclaring its base's property keeps the model that member
    // hoists in `types` (epilot); one only the body declares moves it to the
    // tag's package (netgsm).
    let flows = read(&out, "src/fern/flows/client.py");
    assert_has(
        &flows,
        "from ..types.create_flow_closing_reasons_item import CreateFlowClosingReasonsItem",
    );
    assert!(types.join("create_flow_closing_reasons_item.py").exists());
    assert!(!out.join("src/fern/flows/types").exists());
    assert!(out
        .join("src/fern/sends/types/send_request_messages_item.py")
        .exists());
    assert!(!types.join("send_request_messages_item.py").exists());
}

#[test]
fn component_compositions_lower_as_the_pair_does() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), COMPOSITIONS, "python-enums");
    let types = out.join("src/fern/types");
    // An annotated string-enum `$ref` is an enum, not a subclass of one.
    let frequency = read(&types, "application_frequency.py");
    assert_has(
        &frequency,
        "class ApplicationFrequency(enum.StrEnum):\n    \"\"\"\n    How often it applies.\n    \"\"\"\n\n    DAILY = \"DAILY\"\n",
    );
    // A bare `const` is no tag: the union stays plain and the models keep it.
    assert_has(
        &read(&types, "survey_questions_item.py"),
        "SurveyQuestionsItem = typing.Union[Choice, Score]",
    );
    assert_has(&read(&types, "choice.py"), "    type: ChoiceType\n");
    assert!(types.join("score_type.py").exists());
    // An unmapped selector over members repeating a tag is a plain union.
    assert_has(
        &read(&types, "item.py"),
        "Item = typing.Union[InputMessage, OutputMessage, ToolCall]",
    );
    assert_has(
        &read(&types, "output_message.py"),
        "    type: typing.Optional[OutputMessageType] = None\n",
    );
    // `type: array` beside an `allOf` of objects is the array.
    assert_has(
        &read(&types, "upload.py"),
        "    files: typing.Optional[typing.List[typing.Any]] = None\n",
    );
    assert!(!types.join("upload_files.py").exists());
    // The branches' bases lend their properties after every `allOf` member.
    assert_has(
        &read(&types, "feature_with_activation.py"),
        "    script: typing.Optional[str] = None\n    percentage: typing.Optional[int] = None\n    active: typing.Optional[bool] = None\n    id: typing.Optional[str] = None\n    enabled: typing.Optional[bool] = None\n",
    );
    // A union component's sibling properties declare their types.
    assert_has(
        &read(&types, "redaction_config_hash.py"),
        "    hash_type: typing.Optional[RedactionConfigHashHashType] = None\n",
    );
    assert!(types.join("redaction_config_hash_hash_type.py").exists());
    assert!(types.join("redaction_config_partial_masking.py").exists());
    assert_has(
        &read(&out, "src/fern/__init__.py"),
        "\"RedactionConfigHash\",",
    );
    // A variant mapped to a nested discriminated union carries no docstring.
    let tile = read(&types, "tile_config.py");
    let line = &tile[tile.find("class TileConfig_Line").expect("TileConfig_Line")..];
    assert!(
        line.starts_with(
            "class TileConfig_Line(UniversalBaseModel):\n    value: LineChartConfig\n"
        ),
        "{line}"
    );
}

#[test]
fn a_required_enum_union_query_parameter_converts_and_a_shared_base_drops_the_tag() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), QUERY_AND_BASES, "python-enums");
    let raw = read(&out, "src/fern/raw_client.py");
    // A required union with a string-enum member is converted; an optional one
    // goes raw, as speech-ai-forge's `no_cache` does in its golden.
    assert_has(
        &raw,
        "                \"admin_id\": convert_and_respect_annotation_metadata(\n                    object_=admin_id, annotation=GetUsageRequestAdminId, direction=\"write\"\n                ),\n",
    );
    assert_has(&raw, "                \"no_cache\": no_cache,\n");
    // The mapped union's shared base declares no discriminant of its own.
    let base = read(&out, "src/fern/types/base_flow_node.py");
    assert_has(
        &base,
        "class BaseFlowNode(UniversalBaseModel):\n    id: str\n\n",
    );
    assert_lacks(&base, "    type:");
}

/// Run the real `crozier compare` of `spec` (python-enums) against a copy of
/// `reference`, returning the JSON report and the exit code.
#[cfg(unix)]
fn compare_against(spec: &str, reference: &Path) -> (serde_json::Value, i32) {
    let temp = tempfile::tempdir().expect("config tempdir");
    std::fs::write(temp.path().join("openapi.yml"), spec).expect("write spec");
    let quote = |path: &Path| format!("'{}'", path.display().to_string().replace('\'', "'\\''"));
    std::fs::write(
        temp.path().join("crozier.yml"),
        format!(
            "reference:\n  command: {}\ngenerators:\n  python:\n    spec: ./openapi.yml\n    output: ./sdk\n    enum-type: python-enums\n    package-name: fern\n",
            serde_json::to_string(&format!("cp -R {}/. \"$CROZIER_REFERENCE_OUTPUT\"", quote(reference)))
                .expect("quote"),
        ),
    )
    .expect("write config");
    let output = super::crozier_clean_env()
        .current_dir(temp.path())
        .args(["compare", "--json", "-", "crozier.yml"])
        .output()
        .expect("crozier compare runs");
    let report = serde_json::from_slice(&output.stdout).unwrap_or_else(|error| {
        panic!(
            "no JSON report ({error}): {}",
            String::from_utf8_lossy(&output.stderr)
        )
    });
    (report, output.status.code().unwrap_or(-1))
}

/// `colliding-component-own-class` over a union variant its component's
/// sibling enum property also names, through the real `crozier compare`: where
/// the reference's module holds the property's enum (as the certified pair's
/// does, losing the `fpe` variant), crozier's variant model is that departure
/// and the SDK matches; a reference differing anywhere else is a mismatch.
#[cfg(unix)]
#[test]
fn a_variant_named_as_its_sibling_enum_property_is_the_colliding_class_departure() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), REDACTION, "python-enums");
    let module = "src/fern/types/rule_redaction_config_redaction_type.py";
    assert_has(
        &read(&out, module),
        "class RuleRedactionConfigRedactionType(UniversalBaseModel):",
    );
    let reference = dir.path().join("reference");
    super::copy_dir(&out, &reference);
    std::fs::write(
        reference.join(module),
        "import typing\n\nfrom ..core import enum\n\nT_Result = typing.TypeVar(\"T_Result\")\n\n\nclass RuleRedactionConfigRedactionType(enum.StrEnum):\n    MASK = \"mask\"\n    REPLACEMENT = \"replacement\"\n    FPE = \"fpe\"\n",
    )
    .expect("the reference's enum module");
    let (report, code) = compare_against(REDACTION, &reference);
    let result = &report["results"][0];
    assert_eq!(result["status"], "matched", "{report:#}");
    assert_eq!(code, 0, "{report:#}");
    assert!(
        result["comparison"]["departures"]
            .as_array()
            .expect("departures")
            .iter()
            .any(
                |departure| departure["id"] == "colliding-component-own-class"
                    && departure["file"] == module
            ),
        "{report:#}"
    );
    let union = reference.join("src/fern/types/rule_redaction_config.py");
    let text = std::fs::read_to_string(&union).expect("union module");
    std::fs::write(
        &union,
        text.replace("RuleRedactionConfigOne,", "RuleRedactionConfigTwo,"),
    )
    .expect("tamper");
    let (report, code) = compare_against(REDACTION, &reference);
    assert_eq!(report["results"][0]["status"], "mismatched", "{report:#}");
    assert_ne!(code, 0);
}

/// ChirpStack's `EAPTLSConfig` flattens its discriminator base, a sibling
/// model and a last member restating the tag: the certified pair writes the
/// required fields first, then the sibling's, and the tag at its last
/// declaration, typed as the base declares it.
#[test]
fn a_restated_base_discriminant_sits_at_its_last_declaration() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), INSIGHTS, "python-enums");
    let config = read(&out, "src/fern/types/eap_tls_config.py");
    let order: Vec<&str> = config
        .lines()
        .filter_map(|line| {
            line.strip_prefix("    ")?
                .split_once(':')
                .map(|(name, _)| name)
        })
        .filter(|name| *name != "else" && name.chars().all(|c| c == '_' || c.is_ascii_lowercase()))
        .collect();
    assert_eq!(
        order,
        ["ca", "identity", "anonymous_identity", "config_type"],
        "{config}"
    );
    assert_has(&config, "typing.Optional[AuthMethodTypes]");
}

/// Remove every line of the reference file `rel` that contains `needle`.
#[cfg(unix)]
fn drop_lines(reference: &Path, rel: &str, needle: &str) {
    let text = read(reference, rel);
    let kept: Vec<&str> = text
        .split_inclusive('\n')
        .filter(|line| !line.contains(needle))
        .collect();
    std::fs::write(reference.join(rel), kept.concat()).expect("rewrite reference file");
}

/// The Blue Alliance's `InsightV2_Clubs` extends both its base and its extras
/// model, as the certified pair declares it, and keeps the base's declared
/// `category` enum: through the real `crozier compare`, a reference without
/// that field, its enum module or its exports (the pair's) matches under
/// `discriminated-base-enum-kept`, and one differing elsewhere does not.
#[cfg(unix)]
#[test]
fn a_variant_extending_its_base_and_extras_keeps_the_bases_declared_enum() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), INSIGHTS, "python-enums");
    assert_has(
        &read(&out, "src/fern/types/insight_clubs.py"),
        "class InsightClubs(InsightBase, InsightClubsExtras):",
    );
    let base = read(&out, "src/fern/types/insight_base.py");
    assert_has(
        &base,
        "    category: InsightBaseCategory = pydantic.Field()",
    );
    let reference = dir.path().join("reference");
    super::copy_dir(&out, &reference);
    std::fs::remove_file(reference.join("src/fern/types/insight_base_category.py"))
        .expect("drop the enum module");
    std::fs::write(
        reference.join("src/fern/types/insight_base.py"),
        base.replace("from .insight_base_category import InsightBaseCategory\n", "")
            .replace(
                "    category: InsightBaseCategory = pydantic.Field()\n    \"\"\"\n    The insight's kind.\n    \"\"\"\n",
                "",
            ),
    )
    .expect("the pair's base");
    for init in ["src/fern/__init__.py", "src/fern/types/__init__.py"] {
        drop_lines(&reference, init, "InsightBaseCategory");
    }
    let (report, code) = compare_against(INSIGHTS, &reference);
    let result = &report["results"][0];
    assert_eq!(result["status"], "matched", "{report:#}");
    assert_eq!(code, 0, "{report:#}");
    let departures = result["comparison"]["departures"]
        .as_array()
        .expect("departures");
    for file in [
        "src/fern/types/insight_base.py",
        "src/fern/types/insight_base_category.py",
        "src/fern/types/__init__.py",
    ] {
        assert!(
            departures.iter().any(
                |departure| departure["id"] == "discriminated-base-enum-kept"
                    && departure["file"] == file
            ),
            "{file}: {report:#}"
        );
    }
    let extras = reference.join("src/fern/types/insight_clubs_extras.py");
    let text = std::fs::read_to_string(&extras).expect("extras module");
    std::fs::write(&extras, text.replace("data: str", "data: int")).expect("tamper");
    let (report, code) = compare_against(INSIGHTS, &reference);
    assert_eq!(report["results"][0]["status"], "mismatched", "{report:#}");
    assert_ne!(code, 0);
}

/// The multisig selector's two properties stay optional keyword arguments,
/// documented and sent, where the certified pair's methods drop them and so
/// cannot send the selector the schema's `oneOf` requires (manager ruling
/// g3): through the real `crozier compare`, the pair's shape — the same
/// document with the selector's properties gone, its one-line calls included
/// — matches under `required-selector-body-arguments`, and a reference
/// differing elsewhere does not.
#[cfg(unix)]
#[test]
fn a_required_selectors_properties_stay_arguments_as_the_selector_departure() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), SELECTORS, "python-enums");
    let client = read(&out, "src/fern/multisig/client.py");
    assert_has(
        &client,
        "        multisig_account_id: typing.Optional[str] = OMIT,\n",
    );
    assert_has(
        &read(&out, "src/fern/multisig/raw_client.py"),
        "\"multisig_account_id\": multisig_account_id,",
    );
    // The pair's methods: the document with the selector's properties gone.
    let pair_spec = SELECTORS.replace(
        "      properties:\n        multisig_account_alias:\n          type: string\n          description: Stable multisig alias.\n        multisig_account_id:\n          type: string\n          description: Active concrete multisig account id.\n",
        "",
    );
    assert_ne!(pair_spec, SELECTORS);
    let pair_dir = dir.path().join("pair");
    std::fs::create_dir(&pair_dir).expect("pair dir");
    let reference = generate(&pair_dir, &pair_spec, "python-enums");
    let selector = "src/fern/types/multisig_account_selector.py";
    std::fs::write(reference.join(selector), read(&out, selector)).expect("the selector model");
    assert_has(
        &read(&reference, "src/fern/multisig/client.py"),
        "instructions_hash=instructions_hash, proposal_id=proposal_id, request_options=request_options",
    );
    let (report, code) = compare_against(SELECTORS, &reference);
    let result = &report["results"][0];
    assert_eq!(result["status"], "matched", "{report:#}");
    assert_eq!(code, 0, "{report:#}");
    let departures = result["comparison"]["departures"]
        .as_array()
        .expect("departures");
    for file in [
        "src/fern/multisig/client.py",
        "src/fern/multisig/raw_client.py",
        "reference.md",
    ] {
        assert!(
            departures.iter().any(|departure| departure["id"]
                == "required-selector-body-arguments"
                && departure["file"] == file),
            "{file}: {report:#}"
        );
    }
    drop_lines(
        &reference,
        "src/fern/multisig/raw_client.py",
        "\"signature_b64\": signature_b64,",
    );
    let (report, code) = compare_against(SELECTORS, &reference);
    assert_eq!(report["results"][0]["status"], "mismatched", "{report:#}");
    assert_ne!(code, 0);
}

/// A property composing `allOf: [$ref Union, {extra}]` lends every branch's
/// own properties, and its branches' `$ref` bases only a property each of them
/// declares. izanami's `LegacyFeature` branches all extend `LegacyFeatureBase`,
/// whose `id` the certified model carries last; fireblocks'
/// `FiatPaymentInstruction` branches extend each their own capability (`asset`,
/// `transferMethod`) or none, and its `OnRampPaymentInstructions` carries
/// neither.
const BRANCH_BASES: &str = "\
openapi: 3.1.0
info: {title: Ramps, version: '1'}
paths:
  /ramps:
    get:
      operationId: get_ramp
      tags: [ramps]
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '#/components/schemas/Ramp'}
components:
  schemas:
    Ramp:
      type: object
      properties:
        paymentInstructions:
          allOf:
            - {$ref: '#/components/schemas/FiatPaymentInstruction'}
            - {type: object, properties: {referenceId: {type: string}}}
        feature:
          allOf:
            - {$ref: '#/components/schemas/Feature'}
            - {type: object, properties: {active: {type: boolean}}}
    FiatPaymentInstruction:
      oneOf:
        - {$ref: '#/components/schemas/IbanAddress'}
        - {$ref: '#/components/schemas/PixAddress'}
    IbanAddress:
      allOf:
        - {$ref: '#/components/schemas/IbanCapability'}
        - {type: object, properties: {iban: {type: string}}}
    IbanCapability:
      type: object
      required: [asset]
      properties:
        asset: {type: string}
    PixAddress:
      type: object
      properties:
        pixKey: {type: string}
    Feature:
      oneOf:
        - {$ref: '#/components/schemas/PercentageFeature'}
        - {$ref: '#/components/schemas/ScriptFeature'}
    FeatureBase:
      type: object
      properties:
        id: {type: string}
    PercentageFeature:
      allOf:
        - {$ref: '#/components/schemas/FeatureBase'}
        - {type: object, properties: {percentage: {type: number}}}
    ScriptFeature:
      allOf:
        - {$ref: '#/components/schemas/FeatureBase'}
        - {type: object, properties: {script: {type: string}}}
";

#[test]
fn a_composed_union_lends_only_the_base_properties_every_branch_extends() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), BRANCH_BASES, "python-enums");
    let instructions = read(&out, "src/fern/types/ramp_payment_instructions.py");
    assert_has(&instructions, "    iban: typing.Optional[str] = None\n");
    assert_has(&instructions, "    pix_key: typing_extensions.Annotated[");
    assert_lacks(&instructions, "asset");
    let feature = read(&out, "src/fern/types/ramp_feature.py");
    assert_has(&feature, "    id: typing.Optional[str] = None\n");
}

#[test]
fn a_sole_member_beside_null_is_the_component_and_a_plain_unions_member_keeps_its_tag() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), NULLABLE_COMPONENTS, "python-enums");
    let types = out.join("src/fern/types");
    // A lone string enum beside `null` is the enum, under the member's
    // description, with no `…Zero`.
    let effort = read(&types, "reasoning_effort.py");
    assert_has(&effort, "class ReasoningEffort(enum.StrEnum):");
    assert_has(&effort, "    Constrains effort on reasoning.\n");
    assert!(!types.join("reasoning_effort_zero.py").exists());
    // An object beside `null` requiring nothing is the model itself.
    let options = read(&types, "response_stream_options.py");
    assert_has(&options, "class ResponseStreamOptions(UniversalBaseModel):");
    assert_has(
        &options,
        "    include_obfuscation: typing.Optional[bool] = pydantic.Field(default=None)",
    );
    assert!(!types
        .join("response_stream_options_include_obfuscation.py")
        .exists());
    // A map beside `null` has optional values, any value, is documented by the
    // map, and names an inline value `{Name}Value`.
    let metadata = read(&types, "metadata.py");
    assert_has(
        &metadata,
        "Metadata = typing.Optional[typing.Dict[str, typing.Optional[str]]]\n\"\"\"\nSet of 16 key-value pairs attached to an object.\n\"\"\"",
    );
    let variables = read(&types, "response_prompt_variables.py");
    assert_has(
        &variables,
        "ResponsePromptVariables = typing.Optional[typing.Dict[str, typing.Optional[ResponsePromptVariablesValue]]]\n\"\"\"\nValues substituted into the prompt.\n\"\"\"",
    );
    assert!(types.join("response_prompt_variables_value.py").exists());
    assert!(!types
        .join("response_prompt_variables_zero_value.py")
        .exists());
    // `OutputItem` reads no tag off `CallOutputResource`'s own `allOf` member, so
    // it stays a plain union and `CompactionBody` keeps the `type` that
    // `ItemField`'s selector would otherwise consume.
    assert_has(
        &read(&types, "output_item.py"),
        "OutputItem = typing.Union[CallOutputResource, CompactionBody]",
    );
    let compaction = read(&types, "compaction_body.py");
    assert_has(
        &compaction,
        "    type: CompactionBodyType = pydantic.Field()",
    );
    assert_has(
        &read(&types, "item_field.py"),
        "class ItemField_Message(UniversalBaseModel):",
    );
    assert_lacks(&read(&types, "message.py"), "    type:");

    let out = generate(dir.path(), NULLABLE_COMPONENTS, "literals");
    assert_has(
        &read(&out.join("src/fern/types"), "reasoning_effort.py"),
        "ReasoningEffort = typing.Union[typing.Literal[\"none\", \"low\", \"high\"], typing.Any]",
    );
}

#[test]
fn length_alternatives_composed_unions_and_mapped_members_lower_as_the_pair_does() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), LOWERING, "python-enums");
    let types = out.join("src/fern/types");
    // An array whose alternatives only bound its length is that array.
    assert_has(
        &read(&types, "extent.py"),
        "    bbox: typing.Optional[typing.List[typing.List[float]]] = None",
    );
    assert!(!types.join("extent_bbox_item.py").exists());
    // An `allOf` holding an inline union with a scalar alternative is that
    // union, the object member dropped, a `$ref` to such a union too, and a
    // `oneOf` member of that shape its hoisted `…Zero` alias.
    assert_has(
        &read(&types, "two_level_mixed_all_of_any_of.py"),
        "TwoLevelMixedAllOfAnyOf = typing.Union[str, int]",
    );
    assert_has(
        &read(&types, "three_level_mixed_refs.py"),
        "ThreeLevelMixedRefs = typing.Union[Class1, int]",
    );
    assert_has(
        &read(&types, "three_level_mixed_one_of_all_of_any_of_zero.py"),
        "ThreeLevelMixedOneOfAllOfAnyOfZero = typing.Union[str, int]",
    );
    // A map's array items under a mapped selector are its discriminated union.
    assert_has(
        &read(&types, "input_hints_value_item.py"),
        "class InputHintsValueItem_CmtWithSecret(UniversalBaseModel):",
    );
    // A property's `oneOf` of one-value string enums is one enum.
    assert_has(
        &read(&types, "serialized_role_company_id.py"),
        "class SerializedRoleCompanyId(enum.StrEnum):",
    );
    assert!(!types.join("serialized_role_company_id_zero.py").exists());
    // A dropped body's `readOnly` inline object hoists no orphan model.
    assert!(!out.join("src/fern/user/types").exists());
    assert_lacks(&read(&out, "src/fern/__init__.py"), "PartialUserConnection");
    // A mapped member that is an array component is wrapped in `value`.
    let content = read(&types, "content.py");
    assert_has(
        &content,
        "class Content_Array(UniversalBaseModel):\n    value: ContentDirectory\n    type: typing.Literal[\"array\"] = \"array\"\n",
    );
    assert_has(&content, "pydantic.ConfigDict(frozen=True)");
    // Properties beside mapped `$ref` members are the wrappers' `Base`, worked
    // after the member's own fields in the docstring and before them in the
    // reference.
    let details = read(&types, "branch_creation_details.py");
    assert_has(
        &details,
        "class Base(UniversalBaseModel):\n    name: str = pydantic.Field()",
    );
    assert_has(&details, "class BranchCreationDetails_Inherit(Base):");
    assert_has(
        &read(&out, "src/fern/branches/client.py"),
        "request=BranchCreationDetails_Inherit(\n                parent_id=\"parentID\",\n                name=\"string\",\n            ),",
    );
    assert_has(
        &read(&out, "reference.md"),
        "request=BranchCreationDetails_Inherit(\n        name=\"string\",\n        parent_id=\"parentID\",\n    ),",
    );

    let out = generate(dir.path(), LOWERING, "literals");
    assert_has(
        &read(&out.join("src/fern/types"), "serialized_role_company_id.py"),
        "SerializedRoleCompanyId = typing.Union[typing.Literal[\"foo\", \"bar\"], typing.Any]",
    );
}

sdk_env_full_schema!("gap_ledger_unions.rs";
    an_array_of_arrays_of_discriminated_items_keeps_its_tagged_leaf,
    binary_and_same_type_alternatives_convert_as_the_pair_reads_them,
    map_values_beside_null_and_nested_unions_lower_as_the_pair_does,
    response_and_body_compositions_lower_as_the_pair_does,
    component_compositions_lower_as_the_pair_does,
    a_required_enum_union_query_parameter_converts_and_a_shared_base_drops_the_tag,
    // Known defect, emitted by the certified pair too: the first variant is built without the property its parent requires.
    #[cfg(unix)]
    a_variant_named_as_its_sibling_enum_property_is_the_colliding_class_departure [
        "POST /rules": "'redaction_type' is a required property",
    ],
    a_restated_base_discriminant_sits_at_its_last_declaration,
    #[cfg(unix)]
    a_variant_extending_its_base_and_extras_keeps_the_bases_declared_enum,
    #[cfg(unix)]
    // Known defect: each body composes the selector, which requires one of
    // its two properties, with a closed object that admits neither, so no
    // value satisfies it. crozier's calls send the selector's property (a
    // value crozier alone writes, under `required-selector-body-arguments`);
    // the pair's shape, which this journey also generates, sends none.
    a_required_selectors_properties_stay_arguments_as_the_selector_departure [
        "POST /multisig/approve": "Additional properties are not allowed ('signer_account_id' was unexpected)",
        "POST /multisig/proposal": "Additional properties are not allowed ('multisig_account_id' was unexpected)",
        "POST /multisig/proposal": "{} is not valid under any of the given schemas",
    ],
    a_composed_union_lends_only_the_base_properties_every_branch_extends,
    a_sole_member_beside_null_is_the_component_and_a_plain_unions_member_keeps_its_tag,
    length_alternatives_composed_unions_and_mapped_members_lower_as_the_pair_does,
);
