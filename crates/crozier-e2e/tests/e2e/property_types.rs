//! What a property, a list item, a map value or a response is typed, and when
//! each is nullable or named, as the certified pair (Fern CLI 5.216.0 /
//! fern-python-sdk 5.42.0) writes it for the shapes the downloaded specs showed.
//! Every cause sits in one document written for them, `property_types.yml`,
//! whose comments name the schemas each cause owns; a test names the causes it
//! holds by their `docs/byte-match-ledger-measurements/causes.tsv` names. The
//! document compares clean with the pair's own tree in both enum modes.

use std::path::{Path, PathBuf};

use super::crozier;

const ORCHARD_OFFICE: &str = include_str!("property_types.yml");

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

fn in_both_modes(check: impl Fn(&Path)) {
    // The enum beside a type JSON Schema lacks: no value satisfies `chosenTint`.
    crate::full_schema::unsatisfiable(&["POST /swatches"]);
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        check(&generate(dir.path(), ORCHARD_OFFICE, mode).join("src/fern"));
    }
}

/// A module's source on one line with each run of whitespace as one space and
/// none inside brackets, so an assertion reads the same however ruff wraps it.
fn flat(package: &Path, rel: &str) -> String {
    let source =
        std::fs::read_to_string(package.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"));
    source
        .split_whitespace()
        .collect::<Vec<_>>()
        .join(" ")
        .replace("[ ", "[")
        .replace(", ]", "]")
        .replace(" ]", "]")
        .replace("( ", "(")
        .replace(", )", ")")
        .replace(" )", ")")
}

/// Assert that the module declares each of `declarations`, in that order.
fn declares(package: &Path, rel: &str, declarations: &[&str]) {
    let source = flat(package, rel);
    let mut rest = source.as_str();
    for declaration in declarations {
        let at = rest
            .find(declaration)
            .unwrap_or_else(|| panic!("{rel} declares no `{declaration}` there:\n{source}"));
        rest = &rest[at + declaration.len()..];
    }
}

fn is_absent(package: &Path, rel: &str) {
    assert!(!package.join(rel).exists(), "{rel} is written");
}

/// `annotated-sole-ref-array-item`, `typed-sole-ref-array-item` and
/// `response-array-item-sole-allof-ref-copied`: an element composing one `$ref`
/// is that component, optional where the element is nullable, in a property, an
/// array component, a body and a response.
#[test]
fn an_element_naming_one_component_is_that_component() {
    in_both_modes(|package| {
        declares(
            package,
            "types/transfer.py",
            &[
                "described: typing.Optional[typing.List[Label]] = None",
                "typing.Optional[typing.List[Label]], FieldMetadata(alias=\"readOnlyItems\")",
                "typed: typing.Optional[typing.List[Label]] = None",
                "typing.Optional[typing.List[typing.Optional[Label]]], FieldMetadata(alias=\"nullableItems\")",
            ],
        );
        for (module, alias) in [
            (
                "described_labels",
                "DescribedLabels = typing.List[Label] \"\"\" The labels. \"\"\"",
            ),
            ("typed_labels", "TypedLabels = typing.List[Label]"),
            (
                "nullable_labels",
                "NullableLabels = typing.List[typing.Optional[Label]]",
            ),
        ] {
            declares(package, &format!("types/{module}.py"), &[alias]);
        }
        declares(
            package,
            "crates/client.py",
            &[
                " labels: typing.Optional[typing.Sequence[Label]] = OMIT",
                "bare_labels: typing.Optional[typing.Sequence[Label]] = OMIT",
                "typed_labels: typing.Optional[typing.Sequence[Label]] = OMIT",
                "nullable_labels: typing.Optional[typing.Sequence[typing.Optional[Label]]] = OMIT",
            ],
        );
        declares(
            package,
            "crates/types/create_crate_response.py",
            &["labels: typing.Optional[typing.List[Label]] = None"],
        );
        let labels = flat(package, "labels/client.py");
        assert_eq!(
            labels.matches(") -> typing.List[Label]:").count(),
            6,
            "three operations, sync and async:\n{labels}"
        );
        for copy in ["labels/types", "types/transfer_described_item.py"] {
            is_absent(package, copy);
        }
    });
}

/// `inline-body-sole-ref-union-property`,
/// `inline-nullable-sole-ref-union-property` and
/// `inline-described-sole-ref-union-property`: a property of an inline body or
/// response offering one `$ref` is that component, with no alias of its own.
#[test]
fn a_lone_reference_alternative_is_the_component() {
    in_both_modes(|package| {
        declares(
            package,
            "crates/client.py",
            &[
                "grower: typing.Optional[Grower] = OMIT",
                "picker: typing.Optional[Grower] = OMIT",
            ],
        );
        declares(
            package,
            "crates/types/create_crate_response.py",
            &[
                "typing.Optional[Grower], FieldMetadata(alias=\"newCrate\")",
                "stats: typing.Optional[Label] = pydantic.Field(default=None) \"\"\" The crate's figures. \"\"\"",
            ],
        );
        for alias in [
            "create_crate_request_grower",
            "create_crate_request_picker",
            "create_crate_response_new_crate",
            "create_crate_response_stats",
        ] {
            is_absent(package, &format!("crates/types/{alias}.py"));
        }
    });
}

/// `inline-open-map-with-alternatives-is-map`: `additionalProperties: true` wins
/// over the `oneOf` beside it.
#[test]
fn an_open_map_beside_alternatives_is_the_map() {
    in_both_modes(|package| {
        declares(
            package,
            "crates/types/create_crate_response.py",
            &["data: typing.Optional[typing.Dict[str, typing.Any]] = None"],
        );
        is_absent(package, "crates/types/create_crate_response_data.py");
    });
}

/// `array-of-map-multi-type-value-alias`, `array-of-map-inline-object-value`,
/// `map-of-inline-enum-array-hoists-item`, `nullable-object-leaf-of-nested-map`,
/// `array-component-inline-union-typed-object-members` and
/// `array-item-union-sibling-property-types-declared`: an inline type inside a
/// container is declared under the path to it.
#[test]
fn a_container_names_the_inline_type_it_holds() {
    in_both_modes(|package| {
        declares(
            package,
            "types/comparison.py",
            &[
                "typing.Optional[typing.List[typing.Dict[str, ComparisonPerWeekItemValue]]]",
                "notifications: typing.Optional[typing.List[typing.Dict[str, ComparisonNotificationsItemValue]]] = None",
                "grades: typing.Optional[typing.List[typing.Dict[str, ComparisonGradesItemValue]]] = None",
                "typing.Optional[typing.List[typing.Dict[str, typing.Optional[ComparisonOptionalWeeksItemValue]]]]",
            ],
        );
        declares(
            package,
            "types/comparison_per_week_item_value.py",
            &["ComparisonPerWeekItemValue = typing.Union[float, str]"],
        );
        declares(
            package,
            "types/comparison_notifications_item_value.py",
            &["class ComparisonNotificationsItemValue(UniversalBaseModel): email: typing.Optional[str] = None"],
        );
        declares(
            package,
            "types/permission.py",
            &[
                "users: typing.Optional[typing.Dict[str, typing.List[PermissionUsersValueItem]]] = None",
                "guests: typing.Optional[typing.Dict[str, typing.Optional[typing.List[PermissionGuestsValueItem]]]] = None",
            ],
        );
        declares(
            package,
            "types/permission_users_value_item.py",
            &["distribute"],
        );
        declares(
            package,
            "types/store.py",
            &[
                "shelves: typing.Optional[typing.Dict[str, typing.Dict[str, typing.Optional[StoreShelvesValueValue]]]] = None",
                "typing.Optional[typing.Dict[str, typing.Dict[str, StorePlainShelvesValueValue]]]",
            ],
        );
        declares(
            package,
            "types/patch_document.py",
            &["PatchDocument = typing.List[PatchDocumentItem]"],
        );
        declares(
            package,
            "types/patch_document_item.py",
            &["PatchDocumentItem = typing.Union[PatchDocumentItemValue, PatchDocumentItemFrom]"],
        );
        declares(
            package,
            "types/service_route_service_item.py",
            &["ServiceRouteServiceItem = typing.Union[ServiceRouteServiceItemSource, ServiceRouteServiceItemSourceV6]"],
        );
        declares(
            package,
            "types/service_route_service_item_name.py",
            &["ntp"],
        );
        declares(
            package,
            "types/service_route_service_item_owner.py",
            &["class ServiceRouteServiceItemOwner(UniversalBaseModel): team: typing.Optional[str] = None"],
        );
        // The same shapes written in a body are named after the request.
        declares(
            package,
            "crates/client.py",
            &[
                "typing.Dict[str, typing.Dict[str, typing.Optional[CreateCrateRequestShelvesValueValue]]]",
                "typing.Dict[str, typing.Dict[str, CreateCrateRequestPlainShelvesValueValue]]",
                "typing.Dict[str, typing.Sequence[CreateCrateRequestPermissionsValueItem]]",
                "typing.Sequence[typing.Dict[str, CreateCrateRequestWeightsItemValue]]",
                "typing.Sequence[typing.Dict[str, CreateCrateRequestNoticesItemValue]]",
            ],
        );
    });
}

/// `null-only-composition-nullable-at-reference`,
/// `null-component-union-member-not-optional`,
/// `reference-to-nullable-reference-component`,
/// `nullable-map-of-nullable-scalar-value` and
/// `union-member-map-value-nullable-3-0`: a value admitting `null` is optional
/// where it is used, and a component that is itself a `$ref` is what it names.
#[test]
fn null_is_carried_where_the_value_admits_it() {
    in_both_modes(|package| {
        for (module, declaration) in [
            (
                "any_kind",
                "AnyKind = typing.Union[Kind, typing.Optional[ComposedNull]]",
            ),
            (
                "any_plain_kind",
                "AnyPlainKind = typing.Union[Kind, typing.Optional[PlainNull]]",
            ),
            (
                "signup_via",
                "SignupVia = typing.Union[Kind, typing.Optional[PlainNull]]",
            ),
            (
                "signup_composed_via",
                "SignupComposedVia = typing.Union[Kind, typing.Optional[ComposedNull]]",
            ),
            ("mapping_or_nothing", "MappingOrNothing = Mapping"),
            (
                "settings",
                "tokens: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None",
            ),
            (
                "settings",
                "typing.Optional[typing.Dict[str, typing.Optional[str]]], FieldMetadata(alias=\"olderTokens\")",
            ),
            (
                "ingest_query",
                "IngestQuery = typing.Union[str, typing.Dict[str, typing.Optional[IngestQueryOneValue]]]",
            ),
        ] {
            declares(package, &format!("types/{module}.py"), &[declaration]);
        }
        declares(
            package,
            "rules/client.py",
            &[
                "required_mapping: MappingOrNothing,",
                "mapping: typing.Optional[MappingOrNothing] = OMIT",
            ],
        );
    });
}

/// `unrecognized-type-name-is-unknown`, `unrecognized-type-description-dropped`,
/// `format-only-string-property-is-unknown`, `fragment-ref-without-slash`,
/// `string-property-makes-component-unknown` and
/// `multi-type-object-with-boolean-property`: a schema whose type Fern cannot
/// read is `typing.Any`, and a required property of it is undocumented.
#[test]
fn a_schema_naming_no_type_is_unknown() {
    in_both_modes(|package| {
        declares(
            package,
            "valve/client.py",
            &["def set_valve(self, *, request: typing.Any,"],
        );
        declares(
            package,
            "swatches/client.py",
            &[
                "tint : typing.Any ripeness : typing.Any chosen_tint : typing.Any",
                "maybe_tint : typing.Optional[typing.Any] The tint, if any.",
                "optional_ripeness : typing.Optional[typing.Any] How ripe, if known.",
                "shades : typing.Optional[typing.Sequence[typing.Any]] The shades.",
            ],
        );
        declares(
            package,
            "types/event.py",
            &[
                "typing.Any, FieldMetadata(alias=\"actorName\"), pydantic.Field(alias=\"actorName\")] place:",
                "typing.Optional[typing.Any] = pydantic.Field(default=None) \"\"\" Where. \"\"\"",
                "tags: typing.Optional[typing.List[typing.Any]] = None",
            ],
        );
        declares(
            package,
            "types/import_.py",
            &["class Import(UniversalBaseModel): batch: typing.Optional[str] = None if IS_PYDANTIC_V2"],
        );
        declares(
            package,
            "types/import_holder.py",
            &["held: typing.Optional[typing.Any] = None"],
        );
        declares(
            package,
            "crates/client.py",
            &["def import_crates(self, *, data: typing.Optional[core.File] = OMIT, request_options:"],
        );
        declares(
            package,
            "types/route_properties.py",
            &["RouteProperties = typing.Any \"\"\" How a route is drawn. \"\"\""],
        );
        for (module, name) in [
            ("definition", "Definition"),
            ("text_definition", "TextDefinition"),
        ] {
            let source = flat(package, &format!("types/{module}.py"));
            let alias = format!("{name} = typing.Union[typing.Dict[str, typing.Any], bool]");
            assert!(source.ends_with(&alias), "undocumented:\n{source}");
        }
        declares(
            package,
            "types/sketch.py",
            &[
                "outline: typing.Any filling: typing.Optional[SketchFilling] = pydantic.Field(default=None)",
                "\"\"\" The filling. \"\"\"",
            ],
        );
    });
}

/// `lone-oneof-object-outer-description-dropped` and
/// `nullable-lone-object-outer-description-dropped`: a composition of one inline
/// object, beside `null` or not, is documented by that object alone.
#[test]
fn a_lone_object_drops_the_description_beside_it() {
    in_both_modes(|package| {
        for (module, declaration) in [
            ("app_link", "class AppLink(UniversalBaseModel): url: str"),
            (
                "described_app_link",
                "class DescribedAppLink(UniversalBaseModel): \"\"\" The application itself. \"\"\" url:",
            ),
            (
                "any_app_link",
                "class AnyAppLink(UniversalBaseModel): url: typing.Optional[str] = None",
            ),
            (
                "reserve",
                "class Reserve(UniversalBaseModel): backed: typing.Optional[bool] = None",
            ),
            (
                "described_reserve",
                "class DescribedReserve(UniversalBaseModel): \"\"\" The known reserve. \"\"\" backed:",
            ),
        ] {
            declares(package, &format!("types/{module}.py"), &[declaration]);
        }
    });
}

/// `enum-with-const-keeps-only-const`: a string `const` is the enum's only
/// value, listed beside it or not.
#[test]
fn a_const_narrows_the_enum_beside_it() {
    in_both_modes(|package| {
        for (module, kept, dropped) in [
            ("credential_format", "\"jwt_vc_json\"", "anoncreds"),
            ("stray_format", "\"paper\"", "jwt_vc_json"),
            ("credential_proof", "\"jwt\"", "cwt"),
        ] {
            let source = flat(package, &format!("types/{module}.py"));
            assert!(source.contains(kept), "{source}");
            assert!(!source.contains(dropped), "{source}");
        }
    });
}

/// `required-nullable-scalar-ref-example`: a required property offering a scalar
/// component, or an array of one, beside `null` is worked by that component's
/// example, in a component and in an inline body.
#[test]
fn a_required_nullable_reference_is_worked_by_its_component() {
    in_both_modes(|package| {
        declares(
            package,
            "auctions/client.py",
            &["client.auctions.create_auction(duration=\"1000000000000000000\", holders=[\"0xabc\"])"],
        );
        declares(
            package,
            "crates/client.py",
            &["client.crates.create_crate(deposit=\"1000000000000000000\")"],
        );
    });
}

sdk_env_full_schema!("property_types.rs";
    an_element_naming_one_component_is_that_component [
        "PUT /valve": "its schema declares the type 'bool', which JSON Schema does not have, so it is not validated",
    ],
    a_lone_reference_alternative_is_the_component [
        "PUT /valve": "its schema declares the type 'bool', which JSON Schema does not have, so it is not validated",
    ],
    an_open_map_beside_alternatives_is_the_map [
        "PUT /valve": "its schema declares the type 'bool', which JSON Schema does not have, so it is not validated",
    ],
    a_container_names_the_inline_type_it_holds [
        "PUT /valve": "its schema declares the type 'bool', which JSON Schema does not have, so it is not validated",
    ],
    null_is_carried_where_the_value_admits_it [
        "PUT /valve": "its schema declares the type 'bool', which JSON Schema does not have, so it is not validated",
    ],
    a_schema_naming_no_type_is_unknown [
        "PUT /valve": "its schema declares the type 'bool', which JSON Schema does not have, so it is not validated",
    ],
    a_lone_object_drops_the_description_beside_it [
        "PUT /valve": "its schema declares the type 'bool', which JSON Schema does not have, so it is not validated",
    ],
    a_const_narrows_the_enum_beside_it [
        "PUT /valve": "its schema declares the type 'bool', which JSON Schema does not have, so it is not validated",
    ],
    a_required_nullable_reference_is_worked_by_its_component [
        "PUT /valve": "its schema declares the type 'bool', which JSON Schema does not have, so it is not validated",
    ],
);
