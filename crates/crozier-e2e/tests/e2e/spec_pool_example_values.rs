//! The `example-values` group of output differences the Fern screen of the
//! downloaded specs found (Fern CLI 5.216.0 / fern-python-sdk 5.42.0): how a declared
//! example becomes a Python value. Each cause is driven through the compiled binary
//! over a small document written for its shape, in both enum modes, asserting what the
//! stored Fern tree of the downloaded spec shows for it. Every test names the causes it
//! holds; six of them also have a golden, named beside its corpus row.

use std::path::Path;

use super::crozier;

fn in_both_modes(document: &str, check: impl Fn(&Path)) {
    let spec = super::repo_root()
        .join("tests/support/spec_pool_example_values")
        .join(document);
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out = dir.path().join(format!("out-{mode}"));
        crozier()
            .current_dir(dir.path())
            .args(["generate", "python", "--spec"])
            .arg(&spec)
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
fn assert_holds(file: &str, whole: &str, call: &str) {
    assert!(whole.contains(call), "{file} lacks\n{call}\nin\n{whole}");
}

/// Assert the synchronous docstring of `tag`'s client works `docstring` and
/// `reference.md` works `reference`, each the whole call, written at the margin.
#[track_caller]
fn assert_calls(root: &Path, tag: &str, docstring: &str, reference: &str) {
    let indented: String = docstring
        .lines()
        .map(|line| format!("        {line}\n"))
        .collect();
    let client = format!("src/fern/{tag}/client.py");
    assert_holds(&client, &read(root, &client), &indented);
    assert_holds("reference.md", &read(root, "reference.md"), reference);
}

/// Cause `discriminated-union-example-without-known-tag`: a value with a tag no member
/// carries, without a tag, or that is no object works the union's first member; one with
/// a member's tag still works that member.
#[test]
fn a_union_example_without_a_known_tag_works_the_first_member() {
    in_both_modes("values.yml", |out| {
        assert_calls(
            out,
            "deployments",
            "\
    request=[
        Deployment_Ova(
            component_type=\"componentType\",
        ),
        Deployment_Image(
            image=\"image\",
        ),
    ],",
            "\
    request=[
        Deployment_Ova(
            component_type=\"componentType\",
        ),
        Deployment_Image(
            image=\"image\",
        )
    ],
",
        );
        let schedule = "\
    name=\"night\",
    model=Model(
        power=Quantity_Fixed(
            amount=\"amount\",
        ),
        consumption=Quantity_Fixed(
            amount=\"amount\",
        ),
        production=Quantity_Fixed(
            amount=\"amount\",
        ),
    ),
";
        assert_calls(out, "schedules", schedule, schedule);
        assert_holds(
            "src/fern/schedules/client.py",
            &read(out, "src/fern/schedules/client.py"),
            "from fern import FernApi, Model, Quantity_Fixed\n",
        );
    });
}

/// Cause `union-example-shared-base-values`: the tag picks the member, the properties
/// written beside the `oneOf` take the example's values, and the member's own required
/// properties are placeholders. A required shared property the example leaves out is one.
#[test]
fn a_tagged_example_gives_the_shared_properties_their_values() {
    in_both_modes("values.yml", |out| {
        assert_calls(
            out,
            "structures",
            "\
    id=1,
    structures=[
        Structure_RemoveHeader(
            rows=[1],
            name=\"Resolve header\",
            description=\"Resolves the header\",
        ),
        Structure_FillRow(
            row=1,
            name=\"string\",
        ),
    ],",
            "\
    id=1,
    structures=[
        Structure_RemoveHeader(
            name=\"Resolve header\",
            description=\"Resolves the header\",
            rows=[
                1
            ],
        ),
        Structure_FillRow(
            name=\"string\",
            row=1,
        )
    ],
",
        );
    });
}

/// Cause `union-base-field-examples-in-docstring`: a synthesized member passes the
/// base's optional properties that declare a usable example: a scalar's own or its
/// component's, a model's, a list of models', and another such union's. Left out are a
/// list's own example, one of the wrong type, a model with nothing to pass, a
/// deprecated property, the union itself, and the member's own optional properties.
#[test]
fn a_synthesized_member_passes_the_exampled_base_properties() {
    in_both_modes("values.yml", |out| {
        assert_calls(
            out,
            "pets",
            "\
    request=Pet_Cat(
        lives=1,
        name=\"Guru\",
        nickname=\"Goo\",
        chip_id=27,
        labels=Labels(
            en=\"english name\",
        ),
        images=[Image()],
        owner=Owner_Person(
            surname=\"surname\",
            email=\"guru@example.com\",
        ),
    ),",
            "\
    request=Pet_Cat(
        name=\"Guru\",
        nickname=\"Goo\",
        chip_id=27,
        labels=Labels(
            en=\"english name\",
        ),
        images=[
            Image()
        ],
        owner=Owner_Person(
            email=\"guru@example.com\",
            surname=\"surname\",
        ),
        lives=1,
    ),
",
        );
        // The base's types are imported before the member's.
        assert_holds(
            "reference.md",
            &read(out, "reference.md"),
            "from fern import FernApi, Pet_Cat, Labels, Image, Owner_Person\n",
        );
    });
}

/// Causes `object-example-string-for-free-form-map` (`user_input`),
/// `number-example-for-list-of-strings` (`label_range`), `number-example-for-string-field`
/// (`postal_code`, whose component declares an example, and `city`, which has none),
/// `empty-string-map-in-example-passed` (`headers`),
/// `empty-list-does-not-fall-back-to-component-example` (`deny_cidrs`, where `days` still
/// takes its own schema's example) and `empty-object-example-for-model-with-required-fields`
/// (`azure`, where `notes`, a model requiring nothing, is left out).
#[test]
fn a_value_the_field_cannot_take_leaves_its_own_example_or_placeholder() {
    in_both_modes("values.yml", |out| {
        assert_calls(
            out,
            "routes",
            "\
    route=Route(
        user_input={\"key\": \"value\"},
        label_range=[\"label_range\"],
        postal_code=\"78756-3717\",
        city=\"city\",
        headers={\"key\": \"value\"},
        deny_cidrs=[\"deny_cidrs\"],
        days=[1, 3],
        azure=Azure(
            size=\"size\",
        ),
    ),",
            "\
    route=Route(
        user_input={
            \"key\": \"value\"
        },
        label_range=[
            \"label_range\"
        ],
        postal_code=\"78756-3717\",
        city=\"city\",
        headers={
            \"key\": \"value\"
        },
        deny_cidrs=[
            \"deny_cidrs\"
        ],
        days=[
            1,
            3
        ],
        azure=Azure(
            size=\"size\",
        ),
    ),
",
        );
    });
}

/// Cause `empty-unknown-list-example-omits-optional`: an empty list of untyped items
/// gives its optional property nothing, so the model left without an argument is left out
/// too, with its import.
#[test]
fn an_empty_untyped_list_leaves_its_model_out() {
    in_both_modes("values.yml", |out| {
        let call = "client.distributions.create_distribution(\n    name=\"nightly\",\n)\n";
        assert_calls(out, "distributions", call, call);
        for file in ["reference.md", "src/fern/distributions/client.py"] {
            let text = read(out, file);
            assert!(!text.contains("import FernApi, DistributionSpec"), "{text}");
        }
    });
}

/// Cause `empty-list-value-in-map-example`: an empty list of strings inside a map's
/// example is the placeholder named for the property holding the map.
#[test]
fn an_empty_list_in_a_map_takes_the_propertys_name() {
    in_both_modes("values.yml", |out| {
        assert_calls(
            out,
            "pools",
            "    drive_mapping={\"node1\": [\"/drive1\"], \"node2\": [\"driveMapping\"]},",
            "\
    drive_mapping={
        \"node1\": [
            \"/drive1\"
        ],
        \"node2\": [
            \"driveMapping\"
        ]
    },
",
        );
    });
}

/// Causes `untyped-field-example-with-boolean-dropped` (`schema`, whose example holds
/// `false`) and `untyped-value-example-not-an-object` (`values`, a list, `attributes`, a
/// string, and `channels`, whose `null` and empty list are dropped): an untyped property
/// passes the example it declares, whatever its JSON kind, less nulls and empty lists.
#[test]
fn an_untyped_property_passes_its_example_less_empty_values() {
    in_both_modes("values.yml", |out| {
        assert_calls(
            out,
            "credentials",
            "\
    schema={
        \"type\": \"object\",
        \"properties\": {
            \"email\": {\"type\": \"string\", \"format\": \"email\"},
            \"name\": {\"type\": \"string\"},
        },
        \"additionalProperties\": False,
    },
    values=[-11.28, 4],
    attributes='{\"floor\": false}',",
            "\
    schema={\"type\": \"object\", \"properties\": {\"email\": {\"type\": \"string\", \"format\": \"email\"}, \"name\": {\"type\": \"string\"}}, \"additionalProperties\": False},
    values=[-11.28, 4],
    attributes=\"{\\\"floor\\\": false}\",
",
        );
        assert_holds(
            "reference.md",
            &read(out, "reference.md"),
            "        channels=[{\"enabled\": True, \"endpointId\": 14, \"feature\": \"latching\", \"identifier\": \"inputChannel2\"}, {\"enabled\": False, \"identifier\": \"inputBridged\"}],\n",
        );
        let client = read(out, "src/fern/channels/client.py");
        assert_holds("client.py", &client, "\"identifier\": \"inputBridged\"");
        assert!(!client.contains("\"endpointId\": None"), "{client}");
        assert!(!client.contains("\"tags\": []"), "{client}");
    });
}

/// Causes `readme-untyped-example-dict-wrapped` (`schema`, a body property) and
/// `readme-untyped-model-field-dict-flat` (`json`, a model's): the README keeps an
/// untyped value on one line, where it spreads the typed map beside it.
#[test]
fn the_readme_keeps_an_untyped_value_on_one_line() {
    in_both_modes("readme.yml", |out| {
        let call = "\
    schema={\"type\": \"object\", \"required\": [\"name\", \"species\"], \"properties\": {\"name\": {\"type\": \"string\"}, \"species\": {\"type\": \"string\"}}},
    step=Step(
        url=\"/pets\",
        headers={
            \"Accept\": \"text/plain\"
        },
        json={\"name\": \"mickey\", \"species\": \"dog\"},
    ),
";
        for file in ["README.md", "reference.md"] {
            assert_holds(file, &read(out, file), call);
        }
    });
}

/// Cause `list-example-union-first-member-unknown-required`: a list of a union whose
/// first member requires an untyped property has no example, and one whose first member
/// requires none is worked by that member.
#[test]
fn a_union_led_by_an_unexampled_member_empties_its_list() {
    in_both_modes("values.yml", |out| {
        assert_calls(
            out,
            "patches",
            "client.patches.apply_patch(\n    request=[],\n)",
            "client.patches.apply_patch(\n    request=[],\n)\n",
        );
        let moves = "        PatchFrom(\n            path=\"path\",\n            from_=\"from\",\n        )";
        assert_calls(out, "patches", moves, moves);
    });
}

/// Cause `object-union-scalar-example-first-member`: a string is no example of a union
/// of models, so the first member is worked with nothing: it is passed where the property
/// is required, and left out where it is not.
#[test]
fn a_scalar_for_a_union_of_models_works_its_first_member() {
    in_both_modes("values.yml", |out| {
        let call = "\
client.services.create_service(
    service=Service(
        id=\"service-1\",
        endpoint=Elements(),
    ),
    fallback=Fallback(
        id=\"fallback-1\",
    ),
)
";
        assert_calls(out, "services", call, call);
    });
}

sdk_env_full_schema!("spec_pool_example_values.rs";
    a_value_the_field_cannot_take_leaves_its_own_example_or_placeholder,
    the_readme_keeps_an_untyped_value_on_one_line,
    ;
    "it generates the one document the first twin above validates whole":
    a_union_example_without_a_known_tag_works_the_first_member,
    a_tagged_example_gives_the_shared_properties_their_values,
    a_synthesized_member_passes_the_exampled_base_properties,
    an_empty_untyped_list_leaves_its_model_out,
    an_empty_list_in_a_map_takes_the_propertys_name,
    an_untyped_property_passes_its_example_less_empty_values,
    a_union_led_by_an_unexampled_member_empties_its_list,
    a_scalar_for_a_union_of_models_works_its_first_member,
);
