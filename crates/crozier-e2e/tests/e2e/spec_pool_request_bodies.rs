//! The `request-bodies-typed` group of output differences the Fern screen of the
//! downloaded specs found (Fern CLI 5.216.0 / fern-python-sdk 5.42.0): the type,
//! arguments and worked example a method takes for its request body. Each cause is
//! driven through the compiled binary over one document written for these shapes,
//! in both enum modes, asserting what Fern writes for that shape
//! (`bodies_responses.rs` compares the whole of both trees with Fern's). Every test names the causes it holds; the causes a registered golden shows
//! are held there too.

use std::path::Path;

use super::{crozier, repo_root};

/// Generate the document in both enum modes and hand each output root, with
/// whether its enums are classes, to `check`.
fn in_both_modes(check: impl Fn(&Path, bool)) {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out = dir.path().join(mode);
        crozier()
            .args(["generate", "python", "--spec"])
            .arg(
                repo_root().join(
                    "docs/fern-measurements/bodies-responses/request-bodies-typed/openapi.yml",
                ),
            )
            .arg("--output")
            .arg(&out)
            .args(["--package-name", "fern", "--enum-type", mode, "--no-config"])
            .assert()
            .success();
        check(&out, mode == "python-enums");
    }
}

fn read(root: &Path, rel: &str) -> String {
    std::fs::read_to_string(root.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

fn declares(root: &Path, module: &str) -> bool {
    root.join(format!("src/fern/types/{module}.py")).exists()
}

/// The parameters of the root client's `method`, `self` and the request options
/// left out.
#[track_caller]
fn arguments(root: &Path, method: &str) -> Vec<String> {
    let client = read(root, "src/fern/client.py");
    let start = client
        .find(&format!("    def {method}("))
        .unwrap_or_else(|| panic!("no method `{method}`"));
    let signature = &client[start..];
    let signature = &signature[signature.find('(').unwrap() + 1..signature.find(") ->").unwrap()];
    let mut arguments = vec![String::new()];
    let mut depth = 0;
    for character in signature.chars() {
        match character {
            '[' => depth += 1,
            ']' => depth -= 1,
            _ => {}
        }
        if character == ',' && depth == 0 {
            arguments.push(String::new());
        } else {
            arguments.last_mut().unwrap().push(character);
        }
    }
    arguments
        .iter()
        .map(|argument| argument.split_whitespace().collect::<Vec<_>>().join(" "))
        .filter(|argument| {
            !["", "self", "*"].contains(&argument.as_str())
                && !argument.starts_with("request_options:")
        })
        .collect()
}

/// The worked call of `method` in `reference.md`, its whitespace removed.
#[track_caller]
fn call(root: &Path, method: &str) -> String {
    let reference = read(root, "reference.md");
    let start = reference
        .find(&format!("\nclient.{method}("))
        .unwrap_or_else(|| panic!("no call of `{method}`"));
    let call = &reference[start..];
    call[..call.find("```").unwrap()]
        .split_whitespace()
        .collect()
}

/// Causes `map-of-inline-enum-hoists-value` and `inline-map-body-schema-example`: a
/// map body's inline enum value is a type of its own, and the example beside the
/// `additionalProperties` is the worked request.
#[test]
fn a_map_body_of_an_inline_enum_declares_its_value_and_uses_its_example() {
    in_both_modes(|out, enums| {
        assert_eq!(
            arguments(out, "put_flag_overrides"),
            ["request: typing.Dict[str, PutFlagOverridesRequestValue]"]
        );
        let value = if enums {
            "PutFlagOverridesRequestValue.OFF"
        } else {
            "\"off\""
        };
        assert_eq!(
            call(out, "put_flag_overrides"),
            format!("client.put_flag_overrides(request={{\"dark_mode\":{value}}},)")
        );
        assert!(
            read(out, "src/fern/types/flag_snapshot.py")
                .contains("FlagSnapshot = typing.Dict[str, FlagSnapshotValue]"),
            "a map component's inline enum value is a type of its own"
        );
        assert!(declares(out, "flag_snapshot_value"));
    });
}

/// Cause `inline-map-body-object-value-hoisted`: a map body's inline object value is
/// a model, so the request is converted to its wire names.
#[test]
fn a_map_body_of_inline_objects_declares_a_model_for_its_value() {
    in_both_modes(|out, _| {
        assert_eq!(
            arguments(out, "check_permissions"),
            ["request: typing.Dict[str, CheckPermissionsRequestValue]"]
        );
        assert_eq!(
            call(out, "check_permissions"),
            "client.check_permissions(request={\"key\":CheckPermissionsRequestValue(\
             resource=\"resource\",)},)"
        );
        assert!(
            read(out, "src/fern/raw_client.py")
                .contains("annotation=typing.Dict[str, CheckPermissionsRequestValue]"),
            "the values are models, which only the converter writes on the wire"
        );
    });
}

/// Cause `inline-body-allof-ref-union-lends-branches`, a known Fern bug crozier
/// matches: the properties of every branch of an unmapped union parent become the
/// body's arguments, the tag typed by the last branch alone.
#[test]
fn an_unmapped_union_parent_lends_the_body_its_branches() {
    in_both_modes(|out, _| {
        assert_eq!(
            arguments(out, "create_quote"),
            [
                "offer_id: str",
                "create_quote_request_kind: CreateQuoteRequestKind",
                "module: typing.Optional[str] = OMIT",
                "service: typing.Optional[str] = OMIT",
            ]
        );
        let kind = read(out, "src/fern/types/create_quote_request_kind.py");
        assert!(
            kind.contains("\"service\"") && !kind.contains("\"wasm\""),
            "only the last branch's tag can be sent:\n{kind}"
        );
        let raw = read(out, "src/fern/raw_client.py");
        assert!(
            raw.contains("\"kind\": create_quote_request_kind"),
            "the tag keeps its wire name"
        );
    });
}

/// Causes `inheritance-union-component-body` and `annotated-inheritance-union-body-copy`:
/// a union written through its base is a body like any other, and one an `allOf`
/// annotates is a copy of it, documented by the annotation, that leaves the types its
/// subtypes own where they are.
#[test]
fn an_inheritance_union_is_sent_as_a_body_and_copied_where_annotated() {
    in_both_modes(|out, _| {
        assert_eq!(arguments(out, "add_pet"), ["request: Pet"]);
        assert_eq!(arguments(out, "update_pet"), ["request: UpdatePetRequest"]);
        let copy = read(out, "src/fern/types/update_pet_request.py");
        for line in [
            "class UpdatePetRequest_Cat(Base):\n    \"\"\"\n    The pet to store.\n    \"\"\"\n",
            "class UpdatePetRequest_Dog(Base):\n    \"\"\"\n    The pet to store.\n    \"\"\"\n",
            "from .cat_skill import CatSkill\n",
        ] {
            assert!(copy.contains(line), "missing {line:?} in\n{copy}");
        }
        assert!(read(out, "reference.md")
            .contains("**request:** `UpdatePetRequest` — The pet to store."));
        assert!(!declares(out, "update_pet_request_cat_skill"));
    });
}

/// Causes `inline-array-body-example-over-ref-objects`, `array-component-body-ref-item-example`
/// and `inline-scalar-item-example-in-list-body`: an array body is worked from its own
/// example, else from the one its item declares.
#[test]
fn an_array_body_is_worked_from_its_own_example_then_its_items() {
    in_both_modes(|out, _| {
        assert_eq!(
            call(out, "check_addresses"),
            "client.check_addresses(request=[Address(host=\"first\",port=22,),\
             Address(host=\"second\",port=2222,)],)"
        );
        assert_eq!(
            call(out, "post_items"),
            "client.post_items(request=[\"5b7d6cbd\"],)"
        );
        assert_eq!(
            call(out, "put_keys"),
            "client.put_keys(request=[\"ssh-ed25519AAAA\"],)"
        );
    });
}

/// Causes `component-body-declared-example` and `empty-object-schema-example-placeholder`:
/// a component passed whole is worked from the example it declares, but a string enum's
/// own is unread, as every declared one is where the operation answers text.
/// `reference.md` leaves out a `null` inside a free-form example, a docstring only one
/// nested in it, and an empty object is no example.
#[test]
fn a_component_body_is_worked_from_the_example_it_declares() {
    in_both_modes(|out, enums| {
        let level = |member: &str| {
            if enums {
                format!("Level.{}", member.to_uppercase())
            } else {
                format!("\"{member}\"")
            }
        };
        assert_eq!(
            call(out, "put_level"),
            format!("client.put_level(request={},)", level("low"))
        );
        assert_eq!(
            call(out, "raise_level"),
            format!("client.raise_level(request={},)", level("high"))
        );
        assert_eq!(
            call(out, "covers.write_report"),
            "client.covers.write_report(request=[\"string\",\"string\"],)"
        );
        let docstring = read(out, "src/fern/client.py");
        assert!(
            docstring.contains("\"smart_mode\": None") && !docstring.contains("dimmed"),
            "a docstring keeps the outer `null` alone:\n{docstring}"
        );
        for (method, request) in [
            ("put_priority", "2"),
            ("put_resources", "{\"thing:/\":Resource(grant=\"read\",)}"),
            ("put_unit", "\"metres\""),
            (
                "patch_attributes",
                "{\"maker\":\"ACME\",\"screen\":{\"width\":1920}}",
            ),
            ("put_value", "{\"key\":\"value\"}"),
        ] {
            assert_eq!(
                call(out, method),
                format!("client.{method}(request={request},)")
            );
        }
    });
}

/// Causes `inline-map-empty-schema-value-body-required` and
/// `typed-nullable-sole-ref-union-body`: a map of the empty schema is required though
/// the body says it is not, and a nullable union of one reference is that reference,
/// a `type: object` beside it or not.
#[test]
fn an_optional_body_follows_its_schema() {
    in_both_modes(|out, _| {
        assert_eq!(
            arguments(out, "receive_webhook"),
            ["request: typing.Dict[str, typing.Any]"]
        );
        assert_eq!(
            arguments(out, "deploy"),
            ["request: typing.Optional[Deployment] = None"]
        );
        assert!(!declares(out, "deploy_request"));
    });
}

/// Cause `scalar-type-with-properties-is-scalar`: a scalar's `properties` say nothing,
/// so the body is the scalar.
#[test]
fn a_scalar_declaring_properties_is_sent_as_the_scalar() {
    in_both_modes(|out, _| {
        assert_eq!(arguments(out, "refresh"), ["request: RefreshRequest"]);
        assert!(
            read(out, "src/fern/types/refresh_request.py").ends_with("\nRefreshRequest = str\n")
        );
    });
}

/// Causes `lone-oneof-object-body-flattened` and `sole-ref-union-body-with-discriminator`:
/// a union of one object is that object, whose fields are the method's arguments.
#[test]
fn a_union_of_one_object_spreads_that_objects_fields() {
    in_both_modes(|out, _| {
        assert_eq!(
            arguments(out, "save_workspace"),
            ["payload: str", "version: int"]
        );
        assert_eq!(
            arguments(out, "run_branch_operation"),
            ["type: MergeBranchOperationType", "target: str"]
        );
        for module in ["workspace", "run_branch_operation_request"] {
            assert!(!declares(out, module), "{module} is only the body");
        }
    });
}

/// Cause `inline-string-enum-request-body`: an inline string enum is a type of its own
/// and a required argument, and an operation taking it alone names the content type only
/// where the enum is titled or described.
#[test]
fn an_inline_string_enum_body_declares_its_enum() {
    in_both_modes(|out, enums| {
        assert_eq!(
            arguments(out, "set_status"),
            ["id: str", "request: SetStatusRequestBody"]
        );
        let start = if enums {
            "SetStatusRequestBody.START"
        } else {
            "\"start\""
        };
        assert_eq!(
            call(out, "set_status"),
            format!("client.set_status(id=\"id\",request={start},)")
        );
        assert_eq!(arguments(out, "try_mute"), ["request: TryMuteRequest"]);
        let raw = read(out, "src/fern/raw_client.py");
        for (method, names_content_type) in [
            ("set_status", true),
            ("raise_volume", true),
            ("describe_volume", true),
            ("set_volume", false),
            ("set_mute", false),
            ("try_mute", false),
        ] {
            let body = &raw[raw.find(&format!("    def {method}(")).expect(method)..];
            let body = &body[..body.find("request_options=request_options").unwrap()];
            assert_eq!(
                body.contains("\"content-type\": \"application/json\""),
                names_content_type,
                "{method}: {body}"
            );
        }
    });
}

sdk_env_full_schema!("spec_pool_request_bodies.rs";
    // The known Fern bug the journey names: every branch is sent under the last one's tag. Certified pair: Fern matches.
    an_unmapped_union_parent_lends_the_body_its_branches [
        "POST /quotes": "'service' is not one of ['wasm']",
    ],
    ;
    "it generates the one document the twin above validates whole":
    a_map_body_of_an_inline_enum_declares_its_value_and_uses_its_example,
    a_map_body_of_inline_objects_declares_a_model_for_its_value,
    an_inheritance_union_is_sent_as_a_body_and_copied_where_annotated,
    an_array_body_is_worked_from_its_own_example_then_its_items,
    a_component_body_is_worked_from_the_example_it_declares,
    an_optional_body_follows_its_schema,
    a_scalar_declaring_properties_is_sent_as_the_scalar,
    a_union_of_one_object_spreads_that_objects_fields,
    an_inline_string_enum_body_declares_its_enum,
);
