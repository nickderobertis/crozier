//! In-process twins of the `union-nullable` spec-pool journeys
//! (`crates/crozier-e2e/tests/e2e/spec_pool_union_nullable.rs`, Fern CLI
//! 5.216.0 / fern-python-sdk 5.42.0). The e2e drives the compiled binary,
//! which coverage does not measure; these call the library over the same
//! documents (`tests/support/spec_pool_union_nullable/`) and real temp files,
//! in both enum modes, so the shapes that group fixed count toward the crate's
//! coverage floor.

use std::collections::HashMap;
use std::path::PathBuf;

use crozier::settings::EnumType;
use crozier::{render_files, GenerateArgs};

macro_rules! document {
    ($name:literal) => {
        include_str!(concat!("support/spec_pool_union_nullable/", $name, ".yml"))
    };
}

/// Render `spec` as package `fern` in `enum_type`: path -> contents.
fn render(spec: &str, enum_type: EnumType) -> HashMap<String, String> {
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
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Packaged,
    })
    .unwrap_or_else(|error| panic!("refused: {error}"))
    .into_iter()
    .map(|file| (file.path.to_string_lossy().into_owned(), file.contents))
    .collect()
}

/// Render `spec` in both enum modes, handing each tree to `check`.
fn in_both_modes(spec: &str, check: impl Fn(&HashMap<String, String>)) {
    for mode in [EnumType::PythonEnums, EnumType::Literals] {
        check(&render(spec, mode));
    }
}

fn file<'a>(files: &'a HashMap<String, String>, path: &str) -> &'a str {
    files
        .get(path)
        .unwrap_or_else(|| panic!("no {path} among {:?}", files.keys().collect::<Vec<_>>()))
}

#[track_caller]
fn assert_has(text: &str, needle: &str) {
    assert!(text.contains(needle), "missing {needle:?} in\n{text}");
}

/// The field lines of the class `opener` starts, up to its pydantic config,
/// blank lines and docstrings dropped.
fn class_fields(source: &str, opener: &str) -> Vec<String> {
    let start = source
        .find(opener)
        .unwrap_or_else(|| panic!("no `{opener}` in:\n{source}"));
    let mut in_docstring = false;
    let mut fields = Vec::new();
    for line in source[start..].lines().skip(1) {
        let trimmed = line.trim();
        if trimmed.starts_with("if IS_PYDANTIC_V2") {
            break;
        }
        if trimmed == "\"\"\"" {
            in_docstring = !in_docstring;
            continue;
        }
        if in_docstring || trimmed.is_empty() {
            continue;
        }
        fields.push(trimmed.to_string());
    }
    fields
}

#[test]
fn a_nullable_inline_response_item_stays_optional_in_its_list() {
    in_both_modes(document!("nullable_response_item"), |files| {
        let client = file(files, "src/fern/client.py");
        assert_eq!(
            client
                .matches(") -> typing.List[typing.Optional[GetUsersResponseItem]]:")
                .count(),
            2,
            "{client}"
        );
        assert_eq!(
            client
                .matches(") -> typing.List[GetTeamsResponseItem]:")
                .count(),
            2,
            "{client}"
        );
        assert_has(
            file(files, "src/fern/raw_client.py"),
            "type_=typing.List[typing.Optional[GetUsersResponseItem]]",
        );
    });
}

#[test]
fn a_nullable_sole_allof_ref_property_is_the_optional_component() {
    in_both_modes(document!("nullable_sole_allof_ref"), |files| {
        assert_has(
            file(files, "src/fern/types/get_schedule_response.py"),
            "bills_on: typing.Optional[DateRule] = None",
        );
        let union = file(files, "src/fern/types/budget_detail.py");
        assert_has(union, "from .employee import Employee");
        assert_eq!(
            union
                .matches("owner: typing.Optional[Employee] = None")
                .count(),
            2,
            "{union}"
        );
        for hoisted in [
            "src/fern/types/get_schedule_response_bills_on.py",
            "src/fern/types/budget_base_owner.py",
        ] {
            assert!(!files.contains_key(hoisted), "{hoisted} is not hoisted");
        }
    });
}

#[test]
fn a_union_member_annotating_a_scalar_ref_is_that_alias() {
    in_both_modes(document!("described_scalar_ref_members"), |files| {
        assert_has(
            file(
                files,
                "src/fern/types/add_playlist_video_request_video_id.py",
            ),
            "AddPlaylistVideoRequestVideoId = typing.Union[UuiDv4, VideoId]",
        );
        for hoisted in ["zero", "one"] {
            let path = format!("src/fern/types/add_playlist_video_request_video_id_{hoisted}.py");
            assert!(!files.contains_key(&path), "{path} is not hoisted");
        }
        let client = file(files, "src/fern/client.py");
        assert_eq!(
            client
                .matches("video_id=\"9c9de5e8-0a1e-484a-b099-e80766180a6d\",")
                .count(),
            2,
            "{client}"
        );
    });
}

#[test]
fn a_nullable_pair_around_a_scalar_allof_is_the_optional_alias() {
    in_both_modes(document!("scalar_allof_aliases"), |files| {
        let alias = file(files, "src/fern/types/coin_or_asset_id.py");
        assert_has(alias, "CoinOrAssetId = typing.Optional[AssetId]");
        assert_has(alias, "Asset identifier; null means the native coin");
        assert!(!alias.contains("class "), "{alias}");
        let raw = file(files, "src/fern/raw_client.py");
        assert_eq!(raw.matches("\"asset\": asset,").count(), 2, "{raw}");
        assert!(
            !raw.contains("annotation=typing.Optional[CoinOrAssetId]"),
            "{raw}"
        );
    });
}

#[test]
fn an_any_of_of_patterns_constrains_the_scalar_alias() {
    in_both_modes(document!("scalar_allof_aliases"), |files| {
        let alias = file(files, "src/fern/types/positive_decimal.py");
        assert_has(alias, "PositiveDecimal = str");
        assert_has(alias, "Exact decimal as a string.");
        assert!(!alias.contains("class "), "{alias}");
        assert_has(
            file(files, "src/fern/types/quote.py"),
            "size: typing.Optional[PositiveDecimal] = None",
        );
    });
}

#[test]
fn a_later_allof_member_retypes_a_property_the_union_lends() {
    in_both_modes(document!("branch_property_precedence"), |files| {
        let item = file(files, "src/fern/types/search_response_item.py");
        assert_eq!(
            class_fields(item, "class SearchResponseItem("),
            [
                "title: typing.Optional[str] = None",
                "kind: typing.Optional[SearchResponseItemKind] = pydantic.Field(default=None)",
                "seasons: typing.Optional[int] = None",
                "rank: typing.Optional[int] = None",
            ],
            "{item}"
        );
        assert_has(item, "Content kind discriminator");
    });
}

#[test]
fn own_properties_keep_their_place_typed_by_the_first_branch() {
    in_both_modes(document!("branch_property_precedence"), |files| {
        let summary = file(files, "src/fern/types/chunk_summary.py");
        assert_eq!(
            class_fields(summary, "class ChunkSummary("),
            [
                "chunk: int",
                "provider: ChunkSummaryProvider",
                "feed: ChunkSummaryFeed",
                "size: typing.Optional[int] = None",
            ],
            "{summary}"
        );
        let provider = file(files, "src/fern/types/chunk_summary_provider.py");
        assert!(!provider.contains("\"test\""), "{provider}");
    });
}

#[test]
fn a_variant_leaves_base_restated_fields_to_the_base() {
    in_both_modes(document!("discriminated_base"), |files| {
        let union = file(files, "src/fern/types/constraint.py");
        assert_eq!(
            class_fields(union, "class Constraint_Pattern(Base):"),
            [
                "kind: typing.Literal[\"pattern\"] = \"pattern\"",
                "data: typing.Optional[str] = None",
            ],
            "{union}"
        );
        assert_eq!(
            class_fields(union, "class Constraint_Range(Base):"),
            [
                "kind: typing.Literal[\"range\"] = \"range\"",
                "low: typing.Optional[int] = None",
            ],
            "{union}"
        );
    });
}

#[test]
fn a_subtype_adding_nothing_keeps_the_tag_only_wrapper() {
    in_both_modes(document!("discriminated_base"), |files| {
        let union = file(files, "src/fern/types/field.py");
        let usage = class_fields(union, "class Field_Usage(Base):");
        assert!(
            usage[0].starts_with("field_kind: typing_extensions.Annotated["),
            "{union}"
        );
        assert!(
            !usage.iter().any(|line| line.starts_with("value:")),
            "{union}"
        );
        assert!(!union.contains("update_forward_refs("), "{union}");
        assert_has(
            file(files, "src/fern/types/usage_field.py"),
            "UsageField = Field",
        );
    });
}

#[test]
fn an_allof_parent_of_stripped_variants_drops_their_tag() {
    in_both_modes(document!("stripped_allof_parent"), |files| {
        let basic = file(files, "src/fern/types/basic_line.py");
        assert_eq!(
            class_fields(basic, "class BasicLine("),
            ["quantity: int"],
            "{basic}"
        );
        assert!(
            !file(files, "src/fern/types/sale_basic_line.py").contains("line_type"),
            "the subtype is stripped too"
        );
        assert_has(
            file(files, "src/fern/types/sale_line_detail.py"),
            "line_type: typing.Literal[\"basic\"] = \"basic\"",
        );
    });
}

#[test]
fn an_outer_required_makes_a_variants_inherited_fields_required() {
    in_both_modes(document!("outer_required_variant"), |files| {
        let union = file(files, "src/fern/types/get_token_request.py");
        assert_eq!(
            class_fields(union, "class GetTokenRequest_RefreshToken("),
            [
                "grant_type: typing.Literal[\"refresh_token\"] = \"refresh_token\"",
                "client_id: str",
                "client_secret: str",
                "refresh_token: str",
            ],
            "{union}"
        );
    });
}

#[test]
fn parents_of_overriding_branches_lend_their_fields_after_every_branch() {
    in_both_modes(document!("overriding_branch_parents"), |files| {
        let entry = file(files, "src/fern/types/entry.py");
        assert_eq!(
            class_fields(entry, "class Entry(EntryBase):"),
            [
                "total: typing.Optional[AmountString] = None",
                "lessee: typing.Optional[str] = None",
                "amount: typing.Optional[AmountString] = None",
                "label: typing.Optional[str] = None",
                "asset: typing.Optional[str] = pydantic.Field(default=None)",
                "recipient: typing.Optional[str] = None",
                "miner: typing.Optional[str] = None",
            ],
            "{entry}"
        );
        assert!(!entry.contains("source:"), "{entry}");
    });
}

#[test]
fn a_uuid_path_union_member_is_sent_unconverted() {
    in_both_modes(document!("uuid_path_union"), |files| {
        let raw = file(files, "src/fern/raw_client.py");
        for path in ["videos", "plain"] {
            assert_eq!(
                raw.matches(&format!("f\"{path}/{{encode_path_param(id)}}\""))
                    .count(),
                2,
                "{path}:\n{raw}"
            );
        }
        assert_eq!(
            raw.matches(
                "f\"dated/{encode_path_param(convert_and_respect_annotation_metadata(\
                 object_=id, annotation=GetDatedRequestId, direction='write'))}\""
            )
            .count(),
            2,
            "{raw}"
        );
    });
}
