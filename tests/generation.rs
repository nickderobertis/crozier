//! In-process integration tests over the generation pipeline. Unlike the binary
//! e2e (`crates/crozier-e2e/tests/e2e.rs`), these call the library directly so they are measured by
//! coverage; they exercise the type-mapping and emit branches a single fixture
//! cannot, while still driving real parsing over real temp files.

use std::collections::HashMap;
use std::path::{Path, PathBuf};

use crozier::{generate, render_files, GenerateArgs};

/// The departure ledger, for the in-process fixture comparison below.
#[allow(
    dead_code,
    reason = "this binary loads, validates and checks the ledger; the overlay, recording, \
              merging and inventory-rendering helpers belong to the e2e gate, which uses the rest"
)]
#[path = "support/departures_ledger.rs"]
mod departures_ledger;

/// Write `spec` to a temp `.yml` and render it in-process, returning
/// path-string -> contents for every generated file.
fn render(spec: &str) -> HashMap<String, String> {
    let dir = tempfile::tempdir().expect("tempdir");
    let path = dir.path().join("api.yml");
    std::fs::write(&path, spec).unwrap();
    let files = render_files(GenerateArgs {
        spec: path,
        output: PathBuf::from("unused"),
        package_name: Some("acme".to_string()),
        project_name: Some("acme".to_string()),
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Packaged,
    })
    .expect("render succeeds");
    files
        .into_iter()
        .map(|f| (f.path.to_string_lossy().into_owned(), f.contents))
        .collect()
}

#[test]
fn promoted_response_and_inline_cycle_models_keep_their_component_names() {
    let root = Path::new(env!("CARGO_MANIFEST_DIR")).join("docs/openapi-surface/handwritten");
    let response =
        render(&std::fs::read_to_string(root.join("parcel-response/openapi.yml")).unwrap());
    assert!(response["src/acme/types/purged.py"].contains("class Purged(UniversalBaseModel)"));
    assert!(
        response["src/acme/types/read_parcel_response.py"].contains("typing.Union[Parcel, Purged]")
    );
    assert!(!response.contains_key("src/acme/types/schema.py"));
    let cycle = render(&std::fs::read_to_string(root.join("woven-thread/openapi.yml")).unwrap());
    assert!(cycle["src/acme/types/weave.py"].contains(
        "update_forward_refs(Weave_Joined, Thread=Thread, ThreadWoven=ThreadWoven, Weave=Weave)"
    ));
    assert!(cycle["src/acme/types/thread.py"].contains(
        "update_forward_refs(Thread_Woven, Thread=Thread, Weave=Weave, WeaveJoined=WeaveJoined)"
    ));
    assert!(!cycle["src/acme/types/weave_loose.py"].contains("update_forward_refs"));
    let child = render(&std::fs::read_to_string(root.join("union-sample/openapi.yml")).unwrap());
    assert!(child["src/acme/types/sample.py"].contains("voltage: typing.Optional[float]"));
    assert!(child["src/acme/types/sample.py"].contains("bits: typing.Optional[int]"));
}

#[test]
fn narrowed_enum_defaults_respect_the_pattern_without_changing_the_type() {
    let root = Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("docs/openapi-surface/handwritten/measurement-phase");
    let source = std::fs::read_to_string(root.join("openapi.yml")).unwrap();
    let files = render(&source);
    assert!(files["README.md"].contains("phase=MeasurementPhase.RECORDING,"));
    assert!(files["reference.md"].contains("phase=StoreInlineMeasurementRequestPhase.RECORDING,"));
    assert!(files["src/acme/types/measurement_phase.py"].contains("PREPARATION = \"preparation\""));
    let accepted_first = source.replace("^(?!preparation$).*$", "^.*$");
    assert!(render(&accepted_first)["README.md"].contains("phase=MeasurementPhase.PREPARATION,"));
    let malformed = source.replace("^(?!preparation$).*$", "'['");
    assert!(render(&malformed)["README.md"].contains("phase=MeasurementPhase.PREPARATION,"));
    // Every member is validated against the complete schema: the scalar
    // member, the enum it narrows and the enclosing schema beside the `allOf`.
    // A constraint `recording` satisfies keeps the correction; one it fails
    // leaves no valid member, and one crozier cannot decide declines, so both
    // keep Fern's first member.
    let constrained = |site: &str, constraint: &str| match site {
        "member" => source.replace(
            "\n            pattern: ^(?!preparation$).*$",
            &format!("\n            {constraint}\n            pattern: ^(?!preparation$).*$"),
        ),
        "target" => source.replace(
            "    Phase:\n      type: string\n",
            &format!("    Phase:\n      type: string\n      {constraint}\n"),
        ),
        _ => source.replace(
            "        phase:\n          allOf:\n",
            &format!("        phase:\n          {constraint}\n          allOf:\n"),
        ),
    };
    for (site, constraint, member) in [
        ("member", "minLength: 9", "RECORDING"),
        ("member", "maxLength: 9", "RECORDING"),
        ("member", "const: recording", "RECORDING"),
        ("member", "not: { enum: [preparation] }", "RECORDING"),
        ("member", "not: { type: string, maxLength: 3 }", "RECORDING"),
        ("member", "not: false", "RECORDING"),
        ("member", "minLength: 100", "PREPARATION"),
        ("member", "maxLength: 1", "PREPARATION"),
        ("member", "const: preparation", "PREPARATION"),
        ("member", "not: { enum: [recording] }", "PREPARATION"),
        ("member", "not: {}", "PREPARATION"),
        ("member", "not: true", "PREPARATION"),
        ("member", "format: uuid", "PREPARATION"),
        ("member", "not: { format: uuid }", "PREPARATION"),
        ("member", "not: { type: integer }", "RECORDING"),
        ("member", "not: { type: [string] }", "PREPARATION"),
        ("member", "not: { pattern: 1 }", "PREPARATION"),
        ("member", "not: { enum: recording }", "PREPARATION"),
        ("member", "not: { maxLength: -1 }", "PREPARATION"),
        ("member", "not: [recording]", "PREPARATION"),
        ("member", "if: { maxLength: 1 }", "PREPARATION"),
        ("target", "pattern: ^.*$", "RECORDING"),
        ("target", "minLength: 100", "PREPARATION"),
        ("target", "maxLength: 1", "PREPARATION"),
        ("target", "format: uuid", "PREPARATION"),
        ("target", "not: { enum: [recording] }", "PREPARATION"),
        ("target", "$dynamicRef: '#meta'", "PREPARATION"),
        ("target", "$recursiveRef: '#'", "PREPARATION"),
        ("enclosing", "maxLength: 9", "RECORDING"),
        ("enclosing", "maxLength: 8", "PREPARATION"),
        ("enclosing", "pattern: ^prep", "PREPARATION"),
        (
            "enclosing",
            "$ref: '#/components/schemas/Phase'",
            "PREPARATION",
        ),
        ("enclosing", "anyOf: [{ minLength: 1 }]", "PREPARATION"),
        ("enclosing", "oneOf: [{ minLength: 1 }]", "PREPARATION"),
    ] {
        let changed = constrained(site, constraint);
        assert_ne!(changed, source, "{site} {constraint}");
        let expected = format!("phase=MeasurementPhase.{member},");
        assert!(
            render(&changed)["README.md"].contains(&expected),
            "{site} {constraint}: expected {expected}"
        );
    }
    // A `type: array` beside the `allOf` is the array, as the certified pair
    // types it, so no enum member is chosen at all: the call passes a list.
    let array = render(&constrained("enclosing", "type: array"));
    assert!(
        array["src/acme/client.py"].contains("phase: typing.Sequence[typing.Any],")
            && array["README.md"].contains("phase=[],"),
        "{}",
        array["README.md"]
    );
    // A composition on the enum is discarded at load; its constraints still
    // bind the value. A discarded `allOf` is read member by member (#541): one
    // `recording` satisfies keeps the correction, one it fails leaves no valid
    // member. A discarded alternative cannot be decided, so the correction
    // declines whatever it says.
    for (target, member) in [
        ("allOf: [{ type: string }]", "RECORDING"),
        ("allOf: [{ minLength: 1 }]", "RECORDING"),
        ("allOf: [{ maxLength: 3 }]", "PREPARATION"),
        ("allOf: [{ type: integer }]", "PREPARATION"),
    ] {
        let expected = format!("phase=MeasurementPhase.{member},");
        assert!(
            render(&constrained("target", target))["README.md"].contains(&expected),
            "target {target}: expected {expected}"
        );
    }
    for target in ["anyOf: [{ minLength: 1 }]", "oneOf: [{ maxLength: 20 }]"] {
        let further_constraint = constrained("target", target);
        assert!(
            render(&further_constraint)["README.md"]
                .contains("phase=MeasurementPhase.PREPARATION,"),
            "target {target}"
        );
    }
    // An empty composition carries no constraint, so discarding it keeps the correction.
    let empty_composition = source.replace(
        "    Phase:\n      type: string\n",
        "    Phase:\n      type: string\n      allOf: []\n",
    );
    assert!(render(&empty_composition)["README.md"].contains("phase=MeasurementPhase.RECORDING,"));
    let no_valid = source.replace("^(?!preparation$).*$", "^excluded$");
    assert!(render(&no_valid)["README.md"].contains("phase=MeasurementPhase.PREPARATION,"));
}

#[test]
fn narrowed_enum_departure_requires_source_validity_and_rejects_other_changes() {
    let root = Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("docs/openapi-surface/handwritten/measurement-phase");
    let reference = std::fs::read_to_string(root.join("fern-expected/README.md")).unwrap();
    let corrected = reference.replace(
        "phase=MeasurementPhase.PREPARATION,",
        "phase=MeasurementPhase.RECORDING,",
    );
    assert_ne!(corrected, reference);
    let context = crozier::departures::Context::default()
        .with_source_document(crozier::openapi::load(&root.join("openapi.yml")).unwrap());
    let accepted =
        crozier::parity::compare_file(&context, "README.md", &corrected, &reference).unwrap();
    assert!(accepted.matches(), "{:?}", accepted.diff());
    assert_eq!(accepted.departures.len(), 2);
    assert!(accepted
        .departures
        .iter()
        .all(|departure| departure.id == "pattern-narrowed-enum-example"));
    for changed in [
        corrected.replace(
            "https://yourhost.com/path/to/api",
            "https://unexplained.example",
        ),
        corrected.replace("MeasurementPhase.RECORDING", "MeasurementPhase.EXCLUDED"),
        corrected.replace("phase=", "different_phase="),
    ] {
        assert!(
            !crozier::parity::compare_file(&context, "README.md", &changed, &reference)
                .unwrap()
                .matches()
        );
    }
    assert!(!crozier::parity::compare_file(
        &crozier::departures::Context::default(),
        "README.md",
        &corrected,
        &reference
    )
    .unwrap()
    .matches());
    assert!(!crozier::parity::compare_file(
        &context,
        "src/fern/raw_client.py",
        &corrected,
        &reference
    )
    .unwrap()
    .matches());
    let outside_reference = reference.replace("```python", "```text");
    let outside_corrected = corrected.replace("```python", "```text");
    assert!(!crozier::parity::compare_file(
        &context,
        "README.md",
        &outside_corrected,
        &outside_reference
    )
    .unwrap()
    .matches());
    let client = std::fs::read_to_string(root.join("fern-expected/src/fern/client.py")).unwrap();
    let runtime_line = client
        .lines()
        .find(|line| line.contains("phase=MeasurementPhase.PREPARATION,"))
        .unwrap();
    let changed_client = client.replace("Phase.PREPARATION,", "Phase.RECORDING,");
    let runtime_suffix = format!("\ndef outside_examples():\n{runtime_line}\n");
    assert!(!crozier::parity::compare_file(
        &context,
        "src/fern/client.py",
        &(changed_client + &runtime_suffix),
        &(client.clone() + &runtime_suffix)
    )
    .unwrap()
    .matches());
}

/// Departure normalization reads the same complete source the generator does:
/// Fern's example against the replacement is accepted only where no
/// composition was dropped when the document loaded.
#[test]
fn narrowed_enum_departure_declines_a_dropped_composition() {
    let fixture = Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("docs/fern-measurements/models-refs-composed-narrowing/dossier-status");
    let spec = fixture.join("openapi.yml");
    let composition = "      allOf:\n      - maxLength: 5\n";
    let text = std::fs::read_to_string(&spec).unwrap();
    assert!(text.contains(composition));
    let work = tempfile::tempdir().expect("plain composition document");
    let golden = fixture.join("fern-expected");
    let reference = std::fs::read_to_string(golden.join("README.md")).unwrap();
    let corrected = reference.replace(
        "standing=DossierStanding.DRAFT,",
        "standing=DossierStanding.SEALED,",
    );
    assert_ne!(corrected, reference);
    let composed = crozier::departures::Context::from_trees(&golden, &golden)
        .with_source_document(crozier::openapi::load(&spec).unwrap());
    assert!(
        crozier::parity::compare_file(&composed, "README.md", &corrected, &reference)
            .unwrap()
            .diff()
            .is_some()
    );
    let plain_spec = work.path().join("plain.yml");
    std::fs::write(&plain_spec, text.replace(composition, "")).unwrap();
    let plain = crozier::departures::Context::from_trees(&golden, &golden)
        .with_source_document(crozier::openapi::load(&plain_spec).unwrap());
    let accepted =
        crozier::parity::compare_file(&plain, "README.md", &corrected, &reference).unwrap();
    assert!(accepted.matches(), "{:?}", accepted.diff());
}

/// The departure holds only the complete-schema member: Fern's example
/// replaced by the member the pattern alone would pick is an unexplained
/// mismatch, as is any correction of the unsatisfiable charter.
#[test]
fn narrowed_enum_departure_requires_every_enclosing_constraint() {
    let fixture = Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("docs/openapi-surface/handwritten/harbour-window");
    let spec = fixture.join("openapi.yml");
    let golden = fixture.join("fern-expected");
    let context = crozier::departures::Context::from_trees(&golden, &golden)
        .with_source_document(crozier::openapi::load(&spec).unwrap());
    let reference = std::fs::read_to_string(golden.join("README.md")).unwrap();
    let accepted = reference.replace("window=CrossingWindow.SLACK,", "window=CrossingWindow.EBB,");
    assert_ne!(accepted, reference);
    let compared =
        crozier::parity::compare_file(&context, "README.md", &accepted, &reference).unwrap();
    assert!(compared.matches(), "{:?}", compared.diff());
    let pattern_only = reference.replace(
        "window=CrossingWindow.SLACK,",
        "window=CrossingWindow.FLOOD,",
    );
    assert!(
        crozier::parity::compare_file(&context, "README.md", &pattern_only, &reference)
            .unwrap()
            .diff()
            .is_some()
    );
    let client = std::fs::read_to_string(golden.join("src/fern/client.py")).unwrap();
    for replacement in [
        "CharterWindow.EBB",
        "CharterWindow.FLOOD",
        "CharterWindow.NEAP",
    ] {
        let changed = client.replace(
            "window=CharterWindow.SLACK,",
            &format!("window={replacement},"),
        );
        assert_ne!(changed, client);
        assert!(
            crozier::parity::compare_file(&context, "src/fern/client.py", &changed, &client)
                .unwrap()
                .diff()
                .is_some(),
            "{replacement}"
        );
    }
}

#[test]
fn property_metadata_survives_the_public_generation_pipeline() {
    let root = Path::new(env!("CARGO_MANIFEST_DIR")).join("docs/openapi-surface/handwritten");
    for (fixture, file, expected) in [
        (
            "compass-member-notes",
            "src/acme/types/compass.py",
            "Towards the southern horizon.",
        ),
        (
            "verified-seal",
            "src/acme/types/seal.py",
            "verified: typing.Optional[typing.Literal[True]]",
        ),
        (
            "nullable-observer-notes",
            "src/acme/types/read_records_response_observer.py",
            "Observer of the measurement.",
        ),
        (
            "required-marker-point",
            "src/acme/types/marker.py",
            "point: Point",
        ),
    ] {
        let source = std::fs::read_to_string(composed_model_fixture(&root, fixture)).unwrap();
        let files = render(&source);
        assert!(files[file].contains(expected), "{fixture}: {}", files[file]);
    }
    let source = std::fs::read_to_string(
        Path::new(env!("CARGO_MANIFEST_DIR"))
            .join("docs/fern-measurements/clients-extensions/gauge-public-fields/openapi.yml"),
    )
    .unwrap();
    let files = render(&source);
    assert!(!files["src/acme/types/gauge.py"].contains("calibration_note"));
    let required = source.replace(
        "      type: object\n",
        "      type: object\n      required: [display, calibration_note]\n",
    );
    let required_files = render(&required);
    assert!(!required_files["src/acme/types/gauge.py"].contains("calibration_note"));
    assert!(required_files["src/acme/types/gauge.py"].contains("display: str"));
    let source_dir = tempfile::tempdir().unwrap();
    let spec = source_dir.path().join("openapi.yml");
    std::fs::write(&spec, &required).unwrap();
    let mut parsed = crozier::openapi::load(&spec).unwrap();
    crozier::openapi::filter_ignored(&mut parsed);
    assert!(
        matches!(&parsed.components.schemas["Gauge"].required, crozier::openapi::RequiredNames::Listed(names) if names == &["display"])
    );
    let restored = source.replace("x-fern-ignore: true", "x-crozier-ignore: false");
    assert!(render(&restored)["src/acme/types/gauge.py"].contains("calibration_note"));
    let source = std::fs::read_to_string(
        Path::new(env!("CARGO_MANIFEST_DIR"))
            .join("docs/fern-measurements/superseded-fixtures/reservoir-ledger/openapi.yml"),
    )
    .unwrap();
    let files = render(&source);
    assert!(files["src/acme/raw_client.py"].contains("annotation=typing.Optional[Reservoir]"));
}

/// A fixture's document: hand-written, except those a registered real specification
/// has superseded.
fn composed_model_fixture(handwritten: &Path, fixture: &str) -> std::path::PathBuf {
    let superseded = Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("docs/fern-measurements/superseded-fixtures")
        .join(fixture);
    if superseded.is_dir() {
        superseded.join("openapi.yml")
    } else {
        handwritten.join(fixture).join("openapi.yml")
    }
}

#[test]
fn composed_models_keep_flat_fields_aliases_and_eager_superclasses() {
    let root = Path::new(env!("CARGO_MANIFEST_DIR")).join("docs/openapi-surface/handwritten");
    let cases = [
        (
            "circuit-readings",
            "reading",
            "class Reading(UniversalBaseModel):",
        ),
        ("garden-crown", "flower", "class Flower(Crown):"),
        (
            "artefact-catalogue",
            "artifact",
            "class Artifact(UniversalBaseModel):",
        ),
        (
            "sampling-branches",
            "reading",
            "rate: typing.Optional[int] = pydantic.Field(default=None)",
        ),
    ];
    for (fixture, module, expected) in cases {
        let spec = std::fs::read_to_string(composed_model_fixture(&root, fixture)).unwrap();
        let files = render(&spec);
        let model = &files[&format!("src/acme/types/{module}.py")];
        assert!(model.contains(expected), "{fixture}:\n{model}");
        if fixture == "garden-crown" {
            assert!(
                model.find("from .crown import Crown").unwrap()
                    < model.find("class Flower").unwrap()
            );
            assert!(!model.contains("update_forward_refs"));
        } else if fixture == "circuit-readings" {
            assert!(model.contains("update_forward_refs(Reading, Circuit=Circuit)"));
        } else if fixture == "artefact-catalogue" {
            assert_eq!(model.matches("mark: ").count(), 1);
            assert!(model.contains("height: typing.Optional[int]"));
            assert!(model.contains("drawer: typing.Optional[str]"));
        } else if fixture == "sampling-branches" {
            assert!(model.contains("Recorded sampling rate."));
            let changed = spec.replace(
                "rate:\n              not: {}",
                "rate:\n              type: string",
            );
            assert_ne!(
                changed, spec,
                "the positive redeclaration control must change the schema"
            );
            // Redeclared as a string in the second branch, `rate` keeps the
            // first branch's integer: inline union branches flatten with
            // first-branch precedence (#889), as Fern CLI 5.216.0 /
            // fern-python-sdk 5.42.0 types this document and the certified
            // `type-lowering/union-branch-flattening` measurement's RampMethod.
            let changed_files = render(&changed);
            let reading = &changed_files["src/acme/types/reading.py"];
            assert!(
                reading.contains("rate: typing.Optional[int] = pydantic.Field(default=None)")
                    && reading.contains("unit: typing.Optional[str]"),
                "{reading}"
            );
        }
    }
}

#[test]
fn flattened_cyclic_parent_reach_is_retained_only_for_that_shape() {
    let root = Path::new(env!("CARGO_MANIFEST_DIR")).join("docs/openapi-surface/handwritten");
    for (fixture, name, expected) in [
        ("circuit-readings", "Reading", vec!["Circuit"]),
        ("garden-crown", "Flower", vec![]),
        ("artefact-catalogue", "Artifact", vec![]),
    ] {
        let spec = composed_model_fixture(&root, fixture);
        let doc = crozier::openapi::load(&spec).unwrap();
        let config = crozier::config::GenerateConfig::new(
            spec,
            PathBuf::from("unused"),
            Some("acme".into()),
            Some("acme".into()),
            None,
            crozier::settings::ExtraFields::Allow,
            &doc.info.title,
        )
        .unwrap();
        let ir = crozier::ir::build(&doc, &config);
        let model = ir
            .types
            .iter()
            .find_map(|decl| match decl {
                crozier::ir::TypeDecl::Object(model) if model.name == name => Some(model),
                _ => None,
            })
            .expect("declared model");
        assert_eq!(model.reach_refs, expected);
        let files = crozier::emit::generate(&ir).unwrap();
        assert!(files
            .iter()
            .any(|file| file.contents.contains(&format!("class {name}("))));
    }
}

#[test]
fn material_register_formats_keep_their_certified_scalar_types() {
    let spec = include_str!("../docs/openapi-surface/handwritten/material-register/openapi.yml");
    let files = render(spec);
    let model = &files["src/acme/types/material.py"];
    for annotation in [
        "mass: typing.Optional[int] = None",
        "attributes: typing.Optional[typing.Any] = None",
        "density: typing.Optional[float] = None",
        "label: typing.Optional[str] = None",
    ] {
        assert!(model.contains(annotation), "missing {annotation}:\n{model}");
    }
    let unknown_formats = spec
        .replace("format: uint64", "format: unrecognized-number")
        .replace("format: json-string", "format: unrecognized-string");
    let files = render(&unknown_formats);
    let model = &files["src/acme/types/material.py"];
    assert!(
        model.contains("mass: typing.Optional[float] = None"),
        "{model}"
    );
    assert!(
        model.contains("attributes: typing.Optional[str] = None"),
        "{model}"
    );
}

#[test]
fn remote_model_types_resolve_through_a_real_http_document() {
    use std::io::{BufRead, BufReader, Write};
    let listener = std::net::TcpListener::bind("127.0.0.1:0").expect("loopback listener");
    let address = listener.local_addr().unwrap();
    let server = std::thread::spawn(move || {
        let (mut stream, _) = listener.accept().expect("schema request");
        let mut reader = BufReader::new(stream.try_clone().unwrap());
        let mut line = String::new();
        reader.read_line(&mut line).unwrap();
        assert!(line.starts_with("GET /models.yml "), "{line}");
        loop {
            line.clear();
            if reader.read_line(&mut line).unwrap() == 0 || line.trim().is_empty() {
                break;
            }
        }
        let body = include_str!(
            "../docs/fern-measurements/models-refs-remote/library-records/documents/models.yml"
        );
        write!(
            stream,
            "HTTP/1.1 200 OK\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{body}",
            body.len()
        )
        .unwrap();
    });
    let spec = include_str!(
        "../docs/fern-measurements/models-refs-remote/library-records/documents/openapi.yml"
    )
    .replace("@REMOTE_URL@", &format!("http://{address}"));
    let files = render(&spec);
    server.join().expect("the document was fetched once");
    let catalogue = &files["src/acme/types/catalogue.py"];
    assert!(
        catalogue.contains("curator: typing.Optional[Curator] = None"),
        "{catalogue}"
    );
    assert!(files.contains_key("src/acme/types/curator.py"));
    let client = &files["src/acme/client.py"];
    assert!(
        client.contains("from .types.curator import Curator"),
        "{client}"
    );
    assert!(!files
        .keys()
        .any(|path| path.contains("read_curator_response")));
}

/// [`render`] without the Fern refusal checks: the IR and emitter alone, for
/// a guard that only a document crozier refuses reaches.
fn render_ir(spec: &str) -> HashMap<String, String> {
    let dir = tempfile::tempdir().expect("tempdir");
    let path = dir.path().join("api.yml");
    std::fs::write(&path, spec).unwrap();
    let doc = crozier::openapi::load(&path).expect("document loads");
    let config = crozier::config::GenerateConfig::new(
        path,
        PathBuf::from("unused"),
        Some("acme".to_string()),
        Some("acme".to_string()),
        None,
        crozier::settings::ExtraFields::Allow,
        &doc.info.title,
    )
    .expect("config");
    crozier::emit::generate(&crozier::ir::build(&doc, &config))
        .expect("render succeeds")
        .into_iter()
        .map(|f| (f.path.to_string_lossy().into_owned(), f.contents))
        .collect()
}

/// [`render`] over a `.json` document, which the loader reads with serde_json.
fn render_json(spec: &str) -> HashMap<String, String> {
    let dir = tempfile::tempdir().expect("tempdir");
    let path = dir.path().join("api.json");
    std::fs::write(&path, spec).unwrap();
    render_files(GenerateArgs {
        spec: path,
        output: PathBuf::from("unused"),
        package_name: Some("acme".to_string()),
        project_name: Some("acme".to_string()),
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Packaged,
    })
    .expect("render succeeds")
    .into_iter()
    .map(|f| (f.path.to_string_lossy().into_owned(), f.contents))
    .collect()
}

fn render_package(spec: &str, package: &str) -> HashMap<String, String> {
    render_project(spec, package, package)
}

/// [`render_package`] with the distribution named `project`.
fn render_project(spec: &str, package: &str, project: &str) -> HashMap<String, String> {
    let dir = tempfile::tempdir().expect("tempdir");
    let path = dir.path().join("api.yml");
    std::fs::write(&path, spec).unwrap();
    render_files(GenerateArgs {
        spec: path,
        output: PathBuf::from("unused"),
        package_name: Some(package.to_string()),
        project_name: Some(project.to_string()),
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Packaged,
    })
    .expect("render succeeds")
    .into_iter()
    .map(|f| (f.path.to_string_lossy().into_owned(), f.contents))
    .collect()
}

#[test]
fn openapi_31_marimo_shapes_drive_fern_520_generation_paths() {
    let files = render(
        r#"openapi: 3.1.0
info: { title: Marimo shapes, version: 1.0.0 }
paths:
  /@file/{filename_and_length}:
    get:
      parameters:
        - { in: path, name: filename_and_length, required: true, schema: { type: string } }
      responses:
        '200':
          description: file
          content: { application/octet-stream: { schema: { type: string } } }
        '404': { description: Invalid byte length in virtual file request }
  /chat:
    post:
      parameters:
        - { in: header, name: Marimo-Session-Id, required: true, schema: { type: string } }
      requestBody:
        content: { application/json: { schema: { $ref: '#/components/schemas/ChatRequest' } } }
  /empty:
    post:
      requestBody:
        content: { application/json: { schema: { $ref: '#/components/schemas/EmptyRequest' } } }
      responses: { '204': { description: cleared } }
  /save:
    post:
      parameters:
        - { in: header, name: Marimo-Session-Id, required: true, schema: { type: string } }
      requestBody:
        content: { application/json: { schema: { $ref: '#/components/schemas/SaveRequest' } } }
      responses:
        '200':
          description: saved
          content: { text/plain: { schema: { type: string } } }
  /upload:
    post:
      requestBody:
        content: { multipart/form-data: { schema: { $ref: '#/components/schemas/UploadRequest' } } }
      responses: { '204': { description: uploaded } }
  /tutorial:
    post:
      requestBody:
        content: { application/json: { schema: { $ref: '#/components/schemas/TutorialRequest' } } }
      responses:
        '200':
          description: tuple map
          content: { application/json: { schema: { $ref: '#/components/schemas/TupleMap' } } }
  /wild:
    post:
      parameters:
        - { in: header, name: X-Required, required: true, schema: { type: string } }
        - { in: header, name: X-Optional, schema: { type: string }, example: optional }
        - { in: query, name: requiredQuery, required: true, schema: { type: string } }
      requestBody:
        content: { '*/*': { schema: { type: string } } }
      responses:
        '200':
          description: text
          content: { text/html: { schema: { type: string } } }
  /binary-query:
    get:
      parameters:
        - { in: header, name: Download-Token, required: true, schema: { type: string } }
        - { in: query, name: ids, required: true, schema: { type: array, items: { type: string } } }
      responses:
        '200':
          description: bytes
          content: { application/octet-stream: { schema: { type: string } } }
  /known:
    get:
      responses:
        '200':
          description: known union
          content: { application/json: { schema: { $ref: '#/components/schemas/KnownUnion' } } }
components:
  schemas:
    EmptyRequest: { type: object, properties: {}, required: [] }
    Base64String: { type: string, contentEncoding: base64 }
    ChatRequest:
      type: object
      required: [values]
      properties: { values: { type: array } }
    SaveRequest:
      type: object
      required: [config, names]
      properties:
        config: { type: object }
        names: { type: array, items: { type: string } }
    UploadRequest:
      type: object
      required: [type, name]
      properties:
        type: { type: string, enum: [file, directory] }
        name: { type: string }
        file: { type: [string, 'null'], format: binary }
    KnownUnion:
      anyOf:
        - type: object
          required: [kind]
          properties: { kind: { const: first }, value: { type: string } }
        - type: object
          required: [kind]
          properties: { kind: { const: second }, count: { type: integer } }
      discriminator: { propertyName: kind }
    TutorialRequest:
      type: object
      required: [tutorialId]
      properties:
        tutorialId:
          anyOf:
            - { type: string, enum: [dataflow, intro] }
            - { type: string, enum: [markdown-format] }
    TupleMap:
      type: object
      properties:
        values:
          type: object
          additionalProperties:
            type: array
            items: false
            prefixItems: [{ type: string }, {}]
    MalformedProperty:
      type: object
      properties: { value: null }
"#,
    );

    let client = &files["src/acme/client.py"];
    assert!(
        client.contains("filename_and_length=\"filename_and_length\""),
        "{client}"
    );
    assert!(
        client.contains("marimo_session_id=\"marimoSessionId\""),
        "{client}"
    );
    assert!(client.contains("names=[\"names\", \"names\"]"), "{client}");
    assert!(
        client.contains("config={\"config\": {\"key\": \"value\"}}"),
        "{client}"
    );
    assert!(
        client.contains("TutorialRequestTutorialIdZero.DATAFLOW"),
        "{client}"
    );
    assert!(!client.contains("request: EmptyRequest"), "{client}");
    assert!(!files["src/acme/types/__init__.py"].contains("from .upload_request_type"));
    assert!(files["src/acme/types/__init__.py"].contains("Base64String"));
}

#[test]
fn referenced_examples_cover_multipart_aliases_and_digit_leading_fields() {
    let files = render(
        r##"
openapi: 3.0.0
info:
  title: Referenced examples
  version: 1.0.0
paths:
  /parents/{parent}/children/{child}:
    parameters:
      - { in: path, name: child, required: true, schema: { type: string } }
      - { in: path, name: parent, required: true, schema: { type: string } }
    get:
      operationId: children.get
      tags: [children]
      responses:
        '204': { description: found }
  /contexts:
    post:
      operationId: contexts.create
      tags: [contexts]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ContextRequest'
          multipart/related:
            encoding:
              binaryData:
                contentType: application/octet-stream
            schema:
              $ref: '#/components/schemas/ContextMultipart'
      responses:
        '200':
          description: created
          content:
            application/json:
              schema:
                type: string
  /upload:
    post:
      operationId: uploads.create
      tags: [uploads]
      requestBody:
        required: true
        content:
          multipart/related:
            encoding:
              jsonData:
                contentType: application/json
              binaryData:
                contentType: application/octet-stream
            schema:
              $ref: '#/components/schemas/ContextMultipart'
      responses:
        '204':
          description: uploaded
  /wild:
    post:
      operationId: wild.send
      parameters:
        - in: query
          name: tags
          required: true
          schema:
            type: array
            items:
              type: string
        - in: header
          name: X-Trace
          required: true
          example: trace-1
          schema:
            type: string
      requestBody:
        required: true
        content:
          '*/*':
            schema:
              type: string
      responses:
        '204':
          description: sent
webhooks:
  context.changed:
    post:
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [id]
              properties:
                id:
                  type: string
                tags:
                  type: array
                  items:
                    type: string
      responses:
        '204':
          description: accepted
components:
  schemas:
    BearerContainer:
      type: string
    BaseContext:
      type: object
      properties:
        inherited:
          type: string
    ContextRequest:
      example:
        bearerSetup: [null, null]
        5gCauseValue: 0
      allOf:
        - $ref: '#/components/schemas/BaseContext'
        - type: object
          properties:
            bearerSetup:
              type: array
              items:
                $ref: '#/components/schemas/BearerContainer'
            5gCauseValue:
              type: integer
    ContextMultipart:
      type: object
      properties:
        jsonData:
          $ref: '#/components/schemas/ContextRequest'
        binaryData:
          type: string
          format: binary
"##,
    );

    let client = &files["src/acme/contexts/client.py"];
    // The example passes the keyword the method declares
    // (`digit-leading-property-example-keyword`), not Fern's `f_5g_cause_value`.
    assert!(
        client.contains("_5g_cause_value=0") && !client.contains("f_5g_cause_value=0"),
        "{client}"
    );
    assert!(
        client.contains("bearer_setup=[\"bearerSetup\", \"bearerSetup\"]"),
        "{client}"
    );
    let reference = &files["reference.md"];
    assert!(
        reference.contains("_5g_cause_value=0") && !reference.contains("f_value"),
        "{reference}"
    );

    let root_stream = render(
        r#"
openapi: 3.1.0
info: { title: Root stream, version: 1.0.0 }
paths:
  /events:
    get:
      operationId: stream
      responses:
        '200':
          description: events
          content:
            text/event-stream:
              schema: { type: string }
"#,
    );
    assert!(root_stream["src/acme/client.py"].contains("def stream"));
}

fn python_files_below(dir: &std::path::Path, out: &mut Vec<PathBuf>) {
    for entry in std::fs::read_dir(dir).unwrap() {
        let path = entry.unwrap().path();
        if path.is_dir() {
            python_files_below(&path, out);
        } else if path.extension().and_then(std::ffi::OsStr::to_str) == Some("py") {
            out.push(path);
        }
    }
}

/// A spec touching every type-mapping branch the emitter supports.
const RICH_SPEC: &str = r##"
openapi: 3.0.1
info:
  title: Rich API
components:
  schemas:
    Widget:
      type: object
      required:
        - id
      description: A widget with many field shapes.
      properties:
        id:
          type: string
        described:
          type: string
          description: A described optional field.
        list:
          type: array
          items:
            type: string
        when:
          type: string
          format: date-time
        day:
          type: string
          format: date
        ident:
          type: string
          format: uuid
        amount:
          type: number
        flag:
          type: boolean
        count:
          type: integer
        attributes:
          type: object
          additionalProperties:
            type: string
        owner:
          $ref: "#/components/schemas/Owner"
    Owner:
      type: object
      properties:
        name:
          type: string
    Color:
      type: string
      enum:
        - red
        - green
    Shape:
      description: A documented union.
      oneOf:
        - $ref: "#/components/schemas/Owner"
        - type: string
    Alias:
      type: string
"##;

#[test]
fn renders_all_expected_type_files() {
    let files = render(RICH_SPEC);
    for module in ["widget", "owner", "color", "shape", "alias"] {
        assert!(
            files.contains_key(&format!("src/acme/types/{module}.py")),
            "expected a file for {module}; got {:?}",
            files.keys().collect::<Vec<_>>()
        );
    }
    assert!(files.contains_key("src/acme/version.py"));
    assert!(files.contains_key("src/acme/py.typed"));
}

#[test]
fn object_fields_render_with_fern_conventions() {
    let files = render(RICH_SPEC);
    let widget = &files["src/acme/types/widget.py"];

    // Required field: no Optional, no default.
    assert!(widget.contains("\n    id: str\n"), "required id: {widget}");
    // Optional primitive: Optional + None default.
    assert!(widget.contains("count: typing.Optional[int] = None"));
    // Described field: pydantic.Field(default=None) + docstring line.
    assert!(widget.contains("described: typing.Optional[str] = pydantic.Field(default=None)"));
    assert!(widget.contains("A described optional field."));
    // Reserved name is munged and aliased; Fern carries the wire alias in
    // both its serialization metadata and pydantic's field metadata.
    assert!(widget.contains(
        "list_: typing_extensions.Annotated[\n        typing.Optional[typing.List[str]], FieldMetadata(alias=\"list\"), pydantic.Field(alias=\"list\")\n    ] = None"
    ), "aliased list field: {widget}");
    // Primitive mappings.
    assert!(widget.contains("when: typing.Optional[dt.datetime] = None"));
    assert!(widget.contains("day: typing.Optional[dt.date] = None"));
    // Fern's OpenAPI importer maps `format: uuid` to plain `str`.
    assert!(widget.contains("ident: typing.Optional[str] = None"));
    assert!(widget.contains("amount: typing.Optional[float] = None"));
    assert!(widget.contains("flag: typing.Optional[bool] = None"));
    assert!(widget.contains("attributes: typing.Optional[typing.Dict[str, str]] = None"));
    assert!(widget.contains("owner: typing.Optional[Owner] = None"));
}

#[test]
fn import_block_follows_ferns_two_group_order() {
    let files = render(RICH_SPEC);
    let widget = &files["src/acme/types/widget.py"];
    // Stdlib group first (datetime/typing/uuid), blank line, then third-party +
    // local froms with no blank line between them.
    let expected_head = "\
import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .owner import Owner
";
    assert!(
        widget.contains(expected_head),
        "import ordering mismatch:\n{widget}"
    );
}

#[test]
fn union_alias_and_scalar_alias_render() {
    let files = render(RICH_SPEC);
    let shape = &files["src/acme/types/shape.py"];
    assert!(shape.contains("Shape = typing.Union[Owner, str]"));
    assert!(!shape.contains("A documented union."), "{shape}");
    assert!(files["src/acme/types/alias.py"].contains("Alias = str"));
}

#[test]
fn string_enum_renders_as_enum_class() {
    // crozier renders an OpenAPI string enum as Fern's compatibility `StrEnum`
    // `enum_type: python_enums` shape), with SCREAMING_SNAKE members over the wire
    // values and a `visit` dispatch method — not an open `Literal` union.
    let files = render(RICH_SPEC);
    let color = &files["src/acme/types/color.py"];
    assert!(color.contains("from ..core import enum"), "{color}");
    assert!(color.contains("class Color(enum.StrEnum):"), "{color}");
    assert!(color.contains("    RED = \"red\"\n"), "{color}");
    assert!(color.contains("    GREEN = \"green\"\n"), "{color}");
    assert!(
        color.contains("    def visit(self, red: typing.Callable[[], T_Result], green: typing.Callable[[], T_Result]) -> T_Result:"),
        "{color}"
    );
    assert!(
        color.contains("        if self is Color.RED:\n            return red()\n"),
        "{color}"
    );
    assert!(
        !color.contains("typing.Literal"),
        "no Literal union: {color}"
    );
}

/// A component enum (with a description and a value needing escapes), a
/// hoisted inline-property enum, an enum header (a component, since Fern
/// refuses an inline enum header schema) on one of two operations, so it stays
/// that method's argument, and a request example that names enum values.
const LITERAL_ENUM_SPEC: &str = r#"openapi: 3.0.0
info:
  title: Pets
paths:
  /pets:
    post:
      operationId: createPet
      tags: [Pets]
      parameters:
        - name: X-Mode
          in: header
          required: true
          schema: { $ref: '#/components/schemas/Mode' }
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: '#/components/schemas/Pet' }
            example: { status: active, size: large }
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema: { $ref: '#/components/schemas/Pet' }
  /pets/count:
    get:
      operationId: countPets
      tags: [Pets]
      responses:
        '204':
          description: Counted.
components:
  schemas:
    Mode:
      type: string
      enum: [fast, slow]
    Status:
      type: string
      description: The pet's status.
      enum: [active, 'say "hi" \ there']
    Pet:
      type: object
      required: [status, size]
      properties:
        status: { $ref: '#/components/schemas/Status' }
        size:
          type: string
          enum: [small, large]
"#;

fn render_enum_type(enum_type: crozier::settings::EnumType) -> HashMap<String, String> {
    let dir = tempfile::tempdir().expect("tempdir");
    let path = dir.path().join("api.yml");
    std::fs::write(&path, LITERAL_ENUM_SPEC).unwrap();
    render_files(GenerateArgs {
        spec: path,
        output: PathBuf::from("unused"),
        package_name: Some("acme".to_string()),
        project_name: Some("acme".to_string()),
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Packaged,
    })
    .expect("render succeeds")
    .into_iter()
    .map(|f| (f.path.to_string_lossy().into_owned(), f.contents))
    .collect()
}

#[test]
fn literal_enums_render_as_open_literal_unions_throughout_the_sdk() {
    let files = render_enum_type(crozier::settings::EnumType::Literals);
    // The module is one alias over the escaped values (which ruff requotes), with
    // no description, no class and no `core` import.
    let status = &files["src/acme/types/status.py"];
    assert!(
        status.ends_with(
            "import typing\n\nStatus = typing.Union[typing.Literal[\"active\", 'say \"hi\" \\\\ there'], typing.Any]\n"
        ),
        "{status}"
    );
    assert!(!status.contains("pet's status"), "{status}");
    assert!(
        files["src/acme/types/pet_size.py"]
            .contains("PetSize = typing.Union[typing.Literal[\"small\", \"large\"], typing.Any]"),
        "{}",
        files["src/acme/types/pet_size.py"]
    );
    // Fern ships the StrEnum base only for enum classes.
    assert!(!files.contains_key("src/acme/core/enum.py"));
    // A literal header is a plain string.
    let raw = &files["src/acme/pets/raw_client.py"];
    assert!(
        raw.contains("\"X-Mode\": str(mode) if mode is not None else None"),
        "{raw}"
    );
    // Examples pass strings — the header's first value, the request example's
    // values — and import no enum.
    let client = &files["src/acme/pets/client.py"];
    for expected in ["mode=\"fast\"", "status=\"active\"", "size=\"large\""] {
        assert!(client.contains(expected), "{expected}: {client}");
    }
    // The example's own imports name only the client, never an enum.
    assert!(
        client.contains("        from acme import AcmeApi\n"),
        "{client}"
    );
    assert!(!client.contains("from acme.pets import"), "{client}");
}

#[test]
fn python_enums_stay_the_default_class_form() {
    let files = render_enum_type(crozier::settings::EnumType::PythonEnums);
    assert!(files["src/acme/types/status.py"].contains("class Status(enum.StrEnum):"));
    assert!(files.contains_key("src/acme/core/enum.py"));
    // A component enum header is typed by its class and sent as its member value.
    let raw = &files["src/acme/pets/raw_client.py"];
    assert!(raw.contains("mode: Mode,"), "{raw}");
    assert!(
        raw.contains("\"X-Mode\": mode.value if mode is not None else None"),
        "{raw}"
    );
    let client = &files["src/acme/pets/client.py"];
    for expected in [
        "mode=Mode.FAST",
        "status=Status.ACTIVE",
        "size=PetSize.LARGE",
    ] {
        assert!(client.contains(expected), "{expected}: {client}");
    }
}

#[test]
fn version_uses_project_name() {
    let files = render(RICH_SPEC);
    assert_eq!(
        files["src/acme/version.py"],
        "from importlib import metadata\n\n__version__ = metadata.version(\"acme\")\n"
    );
}

#[test]
fn generate_writes_files_to_disk() {
    let dir = tempfile::tempdir().expect("tempdir");
    let spec = dir.path().join("api.yml");
    std::fs::write(&spec, RICH_SPEC).unwrap();
    let out = dir.path().join("out");
    let files = generate(GenerateArgs {
        spec,
        output: out.clone(),
        package_name: Some("acme".to_string()),
        project_name: None,
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Packaged,
    })
    .expect("generate succeeds");
    assert!(!files.is_empty());
    assert!(out.join("src/acme/types/widget.py").is_file());
    // project_name defaults to package_name when omitted.
    let version = std::fs::read_to_string(out.join("src/acme/version.py")).unwrap();
    assert!(version.contains("metadata.version(\"acme\")"));
}

#[test]
fn default_package_name_derives_from_title() {
    // No package/project override: names come from the title.
    let dir = tempfile::tempdir().expect("tempdir");
    let spec = dir.path().join("api.yml");
    std::fs::write(&spec, "openapi: 3.0.0\ninfo:\n  title: My Cool API\ncomponents:\n  schemas:\n    A:\n      type: string\n").unwrap();
    let files = render_files(GenerateArgs {
        spec,
        output: PathBuf::from("unused"),
        package_name: None,
        project_name: None,
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Packaged,
    })
    .unwrap();
    assert!(files.iter().any(|f| f.path.starts_with("src/my_cool_api")));
}

#[test]
fn unique_items_array_keeps_list_semantics_with_or_without_an_array_default() {
    let files = render(
        "openapi: 3.0.0\ninfo:\n  title: S\ncomponents:\n  schemas:\n    Obj:\n      type: object\n      properties:\n        tags:\n          type: array\n          uniqueItems: true\n          items:\n            type: string\n        status:\n          type: array\n          uniqueItems: true\n          default: []\n          items:\n            type: string\n",
    );
    assert!(
        files["src/acme/types/obj.py"].contains("tags: typing.Optional[typing.List[str]] = None")
    );
    assert!(
        files["src/acme/types/obj.py"].contains("status: typing.Optional[typing.List[str]] = None")
    );
}

#[test]
fn any_of_named_schema_renders_union_alias() {
    let files = render(
        "openapi: 3.0.0\ninfo:\n  title: U\ncomponents:\n  schemas:\n    Leaf:\n      type: object\n      properties:\n        v:\n          type: string\n    Either:\n      anyOf:\n        - $ref: \"#/components/schemas/Leaf\"\n        - type: integer\n",
    );
    assert!(files["src/acme/types/either.py"].contains("Either = typing.Union[Leaf, int]"));
}

#[test]
fn enum_with_non_string_type_is_not_an_enum_class() {
    // An enum on a non-string type falls through to the scalar/alias path rather
    // than an enum class.
    let files = render(
        "openapi: 3.0.0\ninfo:\n  title: E\ncomponents:\n  schemas:\n    Level:\n      type: integer\n      enum: [1, 2, 3]\n",
    );
    assert!(!files["src/acme/types/level.py"].contains("enum.Enum"));
}

#[test]
fn openapi_31_nullable_type_list_uses_primary() {
    // OpenAPI 3.1 `type: [string, "null"]` — the primary type is `string`.
    let files = render(
        "openapi: 3.1.0\ninfo:\n  title: N\ncomponents:\n  schemas:\n    Obj:\n      type: object\n      properties:\n        maybe:\n          type: [string, \"null\"]\n",
    );
    assert!(files["src/acme/types/obj.py"].contains("maybe: typing.Optional[str] = None"));
}

#[test]
fn additional_properties_true_maps_to_open_dict() {
    let files = render(
        "openapi: 3.0.0\ninfo:\n  title: A\ncomponents:\n  schemas:\n    Bag:\n      type: object\n      properties:\n        data:\n          type: object\n          additionalProperties: true\n",
    );
    // Fern types an open map (`additionalProperties: true`) as a dict to unknown.
    assert!(files["src/acme/types/bag.py"]
        .contains("data: typing.Optional[typing.Dict[str, typing.Any]] = None"));
}

#[test]
fn required_documented_field_uses_empty_pydantic_field() {
    // A required field with a description carries `pydantic.Field()` (no default),
    // unlike an optional documented field (`pydantic.Field(default=None)`).
    let files = render(
        "openapi: 3.0.0\ninfo:\n  title: D\ncomponents:\n  schemas:\n    Obj:\n      type: object\n      required: [name]\n      properties:\n        name:\n          type: string\n          description: The name.\n",
    );
    let obj = &files["src/acme/types/obj.py"];
    assert!(obj.contains("name: str = pydantic.Field()"), "{obj}");
    assert!(obj.contains("The name."));
}

#[test]
fn nullable_scalar_alias_is_optional() {
    // A top-level `nullable` scalar becomes an `Optional[..]` alias.
    let files = render(
        "openapi: 3.0.0\ninfo:\n  title: N\ncomponents:\n  schemas:\n    Maybe:\n      type: string\n      nullable: true\n",
    );
    assert!(files["src/acme/types/maybe.py"].contains("Maybe = typing.Optional[str]"));
}

#[test]
fn unknown_schema_maps_to_any_with_field_absence_modeled_separately() {
    // Fern renders an empty alias and a required unknown field as bare `Any`.
    // A containing field adds one Optional only when the property may be absent.
    let files = render(
        "openapi: 3.0.0\ninfo:\n  title: U\ncomponents:\n  schemas:\n    Unknown: {}\n    Holder:\n      type: object\n      required: [value]\n      properties:\n        value: {}\n        other: {}\n    Patch:\n      type: object\n      properties:\n        value: {}\n",
    );
    assert!(files["src/acme/types/unknown.py"].contains("Unknown = typing.Any"));
    assert!(
        files["src/acme/types/holder.py"].contains("value: typing.Any\n"),
        "{}",
        files["src/acme/types/holder.py"]
    );
    assert!(
        files["src/acme/types/holder.py"].contains("other: typing.Optional[typing.Any] = None"),
        "{}",
        files["src/acme/types/holder.py"]
    );
    assert!(
        files["src/acme/types/patch.py"].contains("value: typing.Optional[typing.Any] = None"),
        "{}",
        files["src/acme/types/patch.py"]
    );
}

#[test]
fn nullable_map_makes_value_type_optional() {
    // Fern makes a nullable map's value optional too.
    let files = render(
        "openapi: 3.0.0\ninfo:\n  title: M\ncomponents:\n  schemas:\n    Obj:\n      type: object\n      properties:\n        m:\n          type: object\n          additionalProperties:\n            type: string\n          nullable: true\n",
    );
    assert!(
        files["src/acme/types/obj.py"]
            .contains("m: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None"),
        "{}",
        files["src/acme/types/obj.py"]
    );
}

#[test]
fn wide_string_enum_wraps_like_ruff() {
    // A string enum with many members: the members list one-per-line, and the
    // `visit` signature — too wide for ruff's 120-col limit — explodes one callback
    // parameter per line.
    let members: Vec<String> = (0..12)
        .map(|i| format!("        - VALUE_NUMBER_{i:02}_WITH_PADDING\n"))
        .collect();
    let spec = format!(
        "openapi: 3.0.0\ninfo:\n  title: W\ncomponents:\n  schemas:\n    Big:\n      type: string\n      enum:\n{}",
        members.concat()
    );
    let big = render(&spec)["src/acme/types/big.py"].clone();
    assert!(big.contains("class Big(enum.StrEnum):"), "{big}");
    assert!(
        big.contains("    VALUE_NUMBER00WITH_PADDING = \"VALUE_NUMBER_00_WITH_PADDING\"\n"),
        "{big}"
    );
    // ruff explodes the wide `visit` signature: `def visit(` then `self,` and each
    // callback parameter on its own line.
    assert!(
        big.contains("    def visit(\n        self,\n"),
        "exploded visit: {big}"
    );
    assert!(
        big.contains("        value_number00with_padding: typing.Callable[[], T_Result],\n"),
        "{big}"
    );
    assert!(
        big.contains("        if self is Big.VALUE_NUMBER00WITH_PADDING:\n"),
        "{big}"
    );
}

#[test]
fn emits_endpoint_package_markers_with_fern_module_names() {
    // An underscore-bearing operationId groups by its prefix (snake-cased) only when
    // that prefix *is* the tag (`my_group_doThing` under `MyGroup`); when the prefix
    // differs from the tag, Fern groups by the **tag** instead (`soloThing_doOther`
    // under `Solo` → `solo`, not `solothing` — bunq's `SCREAMING_Mixed` operationIds).
    // A groupless operationId is grouped by its first tag. With no tag, Fern keeps
    // the operation on the package-root client.
    let spec = "\
openapi: 3.0.0
info:
  title: E
paths:
  /a:
    post:
      operationId: my_group_doThing
      tags: [MyGroup]
  /b:
    get:
      operationId: soloThing_doOther
      tags: [Solo]
  /c:
    get:
      operationId: getWidgets
      tags: [Bare Things]
  /d:
    get:
      operationId: bareid
";
    let files = render(spec);
    // grouped-prefix==tag→prefix, grouped-prefix≠tag→tag, groupless→tag.
    for module in ["my_group", "solo", "bare_things"] {
        let init = files
            .get(&format!("src/acme/{module}/__init__.py"))
            .unwrap_or_else(|| panic!("expected {module}/__init__.py; got {:?}", files.keys()));
        assert_eq!(init, "\n\n\n\n", "{module} marker");
    }
    assert!(!files.contains_key("src/acme/bareid/__init__.py"));
}

/// A spec whose paths exercise the raw-client emitter: one emittable module
/// (`things`, two no-body operations — a path-param GET returning a model and a
/// described GET returning a scalar) alongside modules that are *not* emittable
/// (a query param, a request body, a non-2xx response, an empty response), so
/// only the supported module produces a `raw_client.py`.
const ENDPOINTS_SPEC: &str = r##"
openapi: 3.0.0
info:
  title: Ep API
components:
  schemas:
    Thing:
      type: object
      properties:
        name:
          type: string
paths:
  /things/{id}:
    get:
      operationId: things_getById
      tags: [Things]
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: string
      responses:
        "200":
          description: ""
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Thing"
  /things:
    get:
      description: Count the things.
      operationId: things_count
      tags: [Things]
      responses:
        "200":
          content:
            application/json:
              schema:
                type: integer
  /search:
    get:
      operationId: query_run
      tags: [Query]
      parameters:
        - name: q
          in: query
          schema:
            type: string
      responses:
        "200":
          content:
            application/json:
              schema:
                type: string
  /create:
    post:
      operationId: body_create
      tags: [Body]
      requestBody:
        content:
          application/json:
            schema:
              type: string
      responses:
        "200":
          content:
            application/json:
              schema:
                type: string
  /boom:
    get:
      operationId: err_get
      tags: [Err]
      responses:
        "404":
          content:
            application/json:
              schema:
                type: string
  /ping:
    get:
      operationId: noresp_get
      tags: [Noresp]
      responses:
        "204":
          description: no content
"##;

#[test]
fn emits_raw_client_only_for_supported_modules() {
    let files = render(ENDPOINTS_SPEC);

    let raw = files
        .get("src/acme/things/raw_client.py")
        .expect("things raw_client");
    // `err` declares only a non-2xx (404) response. It used to be silently dropped
    // (issue #43); now it emits a raw client whose method raises the typed
    // `NotFoundError` over the `ApiError` fallback.
    let err = files
        .get("src/acme/err/raw_client.py")
        .expect("err raw_client");
    assert!(err.contains("if _response.status_code == 404:"), "{err}");
    assert!(err.contains("raise NotFoundError("), "{err}");
    assert!(files.contains_key("src/acme/err/__init__.py"));

    // A 2xx response with no content (204) is supported and returns `None`.
    let noresp = files
        .get("src/acme/noresp/raw_client.py")
        .expect("noresp raw_client");
    assert!(noresp.contains("-> HttpResponse[None]:"), "{noresp}");
    assert!(
        noresp.contains("return HttpResponse(response=_response, data=None)"),
        "{noresp}"
    );

    // A query-parameter-only operation is now supported: the param becomes a
    // keyword-only optional argument and a `params={...}` entry.
    let query = files
        .get("src/acme/query/raw_client.py")
        .expect("query raw_client");
    assert!(query.contains("def run("), "{query}");
    assert!(query.contains("q: typing.Optional[str] = None,"), "{query}");
    assert!(query.contains("params={"), "{query}");
    assert!(query.contains("\"q\": q,"), "{query}");

    // A bare scalar request body serializes as `json=request` with the `OMIT`
    // sentinel and — being a scalar — no content-type header.
    let body = files
        .get("src/acme/body/raw_client.py")
        .expect("body raw_client");
    assert!(
        body.contains("OMIT = typing.cast(typing.Any, ...)"),
        "{body}"
    );
    // Fern treats a schema-bearing JSON body as required unless the document
    // explicitly marks it optional.
    assert!(body.contains("request: str"), "{body}");
    assert!(!body.contains("request: typing.Optional[str]"), "{body}");
    assert!(body.contains("json=request,"), "{body}");
    assert!(body.contains("omit=OMIT,"), "{body}");
    assert!(!body.contains("content-type"), "{body}");

    // Sync + async classes, both operations, the path-param f-string URL and the
    // response-type import, and the scalar return.
    assert!(raw.contains("class RawThingsClient:"), "{raw}");
    assert!(raw.contains("class AsyncRawThingsClient:"), "{raw}");
    assert!(raw.contains("from ..types.thing import Thing"), "{raw}");
    assert!(raw.contains("from ..core.jsonable_encoder import encode_path_param"));
    // `things_getById`: a single-segment group, so the method name is the
    // lowercased suffix; the path param drives an f-string URL and `HttpResponse[Thing]`.
    assert!(raw.contains("def getbyid("), "{raw}");
    assert!(raw.contains("f\"things/{encode_path_param(id)}\""), "{raw}");
    assert!(raw.contains("-> HttpResponse[Thing]:"), "{raw}");
    assert!(raw.contains("async def getbyid("), "{raw}");
    // `things_count`: no params, a scalar `int` response, and its description
    // becomes the docstring summary line.
    assert!(raw.contains("def count("), "{raw}");
    assert!(raw.contains("\"things\""), "{raw}");
    assert!(raw.contains("-> HttpResponse[int]:"), "{raw}");
    assert!(raw.contains("Count the things."), "{raw}");
}

/// A `$ref` enum body (content-type header) plus a `uuid` scalar body (gated out,
/// so its module never emits).
const BODY_SPEC: &str = r##"
openapi: 3.0.0
info:
  title: Body API
components:
  schemas:
    Weather:
      title: Weather
      type: string
      enum: [SUNNY, RAINING]
    Pet:
      oneOf:
        - type: object
          properties: {bark: {type: string}}
        - type: object
          properties: {meow: {type: string}}
paths:
  /enum:
    post:
      operationId: enum_send
      tags: [Enum]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/Weather"
      responses:
        "200":
          content:
            application/json:
              schema:
                type: string
  /union:
    post:
      operationId: union_send
      tags: [Union]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/Pet"
      responses:
        "200":
          content:
            application/json:
              schema:
                type: string
  /uid:
    post:
      operationId: uid_send
      tags: [Uid]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: string
              format: uuid
      responses:
        "200":
          content:
            application/json:
              schema:
                type: string
"##;

#[test]
fn named_enum_and_uuid_bodies_carry_content_type() {
    let files = render(BODY_SPEC);

    // A `$ref` enum body: `request: Weather`, `json=request`, and the
    // content-type header — a titled target keeps it, where an untitled one
    // riding no parameter collapses to its bare type name and loses it (see
    // `marimo_plugins_null_unknown_and_propertyless_components`).
    let enum_client = files
        .get("src/acme/enum/raw_client.py")
        .expect("enum raw_client");
    assert!(
        enum_client.contains("*, request: Weather,"),
        "{enum_client}"
    );
    assert!(
        enum_client.contains("from ..types.weather import Weather"),
        "{enum_client}"
    );
    assert!(enum_client.contains("json=request,"), "{enum_client}");
    assert!(
        enum_client.contains("\"content-type\": \"application/json\","),
        "{enum_client}"
    );

    // A `$ref` union body serializes through the convert wrapper (write
    // direction), with the annotation naming the union type.
    let union = files
        .get("src/acme/union/raw_client.py")
        .expect("union raw_client");
    assert!(union.contains("*, request: Pet,"), "{union}");
    assert!(
        union.contains(
            "json=convert_and_respect_annotation_metadata(object_=request, annotation=Pet, direction=\"write\"),"
        ),
        "{union}"
    );
    assert!(
        union.contains("from ..core.serialization import convert_and_respect_annotation_metadata"),
        "{union}"
    );

    // A `format: uuid` body renders as `str` but — unlike a plain scalar — carries
    // the content-type header.
    let uid = files
        .get("src/acme/uid/raw_client.py")
        .expect("uid raw_client");
    assert!(uid.contains("*, request: str,"), "{uid}");
    assert!(uid.contains("json=request,"), "{uid}");
    assert!(
        uid.contains("\"content-type\": \"application/json\","),
        "{uid}"
    );
}

/// A header parameter (with the `X-` custom-header prefix) plus a scalar body and
/// a 204 response.
const HEADER_SPEC: &str = r##"
openapi: 3.0.0
info:
  title: Header API
paths:
  /h:
    post:
      operationId: hdr_send
      tags: [Hdr]
      parameters:
        - name: X-My-Header
          in: header
          required: true
          schema:
            type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: string
      responses:
        "204":
          description: ""
  /h/status:
    get:
      operationId: hdr_status
      tags: [Hdr]
      responses:
        "204":
          description: ""
"##;

/// The header rides one of two operations, so it stays that method's argument
/// rather than being promoted to the client.
#[test]
fn header_param_strips_x_prefix_and_forces_content_type() {
    let files = render(HEADER_SPEC);
    let hdr = files
        .get("src/acme/hdr/raw_client.py")
        .expect("hdr raw_client");

    // The `X-` prefix is dropped for the Python name; the wire name stays the key.
    assert!(hdr.contains("my_header: str,"), "{hdr}");
    assert!(
        hdr.contains("\"X-My-Header\": str(my_header) if my_header is not None else None,"),
        "{hdr}"
    );
    // A scalar body would normally omit the content-type header, but an
    // accompanying header param forces it on.
    assert!(
        hdr.contains("\"content-type\": \"application/json\","),
        "{hdr}"
    );
    // The 204 response returns `None`.
    assert!(hdr.contains("-> HttpResponse[None]:"), "{hdr}");
}

#[test]
fn emits_core_runtime_with_substituted_sdk_name() {
    let files = render(RICH_SPEC);
    // The static core runtime is emitted alongside the type layer.
    assert!(files.contains_key("src/acme/core/http_client.py"));
    assert!(files.contains_key("src/acme/core/pydantic_utilities.py"));
    assert!(files.contains_key("src/acme/core/http_sse/_api.py"));
    // client_wrapper carries the substituted SDK name (project name) and version
    // under crozier's own header prefix; no placeholder remains.
    let cw = &files["src/acme/core/client_wrapper.py"];
    assert!(cw.contains("\"X-Crozier-SDK-Name\": \"acme\""), "{cw}");
    assert!(cw.contains("\"X-Crozier-SDK-Version\": \"0.0.0\""), "{cw}");
    assert!(
        !cw.contains("@@CROZIER"),
        "placeholder left unsubstituted: {cw}"
    );
    assert!(cw.contains("\"X-Crozier-Runtime\""), "{cw}");
    assert!(cw.contains("\"X-Crozier-Platform\""), "{cw}");
    assert!(
        cw.contains("base_max_retries=self.get_max_retries()"),
        "{cw}"
    );
    assert!(cw.contains("logging_config=self._logging"), "{cw}");
    assert!(
        cw.contains("async_base_headers=self.async_get_headers"),
        "{cw}"
    );

    let client_files = render(HEADER_SPEC);
    let client = &client_files["src/acme/client.py"];
    assert!(
        client.contains("max_retries: typing.Optional[int] = None"),
        "{client}"
    );
    assert!(
        client.contains("stream_reconnection_enabled: typing.Optional[bool] = None"),
        "{client}"
    );
    assert!(
        client.contains("logging: typing.Optional[typing.Union[LogConfig, Logger]] = None"),
        "{client}"
    );
    assert!(
        client.contains("def _make_default_async_client("),
        "{client}"
    );

    let init = &client_files["src/acme/__init__.py"];
    assert!(init.contains("DefaultAioHttpClient"), "{init}");
    assert!(init.contains("DefaultAsyncHttpxClient"), "{init}");
}

#[test]
fn oneof_hoists_inline_object_variants() {
    // A oneOf with inline-object variants: each is hoisted using its distinguishing
    // property when one exists, otherwise `{Name}{Ordinal}`.
    // Variant 0 uses allOf (a $ref base + an inline enum property); variant 1 is
    // a plain inline object.
    let spec = "\
openapi: 3.0.0
info:
  title: H
components:
  schemas:
    Dog:
      type: object
      properties:
        name:
          type: string
    Pet:
      oneOf:
        - type: object
          required:
            - kind
          allOf:
            - type: object
              properties:
                kind:
                  type: string
                  enum:
                    - dog
            - $ref: \"#/components/schemas/Dog\"
        - type: object
          properties:
            meow:
              type: boolean
        - $ref: \"#/components/schemas/Dog\"
        - type: string
";
    let files = render(spec);
    // Inline-object variants are hoisted; a $ref variant and a scalar variant
    // stay inline in the union.
    assert!(
        files["src/acme/types/pet.py"].contains("Pet = typing.Union[PetZero, PetMeow, Dog, str]"),
        "{}",
        files["src/acme/types/pet.py"]
    );
    // Variant 0: inherits its $ref base, with the inline enum hoisted and required.
    let zero = &files["src/acme/types/pet_zero.py"];
    assert!(zero.contains("class PetZero(Dog):"), "{zero}");
    assert!(zero.contains("    kind: PetZeroKind\n"), "{zero}");
    let kind = &files["src/acme/types/pet_zero_kind.py"];
    assert!(kind.contains("class PetZeroKind(enum.StrEnum):"), "{kind}");
    assert!(kind.contains("    DOG = \"dog\"\n"), "{kind}");
    // Variant 1: no base, so it extends UniversalBaseModel; its field is optional.
    let one = &files["src/acme/types/pet_meow.py"];
    assert!(one.contains("class PetMeow(UniversalBaseModel):"), "{one}");
    assert!(one.contains("meow: typing.Optional[bool] = None"), "{one}");
}

#[test]
fn object_with_only_additional_properties_is_a_dict_alias() {
    // A `type: object` with `additionalProperties` and no declared properties is
    // a map alias, not an (empty) model.
    let files = render(
        "openapi: 3.0.0\ninfo:\n  title: M\ncomponents:\n  schemas:\n    Bag:\n      type: object\n      additionalProperties:\n        type: string\n",
    );
    assert!(files["src/acme/types/bag.py"].contains("Bag = typing.Dict[str, str]"));
}

#[test]
fn named_explicit_empty_properties_is_model_while_omitted_is_dict_alias() {
    let files = render(
        "openapi: 3.0.0\ninfo:\n  title: M\ncomponents:\n  schemas:\n    Closed:\n      type: object\n      properties: {}\n    Open:\n      type: object\n",
    );
    let closed = &files["src/acme/types/closed.py"];
    assert!(
        closed.contains("class Closed(UniversalBaseModel):"),
        "{closed}"
    );
    assert!(closed.contains("extra=\"allow\""), "{closed}");
    assert!(files["src/acme/types/open.py"].contains("Open = typing.Dict[str, typing.Any]"));
}

#[test]
fn empty_title_falls_back_to_client_package() {
    let dir = tempfile::tempdir().expect("tempdir");
    let spec = dir.path().join("api.yml");
    std::fs::write(
        &spec,
        "openapi: 3.0.0\ninfo:\n  title: \"\"\ncomponents:\n  schemas:\n    A:\n      type: string\n",
    )
    .unwrap();
    let files = render_files(GenerateArgs {
        spec,
        output: PathBuf::from("unused"),
        package_name: None,
        project_name: None,
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Packaged,
    })
    .unwrap();
    assert!(files.iter().any(|f| f.path.starts_with("src/client")));
}

fn render_registered_request_source(api: &str) -> HashMap<String, String> {
    let source = Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("tests/fixtures/corpus-sources")
        .join(api)
        .join("openapi.json");
    render(&std::fs::read_to_string(source).expect("read registered publisher source"))
}

fn generated_python_method<'a>(raw: &'a str, operation: &str) -> &'a str {
    raw.split_once(&format!("\n    def {operation}("))
        .expect("registered operation is generated")
        .1
        .split("\n    def ")
        .next()
        .expect("method body")
}

#[test]
fn renders_appwrite_functions_create_inline_fields() {
    let files = render_registered_request_source("appwrite.io-server");
    let create = generated_python_method(&files["src/acme/functions/raw_client.py"], "create");
    assert!(create.contains("json={"));
    assert!(create.contains("timeout: typing.Optional[int] = OMIT"));
    assert!(create.contains("execute: typing.Sequence[str]"));
    assert!(create.contains("events: typing.Optional[typing.Sequence[str]] = OMIT"));
}

#[test]
fn renders_milvus_vector_insert_with_per_field_conversion() {
    let files = render_registered_request_source("milvus-restful-v2-3");
    let insert = generated_python_method(
        &files["src/acme/vector_operations_v2/raw_client.py"],
        "insert",
    );
    assert!(insert.contains("\"data\": convert_and_respect_annotation_metadata("));
    assert!(insert.contains("object_=data, annotation=PostV2VectordbEntitiesInsertRequestData"));
}

#[test]
fn renders_komga_book_metadata_batch_with_object_map_conversion() {
    let files = render_registered_request_source("komga");
    let raw = &files["src/acme/books/raw_client.py"];
    let update = generated_python_method(raw, "update_book_metadata_by_batch");
    assert!(update.contains("request: typing.Dict[str, BookMetadataUpdateDto]"));
    assert!(update.contains("json=convert_and_respect_annotation_metadata("));
    assert!(update.contains("annotation=typing.Dict[str, BookMetadataUpdateDto]"));
}

#[test]
fn renders_komga_get_all_books_with_array_query_typing() {
    let files = render_registered_request_source("komga");
    let get = generated_python_method(
        &files["src/acme/books/raw_client.py"],
        "get_all_books_deprecated",
    );
    assert!(get.contains("library_id: typing.Optional[typing.Union[str, typing.Sequence[str]]]"));
    assert!(get.contains("\"library_id\": library_id"));
}

#[test]
fn renders_qakka_send_message_binary_with_its_queue_path() {
    let files = render_registered_request_source("apache.org-qakka");
    let send = generated_python_method(
        &files["src/acme/queues/raw_client.py"],
        "send_message_binary",
    );
    assert!(send.contains("queue_name: str"));
    assert!(send.contains("encode_path_param(queue_name)"));
    assert!(send.contains("content=request,"));
    assert!(send.contains("\"content-type\": \"application/octet-stream\","));
}

#[test]
fn renders_nextgen_care_team_post_with_a_required_unknown_body_and_typed_error() {
    let files = render_registered_request_source("nextgen");
    let post = generated_python_method(
        &files["src/acme/care_team_members/raw_client.py"],
        "post_base_url_persons_person_id_chart_care_team_members",
    );
    assert!(post.contains("request: typing.Any,"));
    assert!(!post.contains("request: typing.Optional[typing.Any] = None"));
    assert!(post.contains("json=request,"));
    assert!(post.contains("if _response.status_code == 400:"));
    assert!(post.contains("raise BadRequestError("));
    assert!(files.contains_key("src/acme/errors/bad_request_error.py"));
    let errors = &files["src/acme/errors/__init__.py"];
    assert!(errors.contains("_dynamic_imports"));
    assert!(errors.contains("\"BadRequestError\""));
    assert!(files["pyproject.toml"].contains("name = \"acme\""));
    assert!(files.contains_key("requirements.txt"));
    assert!(files.contains_key(".fern/metadata.json"));
}

#[test]
fn renders_kafka_connect_validation_with_a_plain_string_map() {
    let source = Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("tests/fixtures/corpus-sources/confluent-kafka-connect/openapi.yaml");
    let files =
        render(&std::fs::read_to_string(source).expect("read Confluent Kafka Connect source"));
    let apply = generated_python_method(
        &files["src/acme/managed_connector_plugins_connect_v1/raw_client.py"],
        "validate_connectv1connector_plugin",
    );
    assert!(apply.contains("request: typing.Dict[str, str],"));
    assert!(apply.contains("json=request,"));
}

/// A non-2xx status crozier cannot name (a non-standard `460`) never suppresses the
/// method (issue #43): the module still emits, a mapped status (`404`) raises its
/// typed exception, and the unmapped status is skipped so the operation falls
/// through to the generic `ApiError`.
#[test]
fn unmapped_error_status_is_skipped_but_the_module_still_emits() {
    let files = render(
        "openapi: 3.0.0\ninfo:\n  title: E\npaths:\n  /x:\n    get:\n      operationId: things_get\n      responses:\n        \"200\":\n          content:\n            application/json:\n              schema:\n                type: string\n        \"404\":\n          content:\n            application/json:\n              schema:\n                $ref: \"#/components/schemas/Err\"\n        \"460\":\n          description: nonstandard\ncomponents:\n  schemas:\n    Err:\n      type: object\n      properties:\n        message:\n          type: string\n",
    );
    // The untagged operation is emitted on the package-root client.
    let raw = &files["src/acme/raw_client.py"];
    // The mapped 404 raises its typed exception with the declared body type.
    assert!(raw.contains("if _response.status_code == 404:"), "{raw}");
    assert!(raw.contains("raise NotFoundError("), "{raw}");
    // The unmapped 460 gets no branch — it falls through to the generic ApiError.
    assert!(!raw.contains("== 460"), "{raw}");
    assert!(
        raw.contains("raise ApiError(status_code=_response.status_code"),
        "{raw}"
    );
}

/// Every status Fern names maps to its exception (issue #43) — the IANA 4xx/5xx
/// registry plus the three widely deployed codes outside it. One operation
/// declaring them all emits a `raise` branch per status and a generated `errors/`
/// module per class, exercising the full status→name map.
#[test]
fn every_error_status_fern_names_maps_to_its_exception() {
    // (status, class name, module file stem) — the complete Fern map.
    let cases: &[(u16, &str, &str)] = &[
        (400, "BadRequestError", "bad_request_error"),
        (401, "UnauthorizedError", "unauthorized_error"),
        (402, "PaymentRequiredError", "payment_required_error"),
        (403, "ForbiddenError", "forbidden_error"),
        (404, "NotFoundError", "not_found_error"),
        (405, "MethodNotAllowedError", "method_not_allowed_error"),
        (406, "NotAcceptableError", "not_acceptable_error"),
        (
            407,
            "ProxyAuthenticationRequiredError",
            "proxy_authentication_required_error",
        ),
        (408, "RequestTimeoutError", "request_timeout_error"),
        (409, "ConflictError", "conflict_error"),
        (410, "GoneError", "gone_error"),
        (411, "LengthRequiredError", "length_required_error"),
        (412, "PreconditionFailedError", "precondition_failed_error"),
        (413, "ContentTooLargeError", "content_too_large_error"),
        (414, "UriTooLongError", "uri_too_long_error"),
        (
            415,
            "UnsupportedMediaTypeError",
            "unsupported_media_type_error",
        ),
        (
            416,
            "RangeNotSatisfiableError",
            "range_not_satisfiable_error",
        ),
        (417, "ExpectationFailedError", "expectation_failed_error"),
        (418, "ImATeapotError", "im_a_teapot_error"),
        (421, "MisdirectedRequestError", "misdirected_request_error"),
        (
            422,
            "UnprocessableEntityError",
            "unprocessable_entity_error",
        ),
        (423, "LockedError", "locked_error"),
        (424, "FailedDependencyError", "failed_dependency_error"),
        (425, "TooEarlyError", "too_early_error"),
        (426, "UpgradeRequiredError", "upgrade_required_error"),
        (428, "PreconditionError", "precondition_error"),
        (429, "TooManyRequestsError", "too_many_requests_error"),
        (
            431,
            "RequestHeaderFieldsTooLargeError",
            "request_header_fields_too_large_error",
        ),
        (
            451,
            "UnavailableForLegalReasonsError",
            "unavailable_for_legal_reasons_error",
        ),
        // Outside the IANA registry, but Fern names them: Esri's 498, nginx's 499,
        // and Apache's 509.
        (498, "InvalidTokenError", "invalid_token_error"),
        (
            499,
            "ClientClosedRequestError",
            "client_closed_request_error",
        ),
        (500, "InternalServerError", "internal_server_error"),
        (501, "NotImplementedError", "not_implemented_error"),
        (502, "BadGatewayError", "bad_gateway_error"),
        (503, "ServiceUnavailableError", "service_unavailable_error"),
        (504, "GatewayTimeoutError", "gateway_timeout_error"),
        (
            505,
            "HttpVersionNotSupportedError",
            "http_version_not_supported_error",
        ),
        (
            506,
            "VariantAlsoNegotiatesError",
            "variant_also_negotiates_error",
        ),
        (
            507,
            "InsufficientStorageError",
            "insufficient_storage_error",
        ),
        (508, "LoopDetectedError", "loop_detected_error"),
        (
            509,
            "BandwidthLimitExceededError",
            "bandwidth_limit_exceeded_error",
        ),
        (510, "NotExtendedError", "not_extended_error"),
        (
            511,
            "NetworkAuthenticationRequiredError",
            "network_authentication_required_error",
        ),
    ];
    let mut spec = String::from(
        "openapi: 3.0.0\ninfo:\n  title: E\npaths:\n  /x:\n    get:\n      operationId: things_get\n      responses:\n        \"200\":\n          content:\n            application/json:\n              schema:\n                type: string\n",
    );
    for (code, _, _) in cases {
        spec.push_str(&format!(
            "        \"{code}\":\n          description: err\n"
        ));
    }
    let files = render(&spec);
    let raw = &files["src/acme/raw_client.py"];
    for (code, class, module) in cases {
        assert!(
            raw.contains(&format!("if _response.status_code == {code}:")),
            "missing branch for {code}"
        );
        assert!(
            raw.contains(&format!("raise {class}(")),
            "missing raise for {class}"
        );
        let err_module = format!("src/acme/errors/{module}.py");
        let err = files
            .get(&err_module)
            .unwrap_or_else(|| panic!("missing {err_module}"));
        assert!(err.contains(&format!("class {class}(ApiError):")), "{err}");
        assert!(err.contains(&format!("status_code={code}")), "{err}");
    }
}

/// A `text/event-stream` (SSE) response generates Fern's context-managed streaming
/// shape (issue #43): the raw client is a sync/async context manager over
/// `httpx_client.stream(...)` decoding events into an iterator of chunks, and the
/// high-level client yields each chunk.
#[test]
fn sse_response_generates_a_streaming_client() {
    let files = render(
        "openapi: 3.0.0\ninfo:\n  title: E\npaths:\n  /stream:\n    post:\n      operationId: messages_stream\n      responses:\n        \"200\":\n          description: SSE stream\n          content:\n            text/event-stream: {}\n",
    );
    let raw = &files["src/acme/raw_client.py"];
    // Sync + async context managers over the streaming request, decoding via the
    // `core/http_sse` runtime into an (Async)Iterator of Any chunks.
    assert!(raw.contains("@contextlib.contextmanager"), "{raw}");
    assert!(raw.contains("@contextlib.asynccontextmanager"), "{raw}");
    assert!(
        raw.contains("self._client_wrapper.httpx_client.stream("),
        "{raw}"
    );
    assert!(
        raw.contains("_event_source = EventSource(_response)"),
        "{raw}"
    );
    assert!(
        raw.contains("for _sse in _event_source.iter_sse():"),
        "{raw}"
    );
    assert!(
        raw.contains("async for _sse in _event_source.aiter_sse():"),
        "{raw}"
    );
    assert!(
        raw.contains("-> typing.Iterator[HttpResponse[typing.Iterator[typing.Any]]]:"),
        "{raw}"
    );
    assert!(raw.contains("parse_sse_obj("), "{raw}");
    assert!(raw.contains("Yields"), "{raw}");
    // The high-level client yields each decoded chunk from the raw stream.
    let client = &files["src/acme/client.py"];
    assert!(
        client.contains("-> typing.Iterator[typing.Any]:"),
        "{client}"
    );
    assert!(client.contains("yield from r.data"), "{client}");
    assert!(client.contains("async for _chunk in r.data:"), "{client}");
}

/// Fern selects the JSON representation when a success response advertises the
/// same model as both JSON and SSE, rather than turning the method into a stream.
#[test]
fn json_response_takes_precedence_over_an_sse_alternative() {
    let files = render(
        r##"openapi: 3.0.0
info: { title: E }
paths:
  /stats:
    get:
      operationId: getStats
      responses:
        "200":
          description: Current stats.
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Stats" }
            text/event-stream:
              schema: { $ref: "#/components/schemas/Stats" }
components:
  schemas:
    Stats:
      type: object
      properties:
        calls: { type: integer }
"##,
    );
    let raw = &files["src/acme/raw_client.py"];
    assert!(
        raw.contains("def get_stats(") && raw.contains("-> HttpResponse[Stats]:"),
        "{raw}"
    );
    assert!(
        raw.contains("self._client_wrapper.httpx_client.request("),
        "{raw}"
    );
    assert!(!raw.contains("@contextlib.contextmanager"), "{raw}");
    let client = &files["src/acme/client.py"];
    assert!(
        client.contains("def get_stats(") && client.contains("-> Stats:"),
        "{client}"
    );
    assert!(client.contains("return _response.data"), "{client}");
}

/// An inline-object success response on an untagged operation is hoisted into the
/// package-root `types/` package, and the root client becomes emittable.
#[test]
fn inline_object_response_is_hoisted_into_a_tag_type() {
    let files = render(
        "openapi: 3.0.0\ninfo:\n  title: E\npaths:\n  /y:\n    get:\n      operationId: widgets_get\n      responses:\n        \"200\":\n          content:\n            application/json:\n              schema:\n                type: object\n                properties:\n                  name:\n                    type: string\n",
    );
    // The response object is hoisted under the root `types/` package and the raw
    // client returns it.
    let hoisted = "src/acme/types/widgets_get_response.py";
    assert!(files.contains_key(hoisted), "expected {hoisted}");
    assert!(files[hoisted].contains("class WidgetsGetResponse"));
    let raw = &files["src/acme/raw_client.py"];
    assert!(raw.contains("HttpResponse[WidgetsGetResponse]"));
    assert!(raw.contains("from .types.widgets_get_response import WidgetsGetResponse"));
}

/// A discriminated `oneOf` with a `mapping` emits per-variant wrapper models over
/// a union alias, strips the discriminant from each member's own model, and does
/// not hoist the discriminant enum. The default (all-authenticated) bearer wrapper
/// is exercised alongside.
const DISCRIMINATED_SPEC: &str = r##"
openapi: 3.0.1
info:
  title: Shapes
paths:
  /shape:
    post:
      operationId: shapes_create
      responses:
        "200":
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Shape"
      security:
        - BearerAuth: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/Shape"
components:
  schemas:
    Shape:
      oneOf:
        - $ref: "#/components/schemas/Circle"
        - $ref: "#/components/schemas/Square"
      discriminator:
        propertyName: type
        mapping:
          circle: "#/components/schemas/Circle"
          square: "#/components/schemas/Square"
    Circle:
      type: object
      properties:
        type:
          type: string
          enum:
            - circle
        radius:
          type: number
      required:
        - type
        - radius
    Square:
      type: object
      properties:
        type:
          type: string
          enum:
            - square
        side:
          type: number
      required:
        - type
        - side
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
"##;

#[test]
fn discriminated_union_emits_variant_wrappers_and_strips_discriminant() {
    let files = render(DISCRIMINATED_SPEC);

    let shape = &files["src/acme/types/shape.py"];
    assert!(shape.contains("class Shape_Circle(UniversalBaseModel):"));
    assert!(shape.contains("type: typing.Literal[\"circle\"] = \"circle\""));
    // The alias is wrapped in `Annotated[..., pydantic.Field(discriminator=...)]`
    // so pydantic dispatches on the tag (issue #50 part 2; Fern 4.35.0+).
    assert!(shape.contains(
        "Shape = typing_extensions.Annotated[typing.Union[Shape_Circle, Shape_Square], \
         pydantic.Field(discriminator=\"type\")]"
    ));
    assert!(shape.contains("import typing_extensions"));
    assert!(shape.contains("from __future__ import annotations"));

    // The member model keeps its own (non-discriminant) fields and drops `type`;
    // the discriminant enum is never hoisted to a separate module.
    let circle = &files["src/acme/types/circle.py"];
    assert!(circle.contains("radius: float"));
    // The `type` field is gone (the `# type: ignore` config comment doesn't count).
    assert!(!circle.contains("\n    type:"));
    assert!(!circle.contains("Literal"));
    assert!(!files.contains_key("src/acme/types/circle_type.py"));

    // The aggregator groups all three names on the `.shape` import line.
    let init = &files["src/acme/types/__init__.py"];
    assert!(init.contains("from .shape import Shape, Shape_Circle, Shape_Square"));

    // All operations are authenticated, so the bearer token is required.
    let wrapper = &files["src/acme/core/client_wrapper.py"];
    assert!(wrapper.contains("token: typing.Union[str, typing.Callable[[], str]],"));
    assert!(wrapper.contains("headers[\"Authorization\"] = f\"Bearer {self._get_token()}\""));
}

/// An api-key header scheme shapes the client wrapper (public `api_key`, the
/// scheme's header, no token helper) and the root client's credential argument.
#[test]
fn api_key_scheme_shapes_client_wrapper_and_root_client() {
    let files = render(
        "openapi: 3.0.1\ninfo:\n  title: Keyed\npaths:\n  /me:\n    get:\n      operationId: users_me\n      responses:\n        \"200\":\n          content:\n            application/json:\n              schema:\n                type: string\n      security:\n        - ApiKeyAuth: []\ncomponents:\n  securitySchemes:\n    ApiKeyAuth:\n      type: apiKey\n      in: header\n      name: X-API-Key\n",
    );
    let wrapper = &files["src/acme/core/client_wrapper.py"];
    assert!(wrapper.contains("api_key: str,"));
    assert!(wrapper.contains("headers[\"X-API-Key\"] = self.api_key"));
    assert!(!wrapper.contains("_get_token"));

    let client = &files["src/acme/client.py"];
    assert!(client.contains("api_key=api_key,"));
    assert!(client.contains("api_key=\"YOUR_API_KEY\","));
}

/// When some operation is unauthenticated, the bearer token is optional (Fern's
/// default wrapper) — exercising the `all_operations_authenticated` false branch.
#[test]
fn unauthenticated_operation_makes_the_token_optional() {
    let files = render(
        "openapi: 3.0.1\ninfo:\n  title: Mixed\npaths:\n  /a:\n    get:\n      operationId: a_get\n      responses:\n        \"200\":\n          content:\n            application/json:\n              schema:\n                type: string\n      security:\n        - BearerAuth: []\n  /b:\n    get:\n      operationId: b_get\n      security: []\n      responses:\n        \"200\":\n          content:\n            application/json:\n              schema:\n                type: string\ncomponents:\n  securitySchemes:\n    BearerAuth:\n      type: http\n      scheme: bearer\n",
    );
    let wrapper = &files["src/acme/core/client_wrapper.py"];
    assert!(wrapper
        .contains("token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,"));
    let client = &files["src/acme/client.py"];
    assert!(
        client.contains(
            "async_token: typing.Optional[typing.Callable[[], typing.Awaitable[str]]] = None,"
        ),
        "{client}"
    );
    assert!(client.contains("async_token=async_token,"), "{client}");
}

/// An integer `enum` becomes a plain `int` alias, and a `$ref` integer-enum
/// request body is emittable (json=request + content-type header, which its
/// titled target keeps).
#[test]
fn integer_enum_alias_and_ref_body_are_emittable() {
    let files = render(
        "openapi: 3.0.1\ninfo:\n  title: Levels\npaths:\n  /p:\n    post:\n      operationId: levels_set\n      responses:\n        \"200\":\n          content:\n            application/json:\n              schema:\n                type: string\n      requestBody:\n        required: true\n        content:\n          application/json:\n            schema:\n              $ref: \"#/components/schemas/Level\"\ncomponents:\n  schemas:\n    Level:\n      title: Level\n      type: integer\n      enum:\n        - 1\n        - 2\n",
    );
    assert!(files["src/acme/types/level.py"].contains("Level = int"));
    let raw = &files["src/acme/raw_client.py"];
    assert!(raw.contains("request: Level"));
    assert!(raw.contains("\"content-type\": \"application/json\""));
}

/// A multipart form body splits into `data=`/`files=` with `force_multipart`, and
/// a urlencoded form uses `data=` with the form content-type header.
#[test]
fn form_bodies_split_data_and_files() {
    let files = render(
        "openapi: 3.0.1\ninfo:\n  title: F\npaths:\n  /up:\n    post:\n      operationId: uploads_send\n      responses:\n        \"204\":\n          description: \"\"\n      requestBody:\n        required: true\n        content:\n          multipart/form-data:\n            schema:\n              type: object\n              required:\n                - doc\n              properties:\n                doc:\n                  type: string\n                  format: binary\n                note:\n                  type: string\n  /form:\n    post:\n      operationId: uploads_form\n      responses:\n        \"204\":\n          description: \"\"\n      requestBody:\n        required: true\n        content:\n          application/x-www-form-urlencoded:\n            schema:\n              type: object\n              properties:\n                q:\n                  type: string\n",
    );
    let raw = &files["src/acme/raw_client.py"];
    // Multipart: the binary field is a `core.File` in `files=`, the rest in `data=`.
    assert!(raw.contains("doc: core.File"));
    assert!(raw.contains("from . import core"), "{raw}");
    assert!(raw.contains("files={"));
    assert!(raw.contains("force_multipart=True,"));
    // Urlencoded: all fields in `data=` with the form content-type, no multipart.
    assert!(raw.contains("\"content-type\": \"application/x-www-form-urlencoded\""));
}

#[test]
fn multipart_reference_examples_put_files_before_other_required_fields() {
    let files = render(
        r#"openapi: 3.0.1
info: { title: Upload }
paths:
  /up:
    post:
      operationId: uploads_send
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              required: [prompt, doc]
              properties:
                prompt: { type: string }
                doc: { type: string, format: binary }
      responses: { "204": { description: "" } }
"#,
    );
    let reference = &files["reference.md"];
    let file = reference
        .find("doc=\"example_doc\"")
        .expect("reference example includes the required file");
    let prompt = reference
        .find("prompt=\"prompt\"")
        .expect("reference example includes the required prompt");
    assert!(
        file < prompt,
        "multipart reference files come first: {reference}"
    );
}

/// The README example is the first endpoint with a request body, and its
/// abbreviated snippets show `...` for a fully-required body (here a container).
#[test]
fn readme_shows_dots_for_a_container_body_endpoint() {
    let files = render(
        "openapi: 3.0.1\ninfo:\n  title: R\npaths:\n  /ping:\n    get:\n      operationId: health_ping\n      responses:\n        \"200\":\n          content:\n            application/json:\n              schema:\n                type: string\n  /bulk:\n    post:\n      operationId: items_bulk\n      responses:\n        \"200\":\n          content:\n            application/json:\n              schema:\n                type: string\n      requestBody:\n        required: true\n        content:\n          application/json:\n            schema:\n              type: array\n              items:\n                type: string\n",
    );
    let readme = &files["README.md"];
    // Skips the no-body `health_ping` for the body-carrying `items_bulk`.
    assert!(readme.contains("client.items_bulk(...)"));
    assert!(readme.contains("client.items_bulk(..., request_options={"));
    assert!(!readme.contains("health_ping"));
}

#[test]
fn readme_abbreviates_a_body_endpoint_with_required_path_arguments() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Path Body, version: 1.0.0 }
paths:
  /groups/{groupId}/items:
    post:
      operationId: items_create
      tags: [Items]
      parameters:
        - { name: groupId, in: path, required: true, schema: { type: string } }
      requestBody:
        content:
          application/json:
            schema:
              type: object
              properties: { label: { type: string } }
      responses: { '204': { description: Created } }
"#,
    );
    let readme = &files["README.md"];
    assert!(readme.contains("client.items.create(..."), "{readme}");
    assert!(
        readme.contains("client.items.with_raw_response.create(..."),
        "{readme}"
    );
}

/// A `readOnly` property is optional even when listed in `required` (it is
/// server-populated), and `additionalProperties: true` maps to an open dict.
#[test]
fn read_only_field_is_optional_and_open_map_is_dict() {
    let files = render(
        "openapi: 3.0.1\ninfo:\n  title: R\ncomponents:\n  schemas:\n    Rec:\n      type: object\n      required:\n        - id\n        - name\n      properties:\n        id:\n          type: string\n          readOnly: true\n        name:\n          type: string\n        extra:\n          type: object\n          additionalProperties: true\n",
    );
    let rec = &files["src/acme/types/rec.py"];
    // `id` is readOnly → optional despite being required; `name` stays required.
    assert!(rec.contains("id: typing.Optional[str] = None"));
    assert!(rec.contains("name: str\n"));
    assert!(rec.contains("extra: typing.Optional[typing.Dict[str, typing.Any]] = None"));
}

/// A schema used only as an inlined (`$ref`-object) request body is not emitted as
/// a standalone type; one also used elsewhere (a response) is kept.
#[test]
fn request_body_only_type_is_dropped_but_reused_type_is_kept() {
    let files = render(
        "openapi: 3.0.1\ninfo:\n  title: B\npaths:\n  /a:\n    post:\n      operationId: things_make\n      responses:\n        \"200\":\n          content:\n            application/json:\n              schema:\n                $ref: \"#/components/schemas/Thing\"\n      requestBody:\n        required: true\n        content:\n          application/json:\n            schema:\n              $ref: \"#/components/schemas/MakeRequest\"\ncomponents:\n  schemas:\n    Thing:\n      type: object\n      properties:\n        id:\n          type: string\n    MakeRequest:\n      type: object\n      properties:\n        name:\n          type: string\n",
    );
    // `Thing` is a response type — kept; `MakeRequest` is only an inlined body — dropped.
    assert!(files.contains_key("src/acme/types/thing.py"));
    assert!(!files.contains_key("src/acme/types/make_request.py"));
    // Its fields were still hoisted onto the request method.
    assert!(files["src/acme/raw_client.py"].contains("name:"));
    // The aggregator omits the dropped type.
    assert!(!files["src/acme/types/__init__.py"].contains("MakeRequest"));
}

/// An `apiKey` scheme without its required `name` is rejected at the boundary
/// (rather than emitting a client with an empty header name).
#[test]
fn api_key_scheme_without_name_is_rejected() {
    let dir = tempfile::tempdir().expect("tempdir");
    let path = dir.path().join("api.yml");
    std::fs::write(
        &path,
        "openapi: 3.0.1\ninfo:\n  title: K\ncomponents:\n  securitySchemes:\n    ApiKeyAuth:\n      type: apiKey\n      in: header\n",
    )
    .unwrap();
    let err = render_files(GenerateArgs {
        spec: path,
        output: PathBuf::from("unused"),
        package_name: Some("acme".to_string()),
        project_name: Some("acme".to_string()),
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Packaged,
    })
    .expect_err("missing apiKey name must fail");
    assert!(err.to_string().contains("apiKey security scheme"));
}

/// Document-level `servers` generate `environment.py` (an `enum.Enum` with Fern's
/// single member — the first server, named from its description) and thread an
/// `environment`/`_get_base_url` through the root client and the package `__init__`.
#[test]
fn servers_generate_environment_and_thread_root_client() {
    let files = render(
        "openapi: 3.0.1\ninfo:\n  title: Srv\nservers:\n  - url: https://api.example.com\n    description: Production\n  - url: https://staging.example.com\n    description: Staging\npaths:\n  /session:\n    get:\n      operationId: cookies_getSession\n      tags: [Cookies]\n      responses:\n        \"200\":\n          content:\n            application/json:\n              schema: { $ref: \"#/components/schemas/Session\" }\n      security:\n        - BearerAuth: []\ncomponents:\n  schemas:\n    Session:\n      type: object\n      required: [id]\n      properties:\n        id: { type: string }\n  securitySchemes:\n    BearerAuth: { type: http, scheme: bearer }\n",
    );
    let env = &files["src/acme/environment.py"];
    assert!(env.contains("class AcmeApiEnvironment(enum.Enum):"));
    // Fern emits only the first server, named from its description.
    assert!(env.contains("PRODUCTION = \"https://api.example.com\""));
    assert!(!env.contains("STAGING"));

    let client = &files["src/acme/client.py"];
    assert!(client.contains("def _get_base_url("));
    assert!(client.contains("environment: AcmeApiEnvironment = AcmeApiEnvironment.PRODUCTION"));
    assert!(client.contains("_get_base_url(base_url=base_url, environment=environment)"));
    assert!(client.contains("from .environment import AcmeApiEnvironment"));
    // The example drops the hardcoded base_url once an environment exists.
    assert!(!client.contains("https://yourhost.com/path/to/api"));

    assert!(files["src/acme/__init__.py"].contains("AcmeApiEnvironment"));
}

#[test]
fn provider_named_server_description_uses_default_environment() {
    let files = render(
        "openapi: 3.0.1\ninfo:\n  title: Livepeer AI Runner\nservers:\n  - url: https://gateway.example.com\n    description: Livepeer Cloud Community Gateway\npaths:\n  /health:\n    get:\n      operationId: health\n      responses:\n        \"204\": { description: healthy }\n",
    );
    assert!(files["src/acme/environment.py"].contains("DEFAULT = \"https://gateway.example.com\""));
    assert!(files["src/acme/client.py"]
        .contains("environment: AcmeApiEnvironment = AcmeApiEnvironment.DEFAULT"));
}

/// `--client-class-name` (Fern's `client_class_name`) overrides the root client
/// class name, which otherwise derives from the package name as `{Pascal}Api`.
/// The override replaces the base name everywhere it flows: the root `client.py`
/// sync/async classes, the package `__init__` re-exports, and — with servers in
/// play — the `{ClientName}Environment` enum keyed off it.
#[test]
fn client_class_name_overrides_derived_root_client_name() {
    let dir = tempfile::tempdir().expect("tempdir");
    let path = dir.path().join("api.yml");
    std::fs::write(
        &path,
        "openapi: 3.0.1\ninfo:\n  title: Srv\nservers:\n  - url: https://api.example.com\n    description: Production\npaths:\n  /session:\n    get:\n      operationId: cookies_getSession\n      tags: [Cookies]\n      responses:\n        \"200\":\n          content:\n            application/json:\n              schema: { $ref: \"#/components/schemas/Session\" }\n      security:\n        - BearerAuth: []\ncomponents:\n  schemas:\n    Session:\n      type: object\n      required: [id]\n      properties:\n        id: { type: string }\n  securitySchemes:\n    BearerAuth: { type: http, scheme: bearer }\n",
    )
    .unwrap();
    let files: HashMap<String, String> = render_files(GenerateArgs {
        spec: path,
        output: PathBuf::from("unused"),
        package_name: Some("acme".to_string()),
        project_name: Some("acme".to_string()),
        client_class_name: Some("AcmeSdk".to_string()),
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Packaged,
    })
    .expect("render succeeds")
    .into_iter()
    .map(|f| (f.path.to_string_lossy().into_owned(), f.contents))
    .collect();

    let client = &files["src/acme/client.py"];
    assert!(client.contains("class AcmeSdk:"), "{client}");
    assert!(client.contains("class AsyncAcmeSdk:"), "{client}");
    // The package-derived default name is gone entirely.
    assert!(!client.contains("AcmeApi"), "{client}");

    // The re-exports and the environment enum both key off the overridden name.
    let init = &files["src/acme/__init__.py"];
    assert!(
        init.contains("AcmeSdk") && init.contains("AsyncAcmeSdk"),
        "{init}"
    );
    assert!(files["src/acme/environment.py"].contains("class AcmeSdkEnvironment(enum.Enum):"));
    assert!(!init.contains("AcmeApi"), "{init}");
}

/// A `cookie` parameter is dropped from the method signature entirely, and an
/// *optional* operation header is promoted to a client-wrapper-level `tenant`
/// field (set once at construction), threaded through the root client too.
#[test]
fn cookie_dropped_and_optional_header_promoted_to_client_wrapper() {
    let files = render(
        "openapi: 3.0.1\ninfo:\n  title: Ck\npaths:\n  /session:\n    get:\n      operationId: cookies_getSession\n      tags: [Cookies]\n      parameters:\n        - name: sid\n          in: cookie\n          required: true\n          schema: { type: string }\n        - name: X-Tenant\n          in: header\n          required: false\n          schema: { type: string }\n      responses:\n        \"200\":\n          content:\n            application/json:\n              schema: { $ref: \"#/components/schemas/Session\" }\n      security:\n        - BearerAuth: []\ncomponents:\n  schemas:\n    Session:\n      type: object\n      required: [id]\n      properties:\n        id: { type: string }\n  securitySchemes:\n    BearerAuth: { type: http, scheme: bearer }\n",
    );
    // The operation is emittable even though it carries a cookie param.
    let raw = &files["src/acme/cookies/raw_client.py"];
    // Neither the cookie nor the promoted header appears in the method signature.
    assert!(raw.contains("def getsession(self, *, request_options"));
    assert!(!raw.contains("sid"));
    assert!(!raw.contains("tenant"));
    assert!(!raw.contains("X-Tenant"));

    // The header is promoted to a global client-wrapper field.
    let wrapper = &files["src/acme/core/client_wrapper.py"];
    assert!(wrapper.contains("tenant: typing.Optional[str] = None,"));
    assert!(wrapper.contains("self._tenant = tenant"));
    assert!(wrapper.contains("if self._tenant is not None:"));
    assert!(wrapper.contains("headers[\"X-Tenant\"] = self._tenant"));
    assert!(wrapper.contains("tenant=tenant,\n            token=token,"));

    // And threaded through the root client (ctor, example, wrapper call).
    let client = &files["src/acme/client.py"];
    assert!(client.contains("tenant: typing.Optional[str] = None,"));
    assert!(client.contains("tenant=\"YOUR_TENANT\","));
    assert!(client.contains("tenant=tenant,"));
}

/// A required header on a document's only operation is promoted to a required
/// client-wrapper field, as Fern does (`single-operation-headers` under
/// `docs/fern-measurements/parameter-lowering/`): the method no longer takes it.
#[test]
fn single_operation_required_header_is_promoted() {
    let files = render(
        "openapi: 3.0.1\ninfo:\n  title: Rh\npaths:\n  /ping:\n    get:\n      operationId: pings_get\n      tags: [Pings]\n      parameters:\n        - name: X-Trace\n          in: header\n          required: true\n          schema: { type: string }\n      responses:\n        \"200\":\n          content:\n            application/json:\n              schema: { $ref: \"#/components/schemas/Pong\" }\ncomponents:\n  schemas:\n    Pong:\n      type: object\n      required: [ok]\n      properties:\n        ok: { type: boolean }\n",
    );
    let raw = &files["src/acme/pings/raw_client.py"];
    assert!(!raw.contains("trace"), "{raw}");
    let wrapper = &files["src/acme/core/client_wrapper.py"];
    assert!(wrapper.contains("        trace: str,\n"), "{wrapper}");
    assert!(
        wrapper.contains("headers[\"X-Trace\"] = self._trace"),
        "{wrapper}"
    );
}

/// An inline (non-`$ref`) request body hoists its nested inline objects into the
/// tag's own `types/` package, and the inline response hoists too — including a
/// nested inline object (a sibling tag-type reference) and a `$ref` to a
/// package-root type (which resolves back up to the root `types/` package).
#[test]
fn inline_request_body_hoists_nested_objects_into_tag_types() {
    let files = render(
        "openapi: 3.0.1\ninfo:\n  title: In\npaths:\n  /search:\n    post:\n      operationId: inlined_search\n      tags: [Inlined]\n      responses:\n        \"200\":\n          content:\n            application/json:\n              schema:\n                type: object\n                properties:\n                  neighbor:\n                    type: object\n                    properties:\n                      id: { type: string }\n                    required: [id]\n                  hit:\n                    $ref: \"#/components/schemas/Hit\"\n                required: [neighbor]\n      requestBody:\n        required: true\n        content:\n          application/json:\n            schema:\n              type: object\n              properties:\n                filter:\n                  type: object\n                  properties:\n                    field: { type: string }\n                  required: [field]\n              required: [filter]\ncomponents:\n  schemas:\n    Hit:\n      type: object\n      required: [score]\n      properties:\n        score: { type: number }\n",
    );
    // Response hoisted to {Tag}{Method}Response, request nested object to
    // {Tag}{Method}Request{Prop}, both under the tag's `types/` package.
    let resp = "src/acme/inlined/types/inlined_search_response.py";
    let filt = "src/acme/inlined/types/inlined_search_request_filter.py";
    let neighbor = "src/acme/inlined/types/inlined_search_response_neighbor.py";
    assert!(files.contains_key(resp));
    assert!(files[resp].contains("class InlinedSearchResponse"));
    // Nested inline object → sibling tag-type import; `$ref` → root `types/`.
    assert!(files[resp]
        .contains("from .inlined_search_response_neighbor import InlinedSearchResponseNeighbor"));
    assert!(files[resp].contains("from ...types.hit import Hit"));
    assert!(files.contains_key(neighbor));
    assert!(files.contains_key(filt));
    assert!(files[filt].contains("class InlinedSearchRequestFilter"));
    // The tag's `types/__init__` and the tag package `__init__` re-export them.
    assert!(files.contains_key("src/acme/inlined/types/__init__.py"));
    assert!(files["src/acme/inlined/__init__.py"].contains("InlinedSearchRequestFilter"));
    // The raw client imports the hoisted types from the tag's `types/` package.
    let raw = &files["src/acme/inlined/raw_client.py"];
    assert!(raw.contains("from .types.inlined_search_response import InlinedSearchResponse"));
    assert!(
        raw.contains("from .types.inlined_search_request_filter import InlinedSearchRequestFilter")
    );
    // The package root re-exports the hoisted types through the tag submodule.
    assert!(files["src/acme/__init__.py"].contains("InlinedSearchResponse"));
}

/// Render a spec with an `x-crozier-audiences` filter, returning path -> contents.
fn render_with_audiences(spec: &str, audiences: &[&str]) -> HashMap<String, String> {
    render_with_audiences_mode(spec, audiences, false)
}

/// As [`render_with_audiences`], but toggles the strict flag (`--audience-strict`).
fn render_with_audiences_mode(
    spec: &str,
    audiences: &[&str],
    strict: bool,
) -> HashMap<String, String> {
    let dir = tempfile::tempdir().expect("tempdir");
    let path = dir.path().join("api.yml");
    std::fs::write(&path, spec).unwrap();
    let files = render_files(GenerateArgs {
        spec: path,
        output: PathBuf::from("unused"),
        package_name: Some("acme".to_string()),
        project_name: Some("acme".to_string()),
        client_class_name: None,
        audiences: audiences.iter().map(|s| s.to_string()).collect(),
        audience_strict: strict,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Packaged,
    })
    .expect("render succeeds");
    files
        .into_iter()
        .map(|f| (f.path.to_string_lossy().into_owned(), f.contents))
        .collect()
}

/// `x-crozier-audiences` spec (issue #41 gap 3): a public op referencing
/// `Widget`→`WidgetDetail`, an internal op referencing `Stats`, and an *unlabelled*
/// op referencing `Thing`.
const AUDIENCE_SPEC: &str = r##"
openapi: 3.0.1
info:
  title: Aud
paths:
  /widgets:
    get:
      operationId: widgets_list
      tags: [widgets]
      x-crozier-audiences: [public]
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Widget" }
  /stats:
    get:
      operationId: admin_stats
      tags: [admin]
      x-crozier-audiences: [internal]
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Stats" }
  /things:
    get:
      operationId: things_list
      tags: [things]
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Thing" }
components:
  schemas:
    Widget:
      type: object
      properties:
        detail: { $ref: "#/components/schemas/WidgetDetail" }
    WidgetDetail:
      type: object
      properties:
        note: { type: string }
    Stats:
      type: object
      properties:
        count: { type: integer }
    Thing:
      type: object
      properties:
        id: { type: string }
"##;

#[test]
fn audience_filter_prunes_to_matching_ops_and_closure() {
    // Filtering to `public` keeps the public op and the unlabelled op (unlabelled
    // ops survive any filter), plus the transitive schema closure they reference
    // (Widget -> WidgetDetail, Thing) — and drops the internal op's client and its
    // internal-only Stats type.
    let files = render_with_audiences(AUDIENCE_SPEC, &["public"]);
    assert!(
        files.contains_key("src/acme/widgets/client.py"),
        "public op kept"
    );
    assert!(
        files.contains_key("src/acme/things/client.py"),
        "unlabelled op kept"
    );
    assert!(
        !files.contains_key("src/acme/admin/client.py"),
        "internal op dropped"
    );
    assert!(
        files.contains_key("src/acme/types/widget.py"),
        "referenced type kept"
    );
    assert!(
        files.contains_key("src/acme/types/widget_detail.py"),
        "transitively referenced type kept"
    );
    assert!(
        files.contains_key("src/acme/types/thing.py"),
        "unlabelled op's type kept"
    );
    assert!(
        !files.contains_key("src/acme/types/stats.py"),
        "type only the dropped op referenced is pruned"
    );
}

#[test]
fn strict_audience_filter_excludes_unlabelled_ops() {
    // Strict mode (`--audience-strict`) carves a *minimal* subset: only ops
    // carrying a matching audience survive. Unlike the permissive default, the
    // unlabelled `things` op — and its `Thing` type, which no surviving op reaches
    // — are pruned, matching Fern's exclusive filtering (issue #62).
    let files = render_with_audiences_mode(AUDIENCE_SPEC, &["public"], true);
    assert!(
        files.contains_key("src/acme/widgets/client.py"),
        "public op kept"
    );
    assert!(
        !files.contains_key("src/acme/things/client.py"),
        "unlabelled op dropped under strict"
    );
    assert!(
        !files.contains_key("src/acme/admin/client.py"),
        "internal op dropped"
    );
    assert!(
        files.contains_key("src/acme/types/widget.py"),
        "referenced type kept"
    );
    assert!(
        files.contains_key("src/acme/types/widget_detail.py"),
        "transitively referenced type kept"
    );
    assert!(
        !files.contains_key("src/acme/types/thing.py"),
        "unlabelled op's type pruned under strict"
    );
    assert!(
        !files.contains_key("src/acme/types/stats.py"),
        "internal-only type pruned"
    );
}

#[test]
fn no_audience_filter_generates_the_whole_api() {
    // Without a filter, every operation and schema is generated.
    let files = render_with_audiences(AUDIENCE_SPEC, &[]);
    for m in ["widgets", "admin", "things"] {
        assert!(
            files.contains_key(&format!("src/acme/{m}/client.py")),
            "{m} present"
        );
    }
    for t in ["widget", "widget_detail", "stats", "thing"] {
        assert!(
            files.contains_key(&format!("src/acme/types/{t}.py")),
            "{t} present"
        );
    }
}

#[test]
fn audience_closure_follows_every_ref_shape() {
    // The transitive closure must walk a `$ref` through every schema construct:
    // a property, an array `items`, `additionalProperties`, `allOf`/`oneOf`/`anyOf`
    // members, and a discriminator mapping. A public op references `Root`, which
    // reaches one type through each; all must survive `--audience public`.
    let spec = r##"
openapi: 3.0.1
info:
  title: Cl
paths:
  /root:
    get:
      operationId: root_get
      tags: [root]
      x-crozier-audiences: [public]
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Root" }
components:
  schemas:
    Root:
      allOf:
        - $ref: "#/components/schemas/ViaAllOf"
      properties:
        prop: { $ref: "#/components/schemas/ViaProp" }
        list:
          type: array
          items: { $ref: "#/components/schemas/ViaItems" }
        map:
          type: object
          additionalProperties: { $ref: "#/components/schemas/ViaAddl" }
        choice:
          oneOf:
            - $ref: "#/components/schemas/ViaOneOf"
        alt:
          anyOf:
            - $ref: "#/components/schemas/ViaAnyOf"
        shape: { $ref: "#/components/schemas/Shape" }
    ViaAllOf: { type: object, properties: { a: { type: string } } }
    ViaProp: { type: object, properties: { a: { type: string } } }
    ViaItems: { type: object, properties: { a: { type: string } } }
    ViaAddl: { type: object, properties: { a: { type: string } } }
    ViaOneOf: { type: object, properties: { a: { type: string } } }
    ViaAnyOf: { type: object, properties: { a: { type: string } } }
    Shape:
      oneOf:
        - $ref: "#/components/schemas/Circle"
      discriminator:
        propertyName: kind
        mapping:
          circle: "#/components/schemas/Circle"
    Circle:
      type: object
      properties:
        kind: { type: string }
    Unreached: { type: object, properties: { a: { type: string } } }
"##;
    let files = render_with_audiences(spec, &["public"]);
    for t in [
        "via_all_of",
        "via_prop",
        "via_items",
        "via_addl",
        "via_one_of",
        "via_any_of",
        "circle",
    ] {
        assert!(
            files.contains_key(&format!("src/acme/types/{t}.py")),
            "closure should reach {t}; got {:?}",
            files
                .keys()
                .filter(|k| k.contains("types/"))
                .collect::<Vec<_>>()
        );
    }
    // A type no surviving operation references is pruned even though unlabelled.
    assert!(!files.contains_key("src/acme/types/unreached.py"));
}

/// Ignore extension (issue #78): a kept op, a `x-fern-ignore` op, and a
/// `x-crozier-ignore` op, each referencing an otherwise-unshared type. Both ignore
/// spellings drop the op and keep its type, as Fern's TrueForge golden does.
const IGNORE_SPEC: &str = r##"
openapi: 3.0.1
info:
  title: Ign
paths:
  /keep:
    get:
      operationId: keep_list
      tags: [keep]
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Keep" }
  /fern:
    get:
      operationId: fern_list
      tags: [fern]
      x-fern-ignore: true
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/OnlyFern" }
  /crozier:
    get:
      operationId: crozier_list
      tags: [crozier]
      x-crozier-ignore: true
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/OnlyCrozier" }
components:
  schemas:
    Keep: { type: object, properties: { note: { type: string } } }
    OnlyFern: { type: object, properties: { note: { type: string } } }
    OnlyCrozier: { type: object, properties: { note: { type: string } } }
"##;

#[test]
fn ignore_extension_drops_ops_and_keeps_their_types_through_the_pipeline() {
    let files = render(IGNORE_SPEC);
    // The kept op's client and type are generated.
    assert!(files.contains_key("src/acme/keep/client.py"), "kept op");
    assert!(files.contains_key("src/acme/types/keep.py"), "kept type");
    // Both ignore spellings drop their client...
    assert!(
        !files.contains_key("src/acme/fern/client.py"),
        "x-fern-ignore op dropped"
    );
    assert!(
        !files.contains_key("src/acme/crozier/client.py"),
        "x-crozier-ignore op dropped"
    );
    // ...but keep the type each ignored op was the sole reference to.
    assert!(
        files.contains_key("src/acme/types/only_fern.py"),
        "x-fern-ignore op's exclusive type kept"
    );
    assert!(
        files.contains_key("src/acme/types/only_crozier.py"),
        "x-crozier-ignore op's exclusive type kept"
    );
}

#[test]
fn crozier_ignore_false_overrides_fern_ignore_true_through_the_pipeline() {
    // The Overlay "ignore-all-then-un-ignore-a-few" pattern: `x-fern-ignore: true`
    // marks the op ignored, but an explicit `x-crozier-ignore: false` keeps it.
    let spec = r##"
openapi: 3.0.1
info:
  title: Ign
paths:
  /keep:
    get:
      operationId: keep_list
      tags: [keep]
      x-fern-ignore: true
      x-crozier-ignore: false
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Keep" }
components:
  schemas:
    Keep: { type: object, properties: { note: { type: string } } }
"##;
    let files = render(spec);
    assert!(
        files.contains_key("src/acme/keep/client.py"),
        "op kept by x-crozier-ignore: false despite x-fern-ignore: true"
    );
    assert!(files.contains_key("src/acme/types/keep.py"), "type kept");
}

#[test]
fn schema_level_ignore_drops_the_component_but_keeps_standalone_types() {
    // A component marked `x-crozier-ignore` is not emitted; a standalone component
    // no operation references is still emitted (a full generation would emit it).
    let spec = r##"
openapi: 3.0.1
info:
  title: Ign
paths:
  /keep:
    get:
      operationId: keep_list
      tags: [keep]
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Keep" }
components:
  schemas:
    Keep: { type: object, properties: { note: { type: string } } }
    Internal:
      x-fern-ignore: true
      type: object
      properties: { note: { type: string } }
    Standalone: { type: object, properties: { note: { type: string } } }
"##;
    let files = render(spec);
    assert!(
        files.contains_key("src/acme/types/keep.py"),
        "referenced type kept"
    );
    assert!(
        files.contains_key("src/acme/types/standalone.py"),
        "standalone unreferenced type still emitted"
    );
    assert!(
        !files.contains_key("src/acme/types/internal.py"),
        "schema-level ignore drops the component"
    );
}

#[test]
fn fern_audiences_spelling_filters_like_the_crozier_one() {
    // Dual-header policy applied to `--audience`: a spec annotated only with
    // `x-fern-audiences` filters exactly as the `x-crozier-audiences` spelling would.
    let spec = r##"
openapi: 3.0.1
info:
  title: Aud
paths:
  /widgets:
    get:
      operationId: widgets_list
      tags: [widgets]
      x-fern-audiences: [public]
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Widget" }
  /stats:
    get:
      operationId: admin_stats
      tags: [admin]
      x-fern-audiences: [internal]
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Stats" }
components:
  schemas:
    Widget: { type: object, properties: { id: { type: string } } }
    Stats: { type: object, properties: { count: { type: integer } } }
"##;
    let files = render_with_audiences(spec, &["public"]);
    assert!(
        files.contains_key("src/acme/widgets/client.py"),
        "public op kept"
    );
    assert!(
        !files.contains_key("src/acme/admin/client.py"),
        "internal op dropped via x-fern-audiences"
    );
    assert!(
        !files.contains_key("src/acme/types/stats.py"),
        "internal type pruned"
    );
}

/// A self-referential model renders the recursive field as a string forward
/// reference, opts into deferred annotations, and repairs the model with
/// `update_forward_refs` — never a self-import (issue #84).
#[test]
fn self_referential_model_uses_forward_references() {
    let spec = r##"
openapi: 3.0.3
info: { title: Rec API }
paths:
  /tree:
    post:
      operationId: put_tree
      requestBody:
        content:
          application/json:
            schema: { $ref: "#/components/schemas/TreeNode" }
      responses: { "200": { description: ok } }
components:
  schemas:
    TreeNode:
      type: object
      properties:
        value: { type: string }
        children:
          type: array
          items: { $ref: "#/components/schemas/TreeNode" }
"##;
    let files = render(spec);
    let tree = &files["src/acme/types/tree_node.py"];
    assert!(
        tree.contains("from __future__ import annotations"),
        "recursive model opts into deferred annotations:\n{tree}"
    );
    assert!(
        tree.contains(r#"typing.List["TreeNode"]"#),
        "the recursive field is a string forward ref:\n{tree}"
    );
    assert!(
        tree.contains("update_forward_refs(TreeNode)"),
        "the forward ref is repaired at load time:\n{tree}"
    );
    assert!(
        !tree.contains("from .tree_node import TreeNode"),
        "a module never imports the name it defines:\n{tree}"
    );
}

/// A recursive discriminated union: the variant that references the union renders
/// it as a forward ref (a same-file union needs no import) and repairs only that
/// wrapper; the referenced schema defers its cross-module import (issue #84).
#[test]
fn recursive_discriminated_union_uses_forward_references() {
    let spec = r##"
openapi: 3.0.3
info: { title: Rec API }
paths:
  /pred:
    post:
      operationId: put_pred
      requestBody:
        content:
          application/json:
            schema: { $ref: "#/components/schemas/Node" }
      responses: { "200": { description: ok } }
components:
  schemas:
    Node:
      oneOf:
        - $ref: "#/components/schemas/AndNode"
        - $ref: "#/components/schemas/LeafNode"
      discriminator:
        propertyName: kind
        mapping:
          and: "#/components/schemas/AndNode"
          leaf: "#/components/schemas/LeafNode"
    AndNode:
      type: object
      required: [kind, children]
      properties:
        kind: { type: string, enum: [and] }
        children:
          type: array
          items: { $ref: "#/components/schemas/Node" }
    LeafNode:
      type: object
      required: [kind, name]
      properties:
        kind: { type: string, enum: [leaf] }
        name: { type: string }
"##;
    let files = render(spec);
    let node = &files["src/acme/types/node.py"];
    // The wrapper is named after the discriminant value, not the target schema.
    assert!(
        node.contains("class Node_And("),
        "value-named wrapper:\n{node}"
    );
    assert!(
        node.contains(r#"typing.List["Node"]"#),
        "the recursive variant field is a same-file forward ref:\n{node}"
    );
    assert!(
        node.contains("update_forward_refs(Node_And, Node=Node)")
            && !node.contains("update_forward_refs(Node_Leaf)"),
        "only the recursive wrapper is repaired with the full cycle closure:\n{node}"
    );
    // The referenced schema defers its cross-module import to after the class.
    let and_node = &files["src/acme/types/and_node.py"];
    let (before_class, after_class) = and_node
        .split_once("class AndNode(")
        .expect("AndNode class body");
    assert!(
        !before_class.contains("from .node import Node"),
        "the cross-module cyclic import is not eager:\n{and_node}"
    );
    assert!(
        after_class.contains("from .node import Node")
            && after_class.contains("update_forward_refs(AndNode, Node=Node)"),
        "the cyclic import is deferred and repaired:\n{and_node}"
    );
}

/// A property whose schema node is a JSON array (a `required` list misplaced
/// inside `properties`) degrades to `Optional[Any]` rather than synthesizing a
/// bogus type and a dangling import (issue #86). Every other non-schema scalar
/// node degrades the same way, field by field — except a bare boolean or string,
/// which Fern reads as making the whole object unknown.
#[test]
fn malformed_property_schema_degrades_to_any() {
    let spec = r##"
openapi: 3.1.0
info: { title: Bad API }
paths:
  /search:
    get:
      operationId: search
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                type: object
                properties:
                  widgets:
                    type: array
                    items: { type: string }
                  required: [widgets]
                  negativeNode: -1
                  positiveNode: 1
                  floatNode: 1.5
                  nullNode: null
"##;
    let files = render(spec);
    let resp = &files["src/acme/types/search_response.py"];
    assert!(
        resp.contains("required: typing.Optional[typing.Any] = None")
            && !resp.contains("typing.Optional[typing.Optional[typing.Any]]"),
        "the array-valued node degrades to the unknown type:\n{resp}"
    );
    assert!(
        !resp.contains("import Required") && !files.contains_key("src/acme/types/widgets.py"),
        "no bogus type is synthesized or imported:\n{resp}"
    );
    for (field, wire_name) in [
        ("negative_node", "negativeNode"),
        ("positive_node", "positiveNode"),
        ("float_node", "floatNode"),
        ("null_node", "nullNode"),
    ] {
        assert!(
            resp.contains(&format!("{field}: typing_extensions.Annotated["))
                && resp.contains(&format!("FieldMetadata(alias=\"{wire_name}\")"))
                && resp.contains(&format!("pydantic.Field(alias=\"{wire_name}\")")),
            "the malformed scalar property {field} must degrade independently:\n{resp}"
        );
    }

    // A bare *boolean* or *string* property does not degrade alone: Fern reads
    // the whole object as unknown, the way its fern-python-sdk 5.41.3
    // `webflow-v2` golden types the object member of
    // `validations.additionalProperties`, and the way the certified pair (Fern
    // CLI 5.216.0 / fern-python-sdk 5.42.0) types a response whose property is
    // the string `not-a-schema`, `string` or `object`.
    for node in [
        "boolNode: true",
        "stringNode: not-a-schema",
        "stringNode: string",
        "stringNode: object",
    ] {
        let with_node = render(&spec.replace(
            "nullNode: null",
            &format!("nullNode: null\n                  {node}"),
        ));
        assert!(
            !with_node.contains_key("src/acme/types/search_response.py")
                && with_node["src/acme/client.py"].contains(
                    "def search(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:"
                ),
            "`{node}` makes the object unknown"
        );
    }
}

/// A property `$ref` naming a sibling property by JSON Pointer
/// (`#/properties/...`) inside an inline body resolves to nothing, since the
/// document has no root `properties`. It degrades to `Any`; no type is named
/// after the pointer's last segment and imported from a module never written
/// (issue #90).
#[test]
fn property_ref_outside_components_schemas_degrades_to_any() {
    let spec = r##"{
  "openapi": "3.0.3",
  "info": { "title": "Widget API", "version": "1.0.0" },
  "paths": {
    "/widgets": {
      "post": {
        "operationId": "createWidget",
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "gadget": {
                    "type": "object",
                    "properties": {
                      "primary_color": { "type": "object", "properties": { "hex": { "type": "string" } } },
                      "accent_color": { "$ref": "#/properties/gadget/properties/primary_color" }
                    }
                  },
                  "backup_color": { "$ref": "#/properties/gadget/properties/primary_color" }
                }
              }
            }
          }
        },
        "responses": { "200": { "description": "OK" } }
      }
    }
  }
}"##;
    let files = render_json(spec);
    let gadget = &files["src/acme/types/create_widget_request_gadget.py"];
    assert!(
        gadget.contains("accent_color: typing.Optional[typing.Any] = None"),
        "the nested reference is the unknown type:\n{gadget}"
    );
    let raw = &files["src/acme/raw_client.py"];
    assert!(
        raw.contains("backup_color: typing.Optional[typing.Any] = OMIT,"),
        "the body-level reference is the unknown type:\n{raw}"
    );
    assert!(
        !files.contains_key("src/acme/types/primary_color.py"),
        "no module is written for the pointer's last segment"
    );
    for (path, contents) in &files {
        for line in contents.lines().filter(|line| line.contains("import")) {
            assert!(
                !line
                    .split(|c: char| !c.is_alphanumeric() && c != '_')
                    .any(|word| word == "PrimaryColor" || word == "primary_color"),
                "{path} imports a type named after the reference's last segment: {line}"
            );
        }
    }
}

/// A root-operation nested type reaches the package-root `core` package at the
/// correct relative depth from `{pkg}/types/…` (issue #85).
#[test]
fn nested_operation_type_imports_core_at_correct_depth() {
    let spec = r##"
openapi: 3.0.3
info: { title: Nested API }
paths:
  /widgets/update:
    post:
      operationId: update_widget
      requestBody:
        content:
          application/json:
            schema:
              type: object
              properties:
                details:
                  type: object
                  properties:
                    displayName: { type: string }
      responses: { "200": { description: ok } }
"##;
    let files = render(spec);
    let nested = &files["src/acme/types/update_widget_request_details.py"];
    assert!(
        nested.contains("from ..core.serialization import FieldMetadata"),
        "an aliased field reaches core.serialization from root types:\n{nested}"
    );
    assert!(
        nested.contains("from ..core.pydantic_utilities import"),
        "core.pydantic_utilities uses the same depth:\n{nested}"
    );
    assert!(
        !nested.contains("from ...core."),
        "no import uses the depth-wrong three-dot prefix:\n{nested}"
    );
}

/// A real-world-shaped API in one spec: `components.parameters` header refs shared
/// on the path item (a required and an optional one, both riding *every* operation,
/// so both promote to the client wrapper), a `components.responses` `$ref`, a
/// tag-prefixed camelCase `operationId` (`activitiesAll` → `all`), inline schema
/// hoisting (object property, array-of-objects, property `anyOf`), an inline
/// string-enum query param, an object query param, and spec `example`s on scalar
/// fields and a query param — the shapes the apideck corpus exercises, distilled so
/// the offline suite measures them. Mirrors [`docs/matching.md`].
const CATALOG_SPEC: &str = r##"
openapi: 3.0.1
info:
  title: Catalog
paths:
  /activities:
    parameters:
      - $ref: "#/components/parameters/AppId"
      - $ref: "#/components/parameters/Tenant"
    get:
      operationId: activitiesAll
      tags: [Activities]
      parameters:
        - name: level
          in: query
          schema:
            type: string
            enum: [low, high]
        - name: filter
          in: query
          schema:
            $ref: "#/components/schemas/WidgetFilter"
        - name: limit
          in: query
          required: true
          schema:
            type: integer
          example: 25
      responses:
        "200":
          $ref: "#/components/responses/WidgetList"
    post:
      operationId: activitiesAdd
      tags: [Activities]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/Widget"
      responses:
        "200":
          $ref: "#/components/responses/OneWidget"
components:
  parameters:
    AppId:
      name: X-App-Id
      in: header
      required: true
      schema:
        type: string
    Tenant:
      name: X-Tenant
      in: header
      required: false
      schema:
        type: string
  responses:
    WidgetList:
      description: A page of widgets
      content:
        application/json:
          schema:
            $ref: "#/components/schemas/Widget"
    OneWidget:
      description: One widget
      content:
        application/json:
          schema:
            $ref: "#/components/schemas/Widget"
  schemas:
    WidgetFilter:
      type: object
      properties:
        status:
          type: string
    Widget:
      type: object
      required: [id, name, active, count]
      properties:
        id:
          type: string
          example: "wid_123"
        name:
          type: string
          example: "Gadget"
        active:
          type: boolean
          example: true
        count:
          type: integer
          example: 5
        meta:
          type: object
          properties:
            cursor:
              type: string
        stages:
          type: array
          items:
            type: object
            properties:
              label:
                type: string
        value:
          anyOf:
            - type: string
            - type: object
"##;

#[test]
fn catalog_spec_resolves_refs_hoists_inline_schemas_and_promotes_headers() {
    let files = render(CATALOG_SPEC);

    // Both ubiquitous headers promote to the client wrapper: the required one as a
    // plain `str`, the optional one as `typing.Optional[str]`.
    let wrapper = &files["src/acme/core/client_wrapper.py"];
    assert!(wrapper.contains("app_id: str"), "{wrapper}");
    assert!(
        wrapper.contains("tenant: typing.Optional[str]"),
        "{wrapper}"
    );
    // The promoted headers become wire keys on the outgoing request headers dict.
    assert!(
        wrapper.contains("headers[\"X-App-Id\"] = self._app_id"),
        "{wrapper}"
    );

    // The tag-prefixed camelCase operationId drops the tag: `activitiesAll` → `all`
    // (not `activities_all`), under the `activities` client.
    let client = &files["src/acme/activities/client.py"];
    assert!(
        client.contains("def all(") || client.contains("def all_("),
        "{client}"
    );
    assert!(client.contains("def add("), "{client}");

    // Inline schemas hoist into named tag types.
    assert!(
        files.contains_key("src/acme/types/widget_meta.py"),
        "inline object property hoisted to WidgetMeta"
    );
    assert!(
        files.contains_key("src/acme/types/widget_stages_item.py"),
        "array-of-inline-objects hoisted to WidgetStagesItem"
    );
    assert!(
        files.contains_key("src/acme/types/widget_value.py"),
        "property anyOf hoisted to a WidgetValue union alias"
    );
    let widget = &files["src/acme/types/widget.py"];
    assert!(
        widget.contains("meta: typing.Optional[WidgetMeta]"),
        "{widget}"
    );
    assert!(
        widget.contains("stages: typing.Optional[typing.List[WidgetStagesItem]]"),
        "{widget}"
    );

    // A spec `example` on a scalar field is shown verbatim in the worked example;
    // the request body's required fields carry theirs.
    let reference = &files["reference.md"];
    assert!(reference.contains("id=\"wid_123\""), "{reference}");
    assert!(reference.contains("name=\"Gadget\""), "{reference}");
    assert!(reference.contains("active=True"), "{reference}");
    assert!(reference.contains("count=5"), "{reference}");
    // `limit`'s example is declared on the *parameter*, not its schema, and the
    // parameter is `type: integer` — Fern 5.20.0 discarded a parameter-level
    // example on anything but a `type: string` parameter, then filled the
    // required argument with its synthesized integer instead (probed directly,
    // not re-measured at the certified pair; a schema-level example on the same
    // parameter would have been used verbatim, as `limit=7` and `limit=15`
    // below are).
    assert!(reference.contains("limit=1"), "{reference}");
}

/// Operations with neither an `operationId` nor a summary fall back to the lowercase
/// HTTP method plus every path segment. A declared name colliding with a Python
/// builtin still gets Fern's trailing-underscore munge.
const SYNTH_NAMING_SPEC: &str = r##"
openapi: 3.0.1
info:
  title: Synth
paths:
  /inventory:
    put:
      responses:
        "204":
          description: ""
  /{id}:
    delete:
      responses:
        "204":
          description: ""
  /reports:
    get:
      operationId: list
      responses:
        "204":
          description: ""
  /routes:
    get:
      operationId: map
      responses:
        "204":
          description: ""
"##;

#[test]
fn synthesized_names_cover_verb_resource_and_reserved_munge() {
    let files = render(SYNTH_NAMING_SPEC);
    // Untagged operations stay on Fern's package-root client.
    let client = &files["src/acme/client.py"];
    assert!(client.contains("def put_inventory("), "{client}");
    assert!(client.contains("def delete_id("), "{client}");
    // A groupless `map` operationId collides with a builtin Fern reserves and
    // becomes `map_`; `list` is one Fern leaves alone as a method name.
    assert!(client.contains("def map_("), "{client}");
    assert!(client.contains("def list("), "{client}");
}

/// Binary success responses use Fern's context-managed byte-stream API in both
/// clients, including typed error handling inside the stream lifetime.
#[test]
fn binary_response_emits_sync_and_async_byte_streams_with_typed_errors() {
    let files = render(
        r##"openapi: 3.0.1
info:
  title: Downloads
paths:
  /files/{file_id}:
    get:
      operationId: files_download
      tags: [Files]
      parameters:
        - in: path
          name: file_id
          required: true
          schema: { type: string }
      responses:
        "200":
          description: File contents.
          content:
            application/octet-stream:
              schema: { type: string, format: binary }
        "404":
          description: Missing file.
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Problem" }
components:
  schemas:
    Problem:
      type: object
      required: [message]
      properties:
        message: { type: string }
"##,
    );

    let raw = &files["src/acme/files/raw_client.py"];
    assert!(raw.contains("@contextlib.contextmanager"), "{raw}");
    assert!(raw.contains("@contextlib.asynccontextmanager"), "{raw}");
    assert!(
        raw.contains("typing.Iterator[HttpResponse[typing.Iterator[bytes]]]"),
        "{raw}"
    );
    assert!(
        raw.contains("typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]"),
        "{raw}"
    );
    assert!(
        raw.contains("_response.iter_bytes(chunk_size=_chunk_size)"),
        "{raw}"
    );
    assert!(
        raw.contains("_response.aiter_bytes(chunk_size=_chunk_size)"),
        "{raw}"
    );
    assert!(raw.contains("if _response.status_code == 404:"), "{raw}");
    assert!(raw.contains("raise NotFoundError("), "{raw}");

    let client = &files["src/acme/files/client.py"];
    assert!(
        client.contains("with self._raw_client.download("),
        "{client}"
    );
    assert!(
        client.contains("async with self._raw_client.download("),
        "{client}"
    );
}

/// A shared HTTP error class must have one stable body annotation. If operations
/// disagree about that body, generation deliberately normalizes every occurrence
/// to `Any` rather than emitting an exception class whose annotation depends on
/// endpoint order.
#[test]
fn conflicting_error_bodies_normalize_to_any_across_endpoints() {
    let files = render(
        r##"openapi: 3.0.1
info:
  title: Errors
paths:
  /alpha:
    get:
      operationId: alpha_get
      tags: [Alpha]
      responses:
        "204": { description: done }
        "400":
          description: bad alpha
          content:
            application/json:
              schema: { $ref: "#/components/schemas/AlphaProblem" }
  /beta:
    get:
      operationId: beta_get
      tags: [Beta]
      responses:
        "204": { description: done }
        "400":
          description: bad beta
          content:
            application/json:
              schema: { $ref: "#/components/schemas/BetaProblem" }
components:
  schemas:
    AlphaProblem:
      type: object
      properties:
        alpha: { type: string }
    BetaProblem:
      type: object
      properties:
        beta: { type: integer, format: int64 }
"##,
    );

    let error = &files["src/acme/errors/bad_request_error.py"];
    assert!(error.contains("body: typing.Any"), "{error}");
    for raw_path in [
        "src/acme/alpha/raw_client.py",
        "src/acme/beta/raw_client.py",
    ] {
        let raw = &files[raw_path];
        assert!(raw.contains("typing.Any,"), "{raw_path}:\n{raw}");
        assert!(raw.contains("type_=typing.Any"), "{raw_path}:\n{raw}");
    }
}

/// A referenced request schema composed with `allOf` is flattened into endpoint
/// arguments, while its nested inline enum is moved beside the tag client.
#[test]
fn referenced_all_of_body_flattens_fields_and_moves_inline_enum() {
    let files = render(
        r##"openapi: 3.0.1
info:
  title: Jobs
paths:
  /jobs:
    post:
      operationId: jobs_create
      tags: [Jobs]
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/CreateJob" }
      responses:
        "200":
          description: created
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Job" }
components:
  schemas:
    JobBase:
      type: object
      required: [name]
      properties:
        name: { type: string }
    CreateJob:
      allOf:
        - { $ref: "#/components/schemas/JobBase" }
        - type: object
          required: [priority]
          properties:
            priority:
              type: string
              enum: [low, high]
    Job:
      allOf:
        - { $ref: "#/components/schemas/JobBase" }
        - type: object
          properties:
            id: { type: integer, format: int64 }
"##,
    );

    let raw = &files["src/acme/jobs/raw_client.py"];
    assert!(raw.contains("name: str"), "{raw}");
    assert!(raw.contains("priority: CreateJobPriority"), "{raw}");
    assert!(raw.contains("\"name\": name"), "{raw}");
    assert!(raw.contains("\"priority\": priority"), "{raw}");
    assert!(files.contains_key("src/acme/jobs/types/create_job_priority.py"));
    assert!(!files.contains_key("src/acme/types/create_job.py"));
    assert!(files["src/acme/types/job.py"].contains("id: typing.Optional[int]"));
}

#[test]
fn response_hoisting_covers_numeric_names_nested_arrays_and_closed_objects() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Shapes, version: 1.0.0 }
paths:
  /shape:
    get:
      operationId: shapes_get
      tags: [Shapes]
      responses:
        '200':
          description: Found
          content:
            application/json:
              schema:
                type: object
                required: [day_0_end_time, items, metadata]
                properties:
                  day_0_end_time: { type: integer }
                  metadata:
                    type: object
                    properties: {}
                    additionalProperties: false
                  items:
                    type: array
                    items:
                      type: object
                      required: [details]
                      properties:
                        details:
                          type: object
                          required: [name]
                          properties:
                            name: { type: string }
"#,
    );
    let response = &files["src/acme/shapes/types/shapes_get_response.py"];
    assert!(response.contains("day0end_time: typing_extensions.Annotated[\n        int, FieldMetadata(alias=\"day_0_end_time\"), pydantic.Field(alias=\"day_0_end_time\")\n    ]"), "{response}");
    assert!(
        response.contains("metadata: ShapesGetResponseMetadata"),
        "{response}"
    );
    assert!(
        response.contains("items: typing.List[ShapesGetResponseItemsItem]"),
        "{response}"
    );
    let item = &files["src/acme/shapes/types/shapes_get_response_items_item.py"];
    assert!(
        item.contains("details: ShapesGetResponseItemsItemDetails"),
        "{item}"
    );
    assert!(files.contains_key("src/acme/shapes/types/shapes_get_response_metadata.py"));
}

#[test]
fn openapi_31_type_arrays_preserve_nullability_and_unknown_fallbacks() {
    let files = render(
        r#"openapi: 3.1.0
info: { title: Nullable, version: 1.0.0 }
paths:
  /value:
    get:
      operationId: nullable_get
      tags: [Nullable]
      responses:
        '200':
          description: Found
          content:
            application/json:
              schema:
                type: object
                required: [name, values, unconstrained]
                properties:
                  name: { type: [string, 'null'] }
                  values:
                    type: array
                    items: { type: ['null'] }
                  unconstrained: { type: array }
"#,
    );
    let model = &files["src/acme/nullable/types/nullable_get_response.py"];
    assert!(
        model.contains("name: typing.Optional[str] = None"),
        "{model}"
    );
    assert_eq!(
        model.matches("typing.List[typing.Any]").count(),
        2,
        "null-only and missing item schemas both use the unknown fallback: {model}"
    );
}

#[test]
fn worked_examples_render_media_component_scalar_and_composite_values() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Examples, version: 1.0.0 }
paths:
  /widgets:
    post:
      operationId: widgets_create
      tags: [Widgets]
      parameters:
        - name: limit
          in: query
          required: true
          schema: { type: integer, examples: [7] }
      requestBody:
        content:
          application/json:
            example: { active: true }
            schema: { $ref: "#/components/schemas/CreateWidget" }
      responses:
        '204': { description: Created }
  /widgets/drafts:
    post:
      operationId: widgets_draft
      tags: [Widgets]
      requestBody:
        content:
          application/json:
            schema: { $ref: "#/components/schemas/CreateWidget" }
      responses:
        '204': { description: Drafted }
components:
  schemas:
    WidgetState: { type: string, enum: [ACTIVE, DISABLED] }
    CreateWidget:
      type: object
      example:
        name: Example Widget
        state: DISABLED
        labels: [regional, global]
        properties: { custom: value }
      properties:
        name: { type: string }
        active: { type: boolean }
        state: { $ref: "#/components/schemas/WidgetState" }
        labels: { type: array, items: { type: string } }
        properties: { type: object, additionalProperties: { type: string } }
"##,
    );
    let client = &files["src/acme/widgets/client.py"];
    // `create`'s media example is its whole worked request: the component
    // example does not patch the fields it leaves out. `draft` declares no
    // media example, so the component example supplies every value; each
    // method's snippet appears once in the sync and once in the async client.
    let count = |needle: &str| client.matches(needle).count();
    assert_eq!(count("limit=7"), 2, "{client}");
    assert_eq!(count("active=True"), 2, "{client}");
    assert_eq!(count("name=\"Example Widget\""), 2, "{client}");
    assert_eq!(count("state=WidgetState.DISABLED"), 2, "{client}");
    assert_eq!(count("labels=[\"regional\", \"global\"]"), 2, "{client}");
    assert_eq!(count("properties={\"custom\": \"value\"}"), 2, "{client}");
    let create = client
        .split("def draft(")
        .next()
        .expect("the sync client documents create before draft");
    assert!(create.contains("active=True"), "{create}");
    assert!(!create.contains("Example Widget"), "{create}");
}

#[test]
fn multipart_fallbacks_emit_optional_unknown_and_file_only_empty_data() {
    let files = render(
        r#"openapi: 3.1.0
info: { title: Uploads, version: 1.0.0 }
paths:
  /unknown:
    post:
      operationId: uploads_unknown
      tags: [Uploads]
      requestBody:
        content:
          multipart/form-data:
            schema:
              type: object
              properties:
                payload: {}
                labels: { type: array, items: { type: string } }
                note: { type: string }
      responses:
        '204': { description: Created }
  /file:
    post:
      operationId: uploads_file
      tags: [Uploads]
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              required: [document]
              properties:
                document: { type: string, format: binary }
      responses:
        '204': { description: Created }
"#,
    );
    let raw = &files["src/acme/uploads/raw_client.py"];
    assert!(
        raw.contains("payload: typing.Optional[typing.Any] = OMIT"),
        "{raw}"
    );
    assert!(
        raw.contains(
            r#""payload": json.dumps(jsonable_encoder(payload)) if payload is not OMIT else OMIT"#
        ),
        "unknown form values must be JSON encoded: {raw}"
    );
    // A list of primitives is handed to httpx as the list itself, so the field
    // repeats per item (fern-python-sdk 5.41.3).
    assert!(
        raw.contains(r#""labels": jsonable_encoder(labels) if labels is not OMIT else OMIT"#),
        "a primitive list form value must repeat its field: {raw}"
    );
    assert!(
        raw.contains(r#""note": note"#),
        "scalar form values stay unencoded: {raw}"
    );
    assert!(raw.contains("document: core.File"), "{raw}");
    assert!(
        raw.contains("data={},"),
        "file-only multipart must retain an empty data map: {raw}"
    );
    assert!(
        raw.contains("files={\n                \"document\": document,"),
        "{raw}"
    );
    assert!(raw.contains("force_multipart=True"), "{raw}");
}

#[test]
fn multipart_related_uses_declared_part_content_types_when_json_is_absent() {
    let files = render(
        r#"openapi: 3.1.0
info: { title: Related Upload, version: 1.0.0 }
paths:
  /upload:
    post:
      operationId: uploads_create
      tags: [Uploads]
      requestBody:
        content:
          multipart/related:
            encoding:
              metadata: { contentType: application/json }
              document: { contentType: application/pdf }
            schema:
              type: object
              properties:
                metadata: { $ref: '#/components/schemas/Metadata' }
                document: { type: string, format: binary }
      responses: { '204': { description: Created } }
components:
  schemas:
    Metadata: { type: object, properties: { name: { type: string } } }
"#,
    );
    let raw = &files["src/acme/uploads/raw_client.py"];
    assert!(
        raw.contains("json.dumps(jsonable_encoder(metadata))"),
        "{raw}"
    );
    assert!(raw.contains("\"application/json\""), "{raw}");
    assert!(
        raw.contains(
            "core.with_content_type(file=document, default_content_type=\"application/pdf\")"
        ),
        "{raw}"
    );
    assert!(raw.contains("force_multipart=True"), "{raw}");
}

#[test]
fn untagged_tag_named_and_ignored_body_operations_choose_the_right_surface() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Routing, version: 1.0.0 }
paths:
  /root:
    get:
      operationId: root_get
      responses:
        '200': { description: OK, content: { application/json: { schema: { type: string } } } }
      requestBody:
        content:
          application/json:
            schema: { type: string }
  /widgets:
    post:
      operationId: widgets
      tags: [widgets]
      requestBody:
        content:
          text/plain:
            schema: { type: string }
      responses:
        '204': { description: Done }
"#,
    );
    let root = &files["src/acme/raw_client.py"];
    assert!(root.contains("def root_get("), "{root}");
    assert!(
        !root.contains("request:"),
        "GET request bodies must be ignored: {root}"
    );
    assert!(
        root.contains("def widgets("),
        "tag-equal operation IDs remain on the root surface: {root}"
    );
    assert!(!files.contains_key("src/acme/widgets/raw_client.py"));
    let client = &files["src/acme/client.py"];
    assert!(
        client.contains("def root_get("),
        "untagged operation must be available on the root client: {client}"
    );
    assert!(
        client.contains("def widgets("),
        "tag-equal operation must be available on the root client: {client}"
    );
}

#[test]
fn component_request_body_refs_and_vendor_json_maps_reach_normalized_media_paths() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Media, version: 1.0.0 }
paths:
  /credentials:
    post:
      operationId: identity_add
      tags: [Identity]
      requestBody: { $ref: "#/components/requestBodies/CredentialBody" }
      responses:
        '204': { description: Added }
  /manifests/{id}:
    post:
      operationId: imports_manifest
      tags: [Imports]
      parameters:
        - { name: id, in: path, required: true, schema: { type: string } }
      requestBody:
        required: true
        content:
          application/vnd.example+json:
            schema: { type: object }
      responses:
        '204': { description: Imported }
components:
  requestBodies:
    CredentialBody:
      required: true
      content:
        application/json:
          schema: { $ref: "#/components/schemas/Credential" }
  schemas:
    Credential:
      type: object
      required: [username]
      properties:
        username: { type: string }
"##,
    );
    let identity = &files["src/acme/identity/raw_client.py"];
    assert!(identity.contains("username: str"), "{identity}");
    assert!(
        identity.contains("json={\n                \"username\": username,"),
        "{identity}"
    );
    let imports = &files["src/acme/imports/raw_client.py"];
    assert!(
        imports.contains("request: typing.Dict[str, typing.Any]"),
        "{imports}"
    );
    assert!(
        imports.contains("\"content-type\": \"application/vnd.example+json\""),
        "{imports}"
    );
}

#[test]
fn binary_request_media_selection_covers_exact_wildcard_and_vendor_json() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Binary, version: 1.0.0 }
paths:
  /import:
    post:
      operationId: widgets_upload
      tags: [Widgets]
      requestBody:
        content:
          application/zip:
            schema: { $ref: "#/components/schemas/FileContent" }
      responses:
        '204': { description: Imported }
  /create:
    post:
      operationId: widgets_create
      tags: [Widgets]
      requestBody:
        content:
          '*/*':
            schema: { $ref: "#/components/schemas/FileContent" }
          application/vnd.create+json:
            schema: { $ref: "#/components/schemas/CreateWidget" }
      responses:
        '204': { description: Created }
  /raw:
    post:
      operationId: widgets_raw
      tags: [Widgets]
      requestBody:
        required: true
        content:
          '*/*':
            schema: { type: string, format: binary }
      responses:
        '204': { description: Accepted }
  /export:
    get:
      operationId: widgets_export
      tags: [Widgets]
      description: Exports all widgets.
      responses:
        '200':
          description: Export
          content:
            application/zip:
              schema: { $ref: "#/components/schemas/FileContent" }
components:
  schemas:
    FileContent: { type: string, format: binary }
    CreateWidget:
      type: object
      properties:
        name: { type: string }
"##,
    );
    let raw = &files["src/acme/widgets/raw_client.py"];
    let upload = raw.split("def upload(").nth(1).expect("ZIP upload method");
    assert!(upload.contains("content=request,\n            headers={\n                \"content-type\": \"application/zip\""), "{upload}");
    assert!(
        upload.contains("request: typing.Optional[FileContent] = None"),
        "{upload}"
    );
    let create = raw
        .split("def create(")
        .nth(1)
        .expect("wildcard request method");
    let create = create.split("\n    def ").next().unwrap_or(create);
    assert!(
        create.contains("content=request,")
            && create.contains("\"content-type\": \"*/*\"")
            && !create.contains("json=request,"),
        "a wildcard binary alternative beside JSON sends its bytes raw under `*/*` (the `wildcard-binary-body-raw-content` departure, #1086): {create}"
    );
    let raw_upload = raw
        .split("def raw(")
        .nth(1)
        .expect("inline wildcard request method");
    assert!(
        raw_upload.contains("request: bytes") && raw_upload.contains("json=request,"),
        "inline wildcard binary bodies use Fern's bytes contract: {raw_upload}"
    );
    let client = &files["src/acme/widgets/client.py"];
    let raw_example = client
        .split("def raw(")
        .nth(1)
        .expect("inline wildcard high-level method");
    // Fern writes the declared string example as `request="string"` to this
    // `bytes` parameter; crozier passes it as a bytes literal (#987).
    assert!(
        raw_example.contains("request: bytes")
            && raw_example.contains("request=b\"string\"")
            && !raw_example.contains("request=\"string\""),
        "the high-level bytes contract's example is a bytes literal: {raw_example}"
    );
    // At the certified pair the reference writer types an inline `*/*` binary
    // body as `bytes`, as the `apideck.com-file-storage` golden documents
    // `files.upload`'s request.
    let reference = &files["reference.md"];
    // The heading links the method's lines (`client.py#L<start>-L<end>`), as Fern 5.41.25 does.
    let (before_raw, raw_reference) = reference
        .split_once("\">raw</a>")
        .expect("raw reference entry");
    assert!(
        before_raw
            .rsplit("href=")
            .next()
            .is_some_and(|link| link.contains("src/acme/widgets/client.py#L")),
        "{reference}"
    );
    assert!(
        raw_reference.contains("**request:** `bytes`")
            && !raw_reference.contains("**request:** `str`"),
        "Fern's reference writer types the inline binary body as bytes: {reference}"
    );
    assert!(
        raw.contains("@contextlib.contextmanager"),
        "referenced binary responses stream: {raw}"
    );
    assert!(
        !raw.contains("HttpResponse[FileContent]"),
        "binary aliases are not used as response models: {raw}"
    );
    assert!(
        raw.contains("Exports all widgets.\n\n        Parameters"),
        "{raw}"
    );
}

#[test]
fn referenced_unknown_response_keeps_empty_body_guard() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Proxy, version: 1.0.0 }
paths:
  /proxy:
    get:
      operationId: proxy_get
      tags: [Proxy]
      responses:
        '200': { $ref: "#/components/responses/Ok" }
components:
  responses:
    Ok:
      description: Arbitrary JSON
      content:
        application/json:
          schema: {}
"##,
    );
    let raw = &files["src/acme/proxy/raw_client.py"];
    assert!(raw.contains("HttpResponse[typing.Any]"), "{raw}");
    assert!(
        raw.contains("if _response is None or not _response.text.strip():"),
        "a referenced unknown response keeps Fern's empty-body guard: {raw}"
    );
}

#[test]
fn octet_stream_request_uses_bytes_transport() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Octets, version: 1.0.0 }
paths:
  /upload:
    post:
      operationId: octets_upload
      tags: [Octets]
      requestBody:
        content:
          application/octet-stream: { schema: { type: string, format: binary } }
      responses: { '204': { description: Uploaded } }
"#,
    );
    let raw = &files["src/acme/octets/raw_client.py"];
    assert!(
        raw.contains(
            "request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]"
        ),
        "{raw}"
    );
    assert!(raw.contains("content=request,"), "{raw}");
    assert!(
        raw.contains("\"content-type\": \"application/octet-stream\""),
        "{raw}"
    );
}

#[test]
fn optional_basic_auth_and_parameter_enums_emit_all_specialized_fragments() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Auth, version: 1.0.0 }
security: []
paths:
  /widgets/{state}:
    post:
      operationId: widgets_update
      tags: [Widgets]
      parameters:
        - name: state
          in: path
          required: true
          schema: { type: string, enum: [ACTIVE, DISABLED] }
        - name: X-Widget-Mode
          in: header
          required: true
          schema: { type: string, enum: [FAST, SAFE] }
      requestBody:
        content:
          multipart/form-data:
            schema:
              type: object
              required: [action]
              properties:
                action: { type: string, enum: [START, STOP] }
                file: { type: string, format: binary }
      responses:
        '204': { description: Updated }
  /widgets:
    get:
      operationId: widgets_list
      tags: [Widgets]
      responses:
        '204': { description: Listed }
components:
  securitySchemes:
    Basic:
      type: http
      scheme: basic
"#,
    );
    let root = &files["src/acme/client.py"];
    assert!(
        root.contains(
            "username: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None"
        ),
        "{root}"
    );
    assert!(
        root.contains(
            "password: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None"
        ),
        "{root}"
    );
    let wrapper = &files["src/acme/core/client_wrapper.py"];
    assert!(
        wrapper.contains("if username is not None and password is not None:"),
        "{wrapper}"
    );
    assert!(
        wrapper.contains("httpx.BasicAuth(username, password)._auth_header"),
        "{wrapper}"
    );
    let raw = &files["src/acme/widgets/raw_client.py"];
    assert!(raw.contains("state: WidgetsUpdateRequestState"), "{raw}");
    assert!(
        raw.contains("widget_mode: WidgetsUpdateRequestXWidgetMode"),
        "{raw}"
    );
    assert!(raw.contains("action: WidgetsUpdateRequestAction"), "{raw}");
    // `file` is outside `required`, and Fern spreads an optional multipart part in
    // conditionally rather than sending a `None` one — DaniWeb's `csv` is the
    // corpus's witness; `a_required_multipart_file_part_is_passed_unconditionally`
    // below covers the other half.
    assert!(
        raw.contains("files={\n                **({\"file\": file} if file is not None else {}),"),
        "{raw}"
    );
    for module in [
        "widgets_update_request_state.py",
        "widgets_update_request_x_widget_mode.py",
        "widgets_update_request_action.py",
    ] {
        assert!(
            files.contains_key(&format!("src/acme/widgets/types/{module}")),
            "missing {module}"
        );
    }
}

/// Drive every committed feature fixture through the library boundary. The
/// binary fixture tests pin these files too, but subprocess execution does not
/// contribute coverage; this test compares every non-aggregator Python module
/// in-process, through the same comparison engine and departure ledger as the
/// binary gates, so the same production branches are measured by llvm-cov.
#[test]
fn committed_feature_fixture_python_matches_in_process() {
    let repo = Path::new(env!("CARGO_MANIFEST_DIR"));
    let root = repo.join("tests/fixtures");
    let mut fixtures = Vec::new();
    for entry in std::fs::read_dir(&root).unwrap() {
        let entry = entry.unwrap();
        if entry.path().join("openapi.yml").is_file() && entry.path().join("expected").is_dir() {
            fixtures.push(entry.path());
        }
    }
    fixtures.sort();
    assert!(fixtures.len() >= 25, "fixture corpus unexpectedly shrank");
    let ledger = departures_ledger::Ledger::load(repo)
        .unwrap_or_else(|failures| panic!("{}", failures.join("\n")));

    for fixture in fixtures {
        let name = fixture.file_name().unwrap().to_string_lossy();
        let compared = fixture_match_count(&fixture, &ledger)
            .unwrap_or_else(|failures| panic!("{}", failures.join("\n")));
        assert!(
            compared >= 5,
            "fixture {name} had only {compared} byte-matched concrete Python modules"
        );
    }
}

/// How many concrete Python modules crozier renders in-process for the
/// committed fixture `fixture` match its Fern golden under the comparison
/// engine. A module that differs is simply not counted unless a `ledger` row
/// names it; every ledger failure is fatal — a golden the inventory does not
/// record, a departure a counted module applies that no row records (or a row
/// on a counted module the engine no longer applies), and a module a row names
/// that crozier does not render or that still differs.
fn fixture_match_count(
    fixture: &Path,
    ledger: &departures_ledger::Ledger,
) -> Result<usize, Vec<String>> {
    let name = fixture.file_name().unwrap().to_string_lossy();
    let golden = format!("tests/fixtures/{name}/expected");
    if !ledger.compares(&golden) {
        return Err(vec![format!(
            "golden `{golden}` is not a tree any comparison reads: {} does not record it",
            departures_ledger::INVENTORY
        )]);
    }
    let rows = ledger.golden(&golden, &[])?;
    // The files the corpus gate accounts for at file level, which no row names.
    let carved = ledger.carved_out(&golden);
    let spec = std::fs::read_to_string(fixture.join("openapi.yml")).unwrap();
    let expected_src_root = fixture.join("expected/src");
    let expected_src = std::fs::read_dir(&expected_src_root)
        .unwrap()
        .filter_map(Result::ok)
        .map(|entry| entry.path())
        .find(|path| path.is_dir())
        .unwrap();
    let package = expected_src.file_name().unwrap().to_str().unwrap();
    // The distribution the golden was generated under, which the client
    // wrapper's identity header names.
    let pyproject = std::fs::read_to_string(fixture.join("expected/pyproject.toml")).unwrap();
    let project = pyproject
        .lines()
        .find_map(|line| line.strip_prefix("name = \""))
        .and_then(|rest| rest.strip_suffix('"'))
        .unwrap_or(package);
    let files = render_project(&spec, package, project);
    let mut expected_files = Vec::new();
    python_files_below(&expected_src, &mut expected_files);
    let expected: Vec<(String, String)> = expected_files
        .iter()
        .map(|path| {
            let rel = path
                .strip_prefix(fixture.join("expected"))
                .unwrap()
                .to_string_lossy()
                .replace('\\', "/");
            (rel, std::fs::read_to_string(path).unwrap())
        })
        .collect();
    // The source document, as the corpus gate supplies it, so a departure
    // whose rule reads the specification applies here too.
    let context = crozier::departures::Context::from_sources(
        expected
            .iter()
            .map(|(rel, text)| (rel.as_str(), text.as_str())),
        files
            .iter()
            .map(|(rel, text)| (rel.as_str(), text.as_str())),
    )
    .with_source_document(
        crozier::openapi::load(&fixture.join("openapi.yml")).expect("the fixture's document loads"),
    );
    let mut counted = std::collections::BTreeSet::new();
    let mut observed = Vec::new();
    let mut failures = Vec::new();
    for (rel, fern) in &expected {
        if rel.ends_with("/__init__.py") || carved.contains(rel) {
            continue;
        }
        let Some(actual) = files.get(rel) else {
            if rows.names(rel) {
                failures.push(format!(
                    "{}: a row names {rel}, which crozier does not render in-process",
                    departures_ledger::LEDGER
                ));
            }
            continue;
        };
        match crozier::parity::compare_file(&context, rel, actual, fern) {
            Ok(compared) if compared.matches() => {
                counted.insert(rel.clone());
                observed.extend(compared.departures.iter().map(|departure| {
                    (rel.clone(), departure.line.get(), departure.id.to_string())
                }));
            }
            // A module a row names must match under the engine; any other
            // module that differs is uncounted.
            Ok(compared) if rows.names(rel) => failures.push(format!(
                "{}: a row names {rel}, but crozier's module still differs from Fern's once \
                 every departure is applied — fix the generator\n{}",
                departures_ledger::LEDGER,
                compared.diff().unwrap_or_default()
            )),
            Ok(_) => {}
            Err(error) => failures.push(format!("{rel}: {error}")),
        }
    }
    failures.extend(rows.check(&observed, &|rel| counted.contains(rel)));
    if failures.is_empty() {
        Ok(counted.len())
    } else {
        Err(failures)
    }
}

/// The spec of the scratch fixture the ledger tests below author.
const LEDGER_FIXTURE_SPEC: &str = "openapi: 3.0.3
info: { title: Demo, version: 1.0.0 }
paths: {}
components:
  schemas:
    Widget:
      type: object
      properties:
        name: { type: string }
";

/// The scratch fixture's golden.
const LEDGER_GOLDEN: &str = "tests/fixtures/demo/expected";

/// The scratch fixture's client wrapper, where crozier's headers depart.
const WRAPPER: &str = "src/demo/core/client_wrapper.py";

/// Another module of the scratch fixture.
const WIDGET: &str = "src/demo/types/widget.py";

/// crozier's in-process rendering of the scratch fixture.
fn rendered() -> HashMap<String, String> {
    render_package(LEDGER_FIXTURE_SPEC, "demo")
}

/// Fern's client wrapper: crozier's with Fern's header names.
fn fern_wrapper(text: &str) -> String {
    assert!(text.contains("\"X-Crozier-Language\""), "{text}");
    text.replace("\"X-Crozier-", "\"X-Fern-")
}

/// The ledger rows recording every header departure of crozier's wrapper.
fn wrapper_rows() -> String {
    rendered()[WRAPPER]
        .lines()
        .enumerate()
        .filter(|(_, line)| line.trim_start().starts_with("\"X-Crozier-"))
        .map(|(index, _)| {
            format!(
                "{LEDGER_GOLDEN}\t{LEDGER_GOLDEN}\t{WRAPPER}\t{}\tsdk-identity-header-prefix\n",
                index + 1
            )
        })
        .collect()
}

/// A scratch repository holding one fixture, `tests/fixtures/demo`, whose
/// golden is crozier's own in-process output with `edit` applied to each file,
/// the ledger holding `rows`, and an inventory recording that golden.
fn ledger_fixture(rows: &str, edit: impl Fn(&str, &str) -> String) -> tempfile::TempDir {
    let root = tempfile::tempdir().expect("scratch repository");
    let put = |rel: &str, text: &str| {
        let path = root.path().join(rel);
        std::fs::create_dir_all(path.parent().unwrap()).unwrap();
        std::fs::write(path, text).unwrap();
    };
    put("tests/fixtures/demo/openapi.yml", LEDGER_FIXTURE_SPEC);
    put(
        &format!("{LEDGER_GOLDEN}/pyproject.toml"),
        "name = \"demo\"\n",
    );
    for (rel, text) in rendered() {
        put(&format!("{LEDGER_GOLDEN}/{rel}"), &edit(&rel, &text));
    }
    put(
        departures_ledger::LEDGER,
        &format!("{}\n{rows}", departures_ledger::HEADER),
    );
    put(
        departures_ledger::INVENTORY,
        &format!("{{\"goldens\": {{\"{LEDGER_GOLDEN}\": {{}}}}}}\n"),
    );
    root
}

/// Fern's side of the scratch fixture: crozier's output with Fern's headers.
fn as_fern(rel: &str, text: &str) -> String {
    if rel == WRAPPER {
        fern_wrapper(text)
    } else {
        text.to_string()
    }
}

/// The match count over the scratch fixture of `root`.
fn ledger_fixture_count(root: &tempfile::TempDir) -> Result<usize, Vec<String>> {
    let ledger = departures_ledger::Ledger::load(root.path())?;
    fixture_match_count(&root.path().join("tests/fixtures/demo"), &ledger)
}

/// Assert the in-process comparison of `root` fails, one failure saying `says`.
fn assert_in_process_refuses(root: &tempfile::TempDir, says: &str) {
    let failures = ledger_fixture_count(root).expect_err("the ledger failure is fatal");
    assert!(
        failures.iter().any(|failure| failure.contains(says)),
        "expected a failure saying {says:?}: {failures:#?}"
    );
}

#[test]
fn recorded_departures_count_and_an_unnamed_mismatch_stays_uncounted() {
    let rows = wrapper_rows();
    assert!(rows.lines().count() >= 3, "{rows}");
    let baseline =
        ledger_fixture_count(&ledger_fixture(&rows, as_fern)).expect("every departure is recorded");
    // Five other modules match, so the count floor alone would pass a drop.
    assert!(baseline >= 6, "{baseline}");
    // A module no row names that differs is an ordinary mismatch: uncounted.
    let gadget = |rel: &str, text: &str| {
        if rel == WIDGET {
            text.replace("class Widget(", "class Gadget(")
        } else {
            as_fern(rel, text)
        }
    };
    assert_eq!(
        ledger_fixture_count(&ledger_fixture(&rows, gadget)),
        Ok(baseline - 1)
    );
}

#[test]
fn every_ledger_failure_is_fatal_in_process() {
    let rows = wrapper_rows();
    // The departures applied, but no row records them.
    assert_in_process_refuses(&ledger_fixture("", as_fern), "is unrecorded");
    // The rows, but the golden already holds crozier's headers: stale.
    assert_in_process_refuses(
        &ledger_fixture(&rows, |_, text| text.to_string()),
        "is stale",
    );
    // A module the ledger names that still differs once departures apply.
    let drifted = |rel: &str, text: &str| {
        if rel == WRAPPER {
            format!("{}ALPHA = 1\n", fern_wrapper(text))
        } else {
            text.to_string()
        }
    };
    assert_in_process_refuses(&ledger_fixture(&rows, drifted), "still differs");
    // A module a row names that crozier does not render.
    let root = ledger_fixture(&rows, as_fern);
    let extra = "src/demo/types/extra.py";
    std::fs::write(
        root.path().join(LEDGER_GOLDEN).join(extra),
        "class Extra:\n    pass\n",
    )
    .unwrap();
    std::fs::write(
        root.path().join(departures_ledger::LEDGER),
        format!(
            "{}\n{rows}{LEDGER_GOLDEN}\t{LEDGER_GOLDEN}\t{extra}\t1\tsdk-identity-header-prefix\n",
            departures_ledger::HEADER
        ),
    )
    .unwrap();
    assert_in_process_refuses(&root, "which crozier does not render in-process");
    // An invalid ledger: rows out of order.
    let reversed: String = rows.lines().rev().map(|row| format!("{row}\n")).collect();
    let failures = departures_ledger::Ledger::load(ledger_fixture(&reversed, as_fern).path())
        .expect_err("an unsorted ledger");
    assert!(
        failures
            .iter()
            .any(|failure| failure.contains("rows are sorted")),
        "{failures:#?}"
    );
}

#[test]
fn a_fixture_golden_the_inventory_lacks_is_fatal_in_process() {
    let root = ledger_fixture("", |_, text| text.to_string());
    std::fs::write(
        root.path().join(departures_ledger::INVENTORY),
        "{\"goldens\": {}}\n",
    )
    .unwrap();
    let failures = ledger_fixture_count(&root).expect_err("an unregistered golden is fatal");
    assert!(
        failures
            .iter()
            .any(|failure| failure.contains("tests/fixtures/demo/expected")
                && failure.contains("not a tree any comparison reads")),
        "{failures:#?}"
    );
}

#[test]
fn reference_and_docstring_alignment_covers_wrapping_order_and_blank_paragraphs() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Docs, version: 1.0.0 }
servers:
  - url: /api/v1
    description: Stable API
paths:
  /widgets/{second}/{first}:
    get:
      operationId: widgets_list
      tags: [Widgets]
      description: |
        Lists widgets.

        Preserves the second paragraph.

      parameters:
        - name: first
          in: path
          required: true
          description: |
            First identifier.
            Continued detail.
          schema: { type: string }
        - name: second
          in: path
          required: true
          description: Second identifier.
          schema: { type: string }
        - name: status
          in: query
          description: |
            Status filter.
            May be repeated.
          schema:
            type: array
            items: { $ref: "#/components/schemas/WidgetStatus" }
      responses:
        '200':
          description: Matching widgets.
          content:
            application/json:
              schema:
                type: array
                items: { $ref: "#/components/schemas/Widget" }
components:
  schemas:
    WidgetStatus: { type: string, enum: [ACTIVE, DISABLED] }
    Widget:
      type: object
      required: [id]
      properties: { id: { type: string } }
"##,
    );
    let raw = &files["src/acme/widgets/raw_client.py"];
    let second = raw.find("second: str").unwrap();
    let first = raw.find("first: str").unwrap();
    assert!(
        second < first,
        "path arguments follow URL placeholder order: {raw}"
    );
    assert!(
        raw.contains("            First identifier.\n            Continued detail."),
        "{raw}"
    );
    assert!(
        raw.contains("            Status filter.\n            May be repeated."),
        "{raw}"
    );
    assert!(
        raw.contains("typing.Union[WidgetStatus, typing.Sequence[WidgetStatus]]"),
        "{raw}"
    );
    let reference = &files["reference.md"];
    assert!(
        reference.contains("Lists widgets.\n\nPreserves the second paragraph."),
        "{reference}"
    );
    assert!(
        reference.contains("typing.Sequence[WidgetStatus]"),
        "{reference}"
    );
    assert!(
        reference.contains("First identifier.\nContinued detail."),
        "{reference}"
    );
    let environment = &files["src/acme/environment.py"];
    assert!(
        environment.contains("DEFAULT = \"/api/v1\""),
        "{environment}"
    );
    assert!(files["src/acme/client.py"].contains("AcmeApiEnvironment.DEFAULT"));
}

/// The five parameter-style corpus rows (114-118) each pinned a rule about bytes
/// a caller sees; these drive the same shapes through the real generator.
#[test]
fn a_number_schema_with_an_integer_format_is_a_python_int() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Counts, version: 1.0.0 }
paths:
  /widgets:
    get:
      operationId: widgets_list
      tags: [Widgets]
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Counts" }
components:
  schemas:
    Counts:
      type: object
      required: [id]
      properties:
        id: { type: number, format: int32 }
        big: { type: number, format: int64 }
        ratio: { type: number, format: float }
        plain: { type: number }
"##,
    );
    let model = &files["src/acme/types/counts.py"];
    assert!(model.contains("id: int"), "{model}");
    assert!(
        model.contains("big: typing.Optional[int] = None"),
        "{model}"
    );
    assert!(
        model.contains("ratio: typing.Optional[float] = None"),
        "{model}"
    );
    assert!(
        model.contains("plain: typing.Optional[float] = None"),
        "{model}"
    );
}

#[test]
fn an_apostrophe_in_an_enum_value_is_a_contraction_not_a_word_boundary() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Sizes, version: 1.0.0 }
paths:
  /widgets:
    get:
      operationId: widgets_list
      tags: [Widgets]
      parameters:
        - name: size
          in: query
          schema: { type: string, enum: ["Don't Know", "Self-employed"] }
      responses: { '204': { description: OK } }
"#,
    );
    let module = &files["src/acme/widgets/types/widgets_list_request_size.py"];
    assert!(module.contains("DONT_KNOW = \"Don't Know\""), "{module}");
    assert!(!module.contains("DON_T_KNOW"), "{module}");
}

#[test]
fn a_path_segment_no_identifier_can_hold_is_folded_before_the_type_context() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Users, version: 1.0.0 }
paths:
  /users/~:
    patch:
      tags: [Users]
      requestBody:
        content:
          multipart/form-data:
            schema:
              type: object
              properties:
                company_size: { type: string, enum: [SMALL, LARGE] }
      responses: { '204': { description: Updated } }
"#,
    );
    assert!(
        files.contains_key("src/acme/users/types/patch_users_request_company_size.py"),
        "hoisted module names: {:?}",
        files
            .keys()
            .filter(|k| k.contains("users/types"))
            .collect::<Vec<_>>()
    );
    let raw = &files["src/acme/users/raw_client.py"];
    assert!(raw.contains("\"users/~\""), "{raw}");
}

#[test]
fn a_property_whose_all_of_holds_one_inline_member_is_that_member() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Wrapped, version: 1.0.0 }
paths:
  /widgets:
    get:
      operationId: widgets_list
      tags: [Widgets]
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    allOf:
                      - type: array
                        items: { $ref: "#/components/schemas/Widget" }
components:
  schemas:
    Widget:
      type: object
      properties: { name: { type: string } }
"##,
    );
    let model = &files["src/acme/widgets/types/widgets_list_response.py"];
    assert!(
        model.contains("data: typing.Optional[typing.List[Widget]] = None"),
        "{model}"
    );
    assert!(
        !files
            .keys()
            .any(|name| name.ends_with("widgets_list_response_data.py")),
        "a one-member allOf coined a wrapper model: {:?}",
        files.keys().collect::<Vec<_>>()
    );
}

#[test]
fn an_authorization_parameter_stays_per_method_and_content_type_is_dropped() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Gateway, version: 1.0.0 }
paths:
  /alpha:
    post:
      operationId: alpha_run
      tags: [Alpha]
      parameters:
        - { name: Authorization, in: header, required: true, schema: { type: string } }
        - { name: Content-Type, in: header, required: true, schema: { type: string } }
      responses: { '204': { description: OK } }
  /beta:
    post:
      operationId: beta_run
      tags: [Beta]
      parameters:
        - { name: Authorization, in: header, required: true, schema: { type: string } }
      responses: { '204': { description: OK } }
"#,
    );
    let wrapper = &files["src/acme/core/client_wrapper.py"];
    assert!(!wrapper.contains("authorization"), "{wrapper}");
    let raw = &files["src/acme/alpha/raw_client.py"];
    assert!(raw.contains("authorization: str"), "{raw}");
    assert!(!raw.contains("content_type"), "{raw}");
}

#[test]
fn a_description_keeps_its_trailing_carriage_return_in_the_markdown_writers() {
    let files = render(
        "openapi: 3.0.3\ninfo: { title: Notes, version: 1.0.0 }\npaths:\n  /notes:\n    get:\n      operationId: notes_list\n      tags: [Notes]\n      description: \"Reads the notes.\\r\\n\"\n      responses: { '204': { description: OK } }\n",
    );
    let reference = &files["reference.md"];
    assert!(reference.contains("Reads the notes.\r\n"), "{reference:?}");
}

/// An `http` `basic` scheme wires optional credentials whether or not a Security
/// Requirement Object names it, as a bearer scheme does: the certified pair keeps
/// `username` and `password` on `nexmo-messages` with its operation's `security`
/// deleted, and on `apache.org` with its root `security: []` deleted.
#[test]
fn an_http_basic_scheme_no_requirement_selects_still_wires_optional_credentials() {
    let unreferenced = render(
        r#"openapi: 3.0.3
info: { title: Open, version: 1.0.0 }
paths:
  /widgets:
    get:
      operationId: widgets_list
      tags: [Widgets]
      responses: { '204': { description: OK } }
components:
  securitySchemes:
    basic_auth: { type: http, scheme: basic }
"#,
    );
    let wrapper = &unreferenced["src/acme/core/client_wrapper.py"];
    assert!(
        wrapper.contains(
            "username: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None"
        ),
        "{wrapper}"
    );
    assert!(
        wrapper.contains("if username is not None and password is not None:"),
        "{wrapper}"
    );

    let requested = render(
        r#"openapi: 3.0.3
info: { title: Closed, version: 1.0.0 }
security: []
paths:
  /widgets:
    get:
      operationId: widgets_list
      tags: [Widgets]
      responses: { '204': { description: OK } }
components:
  securitySchemes:
    basic_auth: { type: http, scheme: basic }
"#,
    );
    let wrapper = &requested["src/acme/core/client_wrapper.py"];
    assert!(
        wrapper.contains("httpx.BasicAuth(username, password)"),
        "{wrapper}"
    );
}

#[test]
fn a_shared_undescribed_request_body_drops_the_explicit_content_type() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Secrets, version: 1.0.0 }
paths:
  /secrets:
    post:
      operationId: secrets_create
      tags: [Secrets]
      requestBody:
        content:
          application/json:
            schema: { $ref: "#/components/schemas/MutableSecret" }
      responses: { '204': { description: Created } }
  /secrets/replace:
    post:
      operationId: secrets_replace
      tags: [Secrets]
      requestBody:
        content:
          application/json:
            schema: { $ref: "#/components/schemas/MutableSecret" }
      responses: { '204': { description: Replaced } }
  /solo:
    post:
      operationId: solo_create
      tags: [Solo]
      requestBody:
        content:
          application/json:
            schema: { $ref: "#/components/schemas/GrantInfo" }
      responses: { '204': { description: Created } }
components:
  schemas:
    MutableSecret:
      type: object
      required: [name]
      properties:
        name: { type: string, description: The secret name. }
        tenant: { type: string }
    GrantInfo:
      type: object
      required: [grant_account_id]
      properties:
        grant_account_id: { type: string, description: The account. }
        counterparty: { type: string }
"##,
    );
    let shared = &files["src/acme/secrets/raw_client.py"];
    assert!(
        !shared.contains("\"content-type\": \"application/json\""),
        "a body two operations post, described nowhere, drops the header: {shared}"
    );
    let solo = &files["src/acme/solo/raw_client.py"];
    assert!(
        solo.contains("\"content-type\": \"application/json\""),
        "a body one operation posts keeps it: {solo}"
    );
}

#[test]
fn a_union_variants_own_discriminant_enum_reaches_the_worked_example() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Clients, version: 1.0.0 }
paths:
  /clients:
    post:
      operationId: clients_create
      tags: [Clients]
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/MutableAuthClient" }
      responses: { '204': { description: Created } }
  /clients/two-legged:
    get:
      operationId: clients_two_legged
      tags: [Clients]
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema: { $ref: "#/components/schemas/TwoLegged" }
components:
  schemas:
    MutableAuthClient:
      oneOf:
        - $ref: "#/components/schemas/TwoLegged"
        - $ref: "#/components/schemas/ThreeLegged"
      discriminator:
        propertyName: type
        mapping:
          TWO_LEGGED: "#/components/schemas/TwoLegged"
          THREE_LEGGED: "#/components/schemas/ThreeLegged"
    TwoLegged:
      type: object
      required: [name, type, consumer_key]
      properties:
        name: { type: string }
        type: { type: string, enum: [TWO_LEGGED, THREE_LEGGED] }
        consumer_key: { type: string }
    ThreeLegged:
      type: object
      required: [name, type]
      properties:
        name: { type: string }
        type: { type: string, enum: [THREE_LEGGED] }
"##,
    );
    // `ThreeLegged` admits only its own tag, so `TwoLegged`'s worked value is
    // one alternative's alone and stays the example
    // (`a_union_member_two_alternatives_accept_gives_way_to_an_exclusive_one`
    // below takes the shared enum).
    // The docstring writer puts the tag back in its schema position …
    let client = &files["src/acme/clients/client.py"];
    assert!(
        client.contains(
            "name=\"name\",\n                type=TwoLeggedType.TWO_LEGGED,\n                consumer_key=\"consumer_key\","
        ),
        "{client}"
    );
    // … while the Markdown writers append it after every other argument.
    let reference = &files["reference.md"];
    assert!(
        reference
            .contains("consumer_key=\"consumer_key\",\n        type=TwoLeggedType.TWO_LEGGED,"),
        "{reference}"
    );
}

/// crozier#1089: where `TwoLegged`'s worked value (its tag and required
/// properties) is also accepted by the open `ThreeLegged`, whose `type` enum
/// admits both tags, the request matches two alternatives of the `oneOf`,
/// which rejects it; the example takes `ThreeLegged`, whose value only its own
/// alternative accepts (the `exclusive-union-example-member` departure).
#[test]
fn a_union_member_two_alternatives_accept_gives_way_to_an_exclusive_one() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Clients, version: 1.0.0 }
paths:
  /clients:
    post:
      operationId: clients_create
      tags: [Clients]
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/MutableAuthClient" }
      responses: { '204': { description: Created } }
components:
  schemas:
    MutableAuthClient:
      oneOf:
        - $ref: "#/components/schemas/TwoLegged"
        - $ref: "#/components/schemas/ThreeLegged"
      discriminator:
        propertyName: type
        mapping:
          TWO_LEGGED: "#/components/schemas/TwoLegged"
          THREE_LEGGED: "#/components/schemas/ThreeLegged"
    TwoLegged:
      type: object
      required: [name, type, consumer_key]
      properties:
        name: { type: string }
        type: { type: string, enum: [TWO_LEGGED, THREE_LEGGED] }
        consumer_key: { type: string }
    ThreeLegged:
      type: object
      required: [name, type]
      properties:
        name: { type: string }
        type: { type: string, enum: [TWO_LEGGED, THREE_LEGGED] }
"##,
    );
    for (file, call) in [
        (
            "src/acme/clients/client.py",
            "            request=MutableAuthClient_ThreeLegged(\n                name=\"name\",\n            ),",
        ),
        (
            "reference.md",
            "    request=MutableAuthClient_ThreeLegged(\n        name=\"name\",\n    ),",
        ),
    ] {
        let written = &files[file];
        assert!(written.contains(call), "{file}: {written}");
        assert!(!written.contains("MutableAuthClient_TwoLegged("), "{file}: {written}");
    }
}

/// The rules corpus rows 119-121 pinned, driven through the compiled generator.
#[test]
fn a_one_or_many_query_composition_is_the_array_it_offers() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Sorting, version: 1.0.0 }
paths:
  /entries:
    get:
      operationId: entries_list
      tags: [Entries]
      parameters:
        - name: sort
          in: query
          style: deepObject
          explode: true
          schema:
            oneOf:
              - { type: string }
              - { type: array, items: { type: string } }
        - name: fields
          in: query
          schema: { type: array, items: { type: string } }
      responses: { '204': { description: OK } }
"##,
    );
    let raw = &files["src/acme/entries/raw_client.py"];
    assert!(
        raw.contains("sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None"),
        "{raw}"
    );
    assert!(raw.contains("\"sort\": sort,"), "{raw}");
    assert!(
        !files
            .keys()
            .any(|name| name.ends_with("entries_list_request_sort.py")),
        "the composition coined a union alias: {:?}",
        files.keys().collect::<Vec<_>>()
    );
}

#[test]
fn an_open_object_that_composes_a_base_is_a_model_not_a_dict_alias() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Documents, version: 1.0.0 }
paths:
  /entries:
    get:
      operationId: entries_list
      tags: [Entries]
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Entry" }
components:
  schemas:
    DocumentMeta:
      type: object
      properties:
        document_id: { type: string }
    Entry:
      type: object
      description: A document.
      additionalProperties: true
      allOf:
        - $ref: "#/components/schemas/DocumentMeta"
"##,
    );
    let model = &files["src/acme/types/entry.py"];
    assert!(model.contains("class Entry(DocumentMeta):"), "{model}");
    assert!(!model.contains("Entry = DocumentMeta"), "{model}");
}

#[test]
fn a_urlencoded_body_keeps_its_model_and_documents_it_as_one_request() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Submissions, version: 1.0.0 }
paths:
  /submit:
    post:
      operationId: submit_podcast
      tags: [Submissions]
      requestBody:
        required: true
        content:
          application/x-www-form-urlencoded:
            schema: { $ref: "#/components/schemas/SubmitPodcastForm" }
      responses: { '204': { description: OK } }
components:
  schemas:
    SubmitPodcastForm:
      type: object
      required: [rss]
      properties:
        rss: { type: string }
        email: { type: string }
"##,
    );
    assert!(
        files.contains_key("src/acme/types/submit_podcast_form.py"),
        "the urlencoded body's model was pruned: {:?}",
        files.keys().collect::<Vec<_>>()
    );
    // The executable methods still flatten it …
    let raw = &files["src/acme/submissions/raw_client.py"];
    assert!(raw.contains("rss: str"), "{raw}");
    // … while the reference documents the model as one `request` parameter.
    let reference = &files["reference.md"];
    assert!(
        reference.contains("**request:** `SubmitPodcastForm`"),
        "{reference}"
    );
}

#[test]
fn an_alias_docstring_is_written_verbatim_while_a_field_docstring_escapes() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Transcripts, version: 1.0.0 }
paths:
  /transcripts:
    get:
      operationId: transcripts_list
      tags: [Transcripts]
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Holder" }
components:
  schemas:
    TranscriptField:
      type: string
      description: 'Plain text (with the newline character \n).'
    Holder:
      type: object
      properties:
        note:
          type: string
          description: 'Plain text (with the newline character \n).'
"##,
    );
    let alias = &files["src/acme/types/transcript_field.py"];
    assert!(alias.contains(r"the newline character \n)."), "{alias}");
    assert!(!alias.contains(r"\\n"), "{alias}");
    let model = &files["src/acme/types/holder.py"];
    assert!(model.contains(r"the newline character \\n)."), "{model}");
}

#[test]
fn a_parameterised_json_media_type_is_still_json() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Config, version: 1.0.0 }
paths:
  /config:
    get:
      operationId: config_read
      tags: [Config]
      responses:
        '200':
          description: OK
          content:
            application/json; charset=utf-8:
              schema: { $ref: "#/components/schemas/Config" }
components:
  schemas:
    Config:
      type: object
      properties:
        blocked: { type: boolean }
"##,
    );
    let raw = &files["src/acme/config/raw_client.py"];
    assert!(raw.contains("HttpResponse[Config]"), "{raw}");
    assert!(!raw.contains("HttpResponse[None]"), "{raw}");
}

#[test]
fn an_array_body_beside_another_input_takes_the_body_infix() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Rules, version: 1.0.0 }
paths:
  /rules:
    post:
      operationId: rules_create
      tags: [Rules]
      requestBody:
        content:
          application/json:
            schema:
              type: array
              items:
                type: object
                required: [name]
                properties:
                  name: { type: string }
      responses: { '204': { description: OK } }
  /rules/{id}:
    put:
      operationId: rules_replace
      tags: [Rules]
      parameters:
        - { name: id, in: path, required: true, schema: { type: string } }
      requestBody:
        content:
          application/json:
            schema:
              type: array
              items:
                type: object
                required: [name]
                properties:
                  name: { type: string }
      responses: { '204': { description: OK } }
"##,
    );
    assert!(
        files.contains_key("src/acme/rules/types/rules_create_request_item.py"),
        "{:?}",
        files.keys().collect::<Vec<_>>()
    );
    assert!(
        files.contains_key("src/acme/rules/types/rules_replace_request_body_item.py"),
        "{:?}",
        files.keys().collect::<Vec<_>>()
    );
}

#[test]
fn an_inline_bodys_schema_example_reaches_the_worked_example() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Rules, version: 1.0.0 }
paths:
  /rules/{id}:
    put:
      operationId: rules_replace
      tags: [Rules]
      parameters:
        - { name: id, in: path, required: true, schema: { type: string } }
      requestBody:
        content:
          application/json:
            schema:
              type: object
              required: [rules]
              example:
                rules:
                  - amap: { "Brand ID": "2000002" }
                    ident: 1
              properties:
                rules:
                  type: array
                  items:
                    type: object
                    required: [amap, ident]
                    properties:
                      amap:
                        type: object
                        additionalProperties: { type: string }
                      ident: { type: integer, example: 0 }
      responses: { '204': { description: OK } }
"##,
    );
    let client = &files["src/acme/rules/client.py"];
    assert!(
        client.contains(r#"amap={"Brand ID": "2000002"}"#),
        "{client}"
    );
    assert!(client.contains("ident=1,"), "{client}");
}

#[test]
fn a_yaml_timestamp_example_is_no_example_for_a_plain_string_field() {
    let spec = |from: &str| {
        format!(
            r##"openapi: 3.0.3
info: {{ title: Ranges, version: 1.0.0 }}
paths:
  /ranges/{{id}}:
    put:
      operationId: ranges_replace
      tags: [Ranges]
      parameters:
        - {{ name: id, in: path, required: true, schema: {{ type: string }} }}
      requestBody:
        content:
          application/json:
            schema:
              type: object
              required: [range]
              example:
                range: {{ from: {from}, label: "winter" }}
              properties:
                range:
                  type: object
                  required: [from, label]
                  properties:
                    from: {{ type: string }}
                    label: {{ type: string }}
      responses: {{ '204': {{ description: OK }} }}
"##
        )
    };
    // Unquoted, the timestamp is a date to a YAML reader (VTEX's `dateRange`), so
    // it is no string example …
    let unquoted = render(&spec("2022-01-23T19:00:00.000Z"));
    let client = &unquoted["src/acme/ranges/client.py"];
    assert!(client.contains(r#"from_="from","#), "{client}");
    // … while the plain string beside it still is.
    assert!(client.contains(r#"label="winter","#), "{client}");
    // Quoted, it is a string to every YAML reader: Zulip quotes
    // `"1909-04-05"` inside a flow mapping, and its golden keeps it.
    let quoted = render(&spec("\"2022-01-23T19:00:00.000Z\""));
    let client = &quoted["src/acme/ranges/client.py"];
    assert!(
        client.contains(r#"from_="2022-01-23T19:00:00.000Z","#),
        "{client}"
    );
}

#[test]
fn a_required_multipart_file_part_is_passed_unconditionally() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Upload, version: 1.0.0 }
paths:
  /archives:
    post:
      operationId: archives_create
      tags: [Archives]
      requestBody:
        content:
          multipart/form-data:
            schema:
              type: object
              required: [archive_file]
              properties:
                archive_file: { type: string, format: binary }
      responses:
        '204': { description: Created }
"#,
    );
    let raw = &files["src/acme/archives/raw_client.py"];
    assert!(
        raw.contains("files={\n                \"archive_file\": archive_file,"),
        "{raw}"
    );
    assert!(
        !raw.contains("if archive_file is not None else {}"),
        "{raw}"
    );
}

#[test]
fn multiple_api_keys_promote_each_declared_header() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Keys, version: 1.0.0 }
security:
  - Primary: []
    Secondary: []
    Transport: []
paths:
  /widgets:
    get:
      operationId: widgets_list
      tags: [Widgets]
      responses: { '204': { description: OK } }
components:
  securitySchemes:
    Primary: { type: apiKey, in: header, name: X-Primary-Key }
    Secondary: { type: apiKey, in: header, name: X-Secondary-Key }
    Transport: { type: apiKey, in: header, name: Content-Type }
"#,
    );
    let client = &files["src/acme/client.py"];
    assert!(client.contains("api_key: str"), "{client}");
    assert!(client.contains("secondary_key: str"), "{client}");
    assert!(client.contains("content_type: str"), "{client}");
    let wrapper = &files["src/acme/core/client_wrapper.py"];
    assert!(wrapper.contains("\"X-Primary-Key\""), "{wrapper}");
    assert!(wrapper.contains("\"X-Secondary-Key\""), "{wrapper}");
    assert!(wrapper.contains("\"Content-Type\""), "{wrapper}");
}

#[test]
fn worked_examples_construct_named_models_and_formatted_scalar_values() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Example Shapes, version: 1.0.0 }
paths:
  /events:
    post:
      operationId: events_create
      tags: [Events]
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/CreateEvent" }
      responses: { '204': { description: Created } }
components:
  schemas:
    Location:
      type: object
      required: [city, coordinates]
      properties:
        city: { type: string }
        coordinates:
          type: array
          items: { type: number }
    CreateEvent:
      type: object
      required: [location, starts_at, day, event_id]
      example:
        location: { city: Paris, coordinates: [48.8566, 2.3522] }
        starts_at: '2025-04-03T12:30:00Z'
        day: '2025-04-03'
        event_id: '123e4567-e89b-12d3-a456-426614174000'
      properties:
        location: { $ref: "#/components/schemas/Location" }
        starts_at: { type: string, format: date-time }
        day: { type: string, format: date }
        event_id: { type: string, format: uuid }
"##,
    );
    let client = &files["src/acme/events/client.py"];
    // The body schema's own `example` supplies every field, the object-typed one
    // included: corpus row 110's `GroupUserUpdate` declares a schema-level
    // example whose `accessRights` is an object, and its fern-python-sdk 5.41.3
    // golden renders that object's declared values rather than synthesized
    // placeholders.
    assert!(client.contains("location=Location("), "{client}");
    assert!(client.contains("city=\"Paris\""), "{client}");
    assert!(client.contains("coordinates=[48.8566, 2.3522]"), "{client}");
    assert!(
        client.contains("starts_at=datetime.datetime.fromisoformat("),
        "{client}"
    );
    assert!(
        client.contains("day=datetime.date.fromisoformat("),
        "{client}"
    );
    assert!(
        client.contains("event_id=\"123e4567-e89b-12d3-a456-426614174000\""),
        "{client}"
    );
    assert!(
        client.contains("from acme import AcmeApi, Location"),
        "{client}"
    );
}

#[test]
fn in_process_openapi_boundary_reports_each_input_failure() {
    fn error_for(path: PathBuf) -> String {
        crozier::openapi::load(&path).unwrap_err().to_string()
    }

    let dir = tempfile::tempdir().unwrap();
    let missing = error_for(dir.path().join("missing.yml"));
    assert!(missing.contains("could not read spec"), "{missing}");

    let unsupported = dir.path().join("api.txt");
    std::fs::write(&unsupported, "openapi: 3.0.3").unwrap();
    let unsupported_error = error_for(unsupported);
    assert!(
        unsupported_error.contains("unsupported spec extension"),
        "{unsupported_error}"
    );

    let malformed_yaml = dir.path().join("malformed.yml");
    std::fs::write(&malformed_yaml, "openapi: [\n").unwrap();
    let yaml_error = error_for(malformed_yaml);
    assert!(
        yaml_error.contains("could not parse OpenAPI document"),
        "{yaml_error}"
    );

    let malformed_json = dir.path().join("malformed.json");
    std::fs::write(&malformed_json, "{\"openapi\":").unwrap();
    let json_error = error_for(malformed_json);
    assert!(
        json_error.contains("could not parse OpenAPI document"),
        "{json_error}"
    );

    let old = dir.path().join("old.yaml");
    std::fs::write(&old, "openapi: 2.0\ninfo: { title: Old }\npaths: {}\n").unwrap();
    let version_error = error_for(old);
    assert!(
        version_error.contains("unsupported OpenAPI version `2.0`"),
        "{version_error}"
    );
}

#[test]
fn untagged_binary_and_sse_streams_emit_on_root_sync_and_async_clients() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Root Streams, version: 1.0.0 }
paths:
  /download/{id}:
    get:
      operationId: download
      parameters:
        - { name: id, in: path, required: true, description: File identifier., schema: { type: string } }
      responses:
        '200':
          description: Archive bytes.
          content:
            application/octet-stream:
              schema: { type: string, format: binary }
        '404':
          description: Missing.
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Problem" }
  /events:
    get:
      operationId: events
      responses:
        '200':
          description: Event stream.
          content:
            text/event-stream: {}
components:
  schemas:
    Problem:
      type: object
      properties: { message: { type: string } }
"##,
    );
    let raw = &files["src/acme/raw_client.py"];
    assert!(raw.contains("class RawAcmeApi:"), "{raw}");
    assert!(
        raw.contains("@contextlib.contextmanager\n    def download("),
        "{raw}"
    );
    assert!(
        raw.contains("@contextlib.asynccontextmanager\n    async def download("),
        "{raw}"
    );
    assert!(raw.contains("raise NotFoundError("), "{raw}");
    assert!(
        raw.contains("def events(") && raw.contains("typing.Iterator[typing.Any]"),
        "{raw}"
    );
    assert!(
        raw.contains("async def events(") && raw.contains("typing.AsyncIterator[typing.Any]"),
        "{raw}"
    );
    let client = &files["src/acme/client.py"];
    assert!(
        client.contains("def download(") && client.contains("with self._raw_client.download("),
        "{client}"
    );
    assert!(
        client.contains("async def download(")
            && client.contains("async with self._raw_client.download("),
        "{client}"
    );
    assert!(
        client.contains("def events(")
            && client
                .contains("with self._raw_client.events(request_options=request_options) as r:"),
        "{client}"
    );
    assert!(
        client.contains("async def events(")
            && client.contains(
                "async with self._raw_client.events(request_options=request_options) as r:"
            ),
        "{client}"
    );
    assert!(files["src/acme/__init__.py"].contains("AcmeApi"));
}

#[cfg(unix)]
fn with_fake_ruff(script: &str, run: impl FnOnce()) {
    use std::os::unix::fs::PermissionsExt;
    let dir = tempfile::tempdir().unwrap();
    let ruff = dir.path().join("ruff");
    std::fs::write(&ruff, script).unwrap();
    std::fs::set_permissions(&ruff, std::fs::Permissions::from_mode(0o755)).unwrap();
    let old = std::env::var_os("PATH");
    unsafe { std::env::set_var("PATH", dir.path()) };
    run();
    match old {
        Some(value) => unsafe { std::env::set_var("PATH", value) },
        None => unsafe { std::env::remove_var("PATH") },
    }
}

#[cfg(unix)]
#[test]
fn formatter_reports_missing_permission_and_non_utf8_process_failures() {
    let old = std::env::var_os("PATH");
    unsafe { std::env::set_var("PATH", "") };
    let missing = crozier::pyfmt::format_source("sdk.py", "x = 1\n", 120).unwrap_err();
    assert!(missing.to_string().contains("`ruff` was not found on PATH"));
    match old {
        Some(value) => unsafe { std::env::set_var("PATH", value) },
        None => unsafe { std::env::remove_var("PATH") },
    }

    let dir = tempfile::tempdir().unwrap();
    std::fs::create_dir(dir.path().join("ruff")).unwrap();
    let old = std::env::var_os("PATH");
    unsafe { std::env::set_var("PATH", dir.path()) };
    let denied = crozier::pyfmt::format_source("sdk.py", "x = 1\n", 120).unwrap_err();
    assert!(denied.to_string().contains("could not run `ruff`"));
    match old {
        Some(value) => unsafe { std::env::set_var("PATH", value) },
        None => unsafe { std::env::remove_var("PATH") },
    }

    with_fake_ruff(
        "#!/bin/sh\nwhile IFS= read -r line; do :; done\nprintf '\\377'\n",
        || {
            let invalid = crozier::pyfmt::format_source("sdk.py", "x = 1\n", 120).unwrap_err();
            assert!(invalid
                .to_string()
                .contains("ruff produced non-UTF-8 output"));
        },
    );

    with_fake_ruff(
        "#!/bin/sh\nexec 0<&-\ni=0\nwhile [ \"$i\" -lt 100000 ]; do i=$((i + 1)); done\n",
        || {
            let huge = "x".repeat(1024 * 1024);
            let broken = crozier::pyfmt::format_source("sdk.py", &huge, 120).unwrap_err();
            assert!(broken
                .to_string()
                .contains("could not write source to ruff"));
        },
    );
}

/// Server variables are documented and resolved together; at fern-python-sdk
/// 5.41.3 the resolved values fill the selected environment's URL template
/// (`_environment_url_templates`), as the `volview-backend-contract` 5.41.3
/// golden shows.
#[test]
fn server_variable_defaults_expand_into_environment_urls() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Variable Servers, version: 1.0.0 }
servers:
  - url: https://{region}.example.com/{version}
    description: Regional API
    variables:
      region: { default: us-east }
      version: { default: v2 }
  - url: /
paths:
  /health:
    get:
      operationId: health_get
      responses: { '204': { description: Healthy } }
"#,
    );
    let environment = &files["src/acme/environment.py"];
    assert!(
        environment.contains("DEFAULT = \"https://us-east.example.com/v2\""),
        "{environment}"
    );
    let client = &files["src/acme/client.py"];
    assert!(client.contains("AcmeApiEnvironment.DEFAULT"), "{client}");
    assert!(
        client.contains("def _get_base_url(*, base_url: typing.Optional[str] = None, environment:"),
        "{client}"
    );
    assert!(
        client.contains("region : typing.Optional[str]\n        Server URL variable for 'region'. Defaults to 'us-east'.")
            && client.contains("version : typing.Optional[str]\n        Server URL variable for 'version'. Defaults to 'v2'.")
            && client.contains("if region is not None or version is not None:")
            && client.contains("_region = region if region is not None else \"us-east\"")
            && client.contains("_version = version if version is not None else \"v2\"")
            && client.contains("AcmeApiEnvironment.DEFAULT: \"https://{region}.example.com/{version}\",")
            && client.contains("base_url = _url_template.format(region=_region, version=_version)"),
        "all server variables should be documented and resolved together: {client}"
    );
}

/// The `title` on `Message` is load bearing, for the reason
/// `anonymous_request_metadata_and_schema_examples_drive_fern_shapes` records: a
/// flattened body over an untitled surviving schema loses its explicit
/// `content-type`, which SFTPGo's, Audiobookshelf's and LORIS's goldens each
/// measure. A titled one keeps it whatever else holds: measured at Fern CLI
/// 5.67.1 with `fernapi/fern-python-sdk` 5.20.0 on this document (not re-measured
/// at the certified pair), the unauthenticated echo whose request and response
/// share `Message`, the Bearer-secured one, and both Basic-auth bodies, described
/// or not, all send it.
#[test]
fn titled_bodies_keep_the_content_type_whatever_their_auth_or_response() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Echo, version: 1.0.0 }
paths:
  /public:
    post:
      operationId: public_echo
      tags: [Public]
      security: []
      requestBody:
        content:
          application/json:
            schema: { $ref: "#/components/schemas/Message" }
      responses:
        '200':
          description: Echo
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Message" }
  /private:
    post:
      operationId: private_echo
      tags: [Private]
      security: [ { Bearer: [] } ]
      requestBody:
        content:
          application/json:
            schema: { $ref: "#/components/schemas/Message" }
      responses:
        '200':
          description: Echo
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Message" }
  /basic:
    post:
      operationId: basic_create
      tags: [Basic]
      security: [ { Basic: [] } ]
      requestBody:
        content:
          application/json:
            schema: { $ref: "#/components/schemas/Message" }
      responses: { '204': { description: Created } }
  /basic-described:
    post:
      operationId: basic_described_create
      tags: [BasicDescribed]
      security: [ { Basic: [] } ]
      requestBody:
        description: A documented request.
        content:
          application/json:
            schema: { $ref: "#/components/schemas/Message" }
      responses: { '204': { description: Created } }
components:
  securitySchemes:
    Bearer: { type: http, scheme: bearer }
    Basic: { type: http, scheme: basic }
  schemas:
    Message:
      type: object
      title: Message
      description: An echo message.
      properties: { text: { type: string } }
"##,
    );
    let public = &files["src/acme/public/raw_client.py"];
    assert!(public.contains("json={"), "{public}");
    assert!(
        public.contains("\"content-type\": \"application/json\""),
        "a titled same-ref public echo keeps the header: {public}"
    );
    let private = &files["src/acme/private/raw_client.py"];
    assert!(private.contains("json={"), "{private}");
    assert!(
        private.contains("\"content-type\": \"application/json\""),
        "secured same-ref echo retains the header: {private}"
    );
    assert!(files["src/acme/client.py"]
        .contains("token: typing.Optional[typing.Union[str, typing.Callable[[], str]]]"));
    let basic = &files["src/acme/basic/raw_client.py"];
    assert!(
        basic.contains("\"content-type\": \"application/json\""),
        "an undescribed Basic-auth body over a titled schema keeps the header: {basic}"
    );
    let basic_described = &files["src/acme/basic_described/raw_client.py"];
    assert!(
        basic_described.contains("\"content-type\": \"application/json\""),
        "documented Basic-auth JSON bodies retain the header: {basic_described}"
    );
}

#[test]
fn in_process_cli_schema_and_init_write_failure_are_actionable() {
    crozier::cli::run_from(["crozier", "schema"]).expect("schema command succeeds in process");

    let dir = tempfile::tempdir().unwrap();
    let output_is_directory = dir.path().join("config-dir");
    std::fs::create_dir(&output_is_directory).unwrap();
    let error = crozier::cli::run_from([
        "crozier",
        "init",
        "--output",
        output_is_directory.to_str().unwrap(),
        "--force",
    ])
    .unwrap_err();
    assert!(error.contains("could not write"), "{error}");
    assert!(error.contains("config-dir"), "{error}");
}

#[test]
fn additional_api_key_headers_filter_primary_invalid_and_transport_schemes() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Header Filters, version: 1.0.0 }
security:
  - Primary: []
    Secondary: []
components:
  securitySchemes:
    Primary: { type: apiKey, in: header, name: X-Primary }
    QueryKey: { type: apiKey, in: query, name: query_key }
    UserAgent: { type: apiKey, in: header, name: User-Agent }
    Secondary: { type: apiKey, in: header, name: X-Secondary-Key }
paths:
  /items:
    get:
      operationId: getItems
      security: [{ Primary: [], Secondary: [] }]
      responses:
        '204': { description: Empty }
"#,
    );
    let client = &files["src/acme/client.py"];
    assert!(
        client.contains("api_key: str"),
        "the first header api key remains the primary credential: {client}"
    );
    assert!(
        client.contains("secondary_key: str"),
        "a valid later header api key is promoted: {client}"
    );
    for excluded in ["query_key:", "user_agent:", "primary:"] {
        assert!(
            !client.contains(excluded),
            "filtered api-key scheme {excluded} leaked into the constructor: {client}"
        );
    }
    assert!(
        client.contains("secondary_key=secondary_key"),
        "the promoted header is forwarded to the raw client: {client}"
    );
}

#[test]
fn nullable_union_and_closed_object_cover_type_fallback_branches() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Alias Fallbacks, version: 1.0.0 }
components:
  schemas:
    MaybeScalar:
      nullable: true
      anyOf:
        - { type: string }
        - { type: integer }
    ClosedMap:
      type: object
      additionalProperties: false
"#,
    );
    let maybe = &files["src/acme/types/maybe_scalar.py"];
    // Fern keeps a nullable union of plain scalars bare, as the
    // `pharmacy-nullable-scalar-unions` golden measures; the nullability lands
    // on the fields that reference it instead.
    assert!(
        maybe.contains("MaybeScalar = typing.Union[str, int]"),
        "a nullable union of plain scalars stays a bare union: {maybe}"
    );
    let closed = &files["src/acme/types/closed_map.py"];
    assert!(
        closed.contains("ClosedMap = typing.Dict[str, typing.Any]"),
        "Fern's measured closed-empty-object fallback stays a mapping: {closed}"
    );
}

#[test]
fn unknown_alias_variants_collapse_to_any() {
    let files = render(
        r#"openapi: 3.1.0
info: { title: Unknown Aliases, version: 1.0.0 }
components:
  schemas:
    NullOnly:
      type: ['null']
    NullableUnknown:
      nullable: true
"#,
    );
    // A component declaring only `nullable: true` keeps that nullability: the
    // certified pair writes `typing.Optional[typing.Any]` (ticket #826, measured
    // in docs/fern-measurements/union-inheritance/nullable-typeless-component/).
    for (name, alias) in [
        ("null_only", "NullOnly = typing.Any"),
        (
            "nullable_unknown",
            "NullableUnknown = typing.Optional[typing.Any]",
        ),
    ] {
        let path = format!("src/acme/types/{name}.py");
        let module = &files[&path];
        assert!(
            module.contains(alias),
            "{name} must use Fern's unknown fallback: {module}"
        );
    }
}

#[test]
fn response_modes_cover_head_text_bodyless_and_default_fallbacks() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Response Modes, version: 1.0.0 }
paths:
  /headers:
    head:
      summary: Inspect headers
      tags: [Probes]
      responses: { '200': { description: Headers } }
  /text:
    get:
      operationId: probes_getText
      tags: [Probes]
      responses:
        '200':
          description: Plain text
          content: { text/plain: { schema: { type: string } } }
  /maybe:
    post:
      operationId: probes_maybe
      tags: [Probes]
      responses:
        '200':
          description: Value
          content: { application/json: { schema: { type: string } } }
        '204': { description: Empty }
  /fallback:
    post:
      operationId: probes_fallback
      tags: [Probes]
      responses:
        default:
          description: JWT fallback
          content: { application/jwt: { schema: { type: string } } }
"##,
    );
    let raw = &files["src/acme/probes/raw_client.py"];
    let client = &files["src/acme/probes/client.py"];
    assert!(raw.contains("def inspect_headers("), "{raw}");
    assert!(client.contains(") -> typing.Dict[str, str]:"), "{client}");
    assert!(client.contains("return _response.headers"), "{client}");
    assert!(raw.contains("data=_response.text"), "{raw}");
    assert!(
        raw.contains("if _response is None or not _response.text.strip():"),
        "{raw}"
    );
    assert!(raw.contains("typing.Optional[str]"), "{raw}");
    assert!(raw.contains("def fallback("), "{raw}");
}

/// An operation-level union whose members are themselves compositions, in the
/// shape of the Vonage Messages API's `sendMessage` (corpus row 193). A member
/// that is a `oneOf` of several is a named union of its own; a member that is a
/// `oneOf` of one is that one member; an `allOf` member that redeclares a
/// property of a composed `$ref` base flattens that base — its own base becomes a
/// parent, its fields follow the member's own — while a base nothing redeclares
/// stays a parent. The untitled, undiscriminated body leaves its content type to
/// httpx; an inline union error body is the `{Class}Body` type; and a subtype
/// that redeclares a described base property without a description keeps the
/// base's on the enum it hoists.
#[test]
fn nested_inline_union_members_hoist_as_fern_names_them() {
    let files = render(
        r##"openapi: 3.0.0
info: { title: Messages, version: 1.0.0 }
paths:
  /:
    post:
      operationId: sendMessage
      requestBody:
        description: Send a message.
        required: true
        content:
          application/json:
            schema:
              oneOf:
                - title: SMS
                  oneOf:
                    - allOf:
                        - $ref: '#/components/schemas/Text'
                        - properties: { text: { description: Up to 1000 characters. } }
                        - $ref: '#/components/schemas/ChannelOptionsSms'
                - title: MMS
                  oneOf:
                    - allOf:
                        - $ref: '#/components/schemas/Text'
                        - properties: { text: { description: A caption. } }
                    - allOf:
                        - $ref: '#/components/schemas/ChannelOptionsSms'
                        - properties: { url: { type: string } }
      responses:
        '202': { description: Accepted }
        '401':
          description: Unauthorized
          content:
            application/json:
              schema:
                oneOf:
                  - $ref: '#/components/schemas/MissingCredentials'
                  - $ref: '#/components/schemas/InvalidApplication'
  /status:
    get:
      operationId: getStatus
      responses:
        '200':
          description: Status
          content: { application/json: { schema: { $ref: '#/components/schemas/StatusViber' } } }
components:
  schemas:
    BaseMessageType:
      type: object
      properties: { to: { type: string } }
    Text:
      allOf:
        - $ref: '#/components/schemas/BaseMessageType'
        - properties:
            message_type: { type: string, enum: [text], description: Always text. }
            text: { type: string }
          required: [text]
    ChannelOptionsSms:
      type: object
      properties: { channel: { type: string, enum: [sms] } }
    MissingCredentials:
      type: object
      properties: { type: { type: string, enum: [missing] }, title: { type: string } }
    InvalidApplication:
      type: object
      properties: { type: { type: string, enum: [invalid] }, title: { type: string } }
    StatusBase:
      type: object
      properties:
        status: { type: string, enum: [submitted, delivered], description: The status of the message. }
    StatusViber:
      allOf:
        - $ref: '#/components/schemas/StatusBase'
        - properties: { status: { type: string, enum: [submitted, read] } }
"##,
    );
    let types = |name: &str| {
        files
            .get(&format!("src/acme/types/{name}.py"))
            .unwrap_or_else(|| panic!("no {name}.py among {:?}", files.keys()))
    };
    let body = types("send_message_request");
    assert!(
        body.contains("typing.Union[SendMessageRequestZero, SendMessageRequestOne]"),
        "{body}"
    );
    let sms = types("send_message_request_zero");
    assert!(
        sms.contains("class SendMessageRequestZero(ChannelOptionsSms, BaseMessageType):"),
        "{sms}"
    );
    let text = sms.find("    text: ").expect("the member's own field");
    let message_type = sms
        .find("    message_type: ")
        .expect("the flattened base's field");
    assert!(text < message_type, "{sms}");
    assert!(sms.contains("typing.Optional[TextMessageType]"), "{sms}");
    let mms = types("send_message_request_one");
    assert!(mms.contains("SendMessageRequestOneZero"), "{mms}");
    assert!(mms.contains("SendMessageRequestOneOne"), "{mms}");
    let raw = &files["src/acme/raw_client.py"];
    let send = &raw[raw.find("def send_message(").unwrap()..];
    let send = &send[..send.find("\n    def ").unwrap_or(send.len())];
    assert!(!send.contains("\"content-type\""), "{send}");
    assert!(types("unauthorized_error_body").contains("UnauthorizedErrorBody"));
    assert!(
        files["src/acme/errors/unauthorized_error.py"].contains("body: UnauthorizedErrorBody"),
        "{}",
        files["src/acme/errors/unauthorized_error.py"]
    );
    assert!(types("status_viber_status").contains("The status of the message."));
}

/// An unknown body is optional only beside a *separate* empty status. ZipTax's
/// `merchantCertDelete` (`200` and `204`, both `schema: {}`) returns
/// `typing.Optional[typing.Any]`; a lone `204` declaring `schema: {}` (Letta) and
/// a `200` declaring no schema (Microcks) stay `typing.Any`; and a `2XX` range key
/// types nothing, so OpenLink OSDB's example-only `2XX` beside a `default`
/// `ErrorModel` returns that model, not an optional one.
#[test]
fn an_unknown_body_is_optional_only_beside_a_separate_empty_status() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Empty Statuses, version: 1.0.0 }
paths:
  /beside:
    post:
      operationId: probes_beside
      tags: [Probes]
      responses:
        '200': { description: Relayed, content: { application/json: { schema: {} } } }
        '204': { description: Deleted, content: { application/json: { schema: {} } } }
  /alone:
    delete:
      operationId: probes_alone
      tags: [Probes]
      responses:
        '204': { description: Deleted, content: { application/json: { schema: {} } } }
  /schemaless:
    get:
      operationId: probes_schemaless
      tags: [Probes]
      responses:
        '200': { description: Config, content: { application/json: {} } }
  /ranged:
    post:
      operationId: probes_ranged
      tags: [Probes]
      responses:
        2XX: { description: Varies, content: { '*/*': { example: { any: thing } } } }
        default:
          description: Error
          content: { application/json: { schema: { $ref: '#/components/schemas/Problem' } } }
components:
  schemas:
    Problem:
      type: object
      properties: { message: { type: string } }
"##,
    );
    let client = &files["src/acme/probes/client.py"];
    let signature = |method: &str| {
        let start = client
            .find(&format!("def {method}("))
            .unwrap_or_else(|| panic!("{client}"));
        let rest = &client[start..];
        rest[..rest.find(":\n").expect("signature ends")].to_string()
    };
    assert!(
        signature("beside").ends_with("-> typing.Optional[typing.Any]"),
        "{client}"
    );
    assert!(signature("alone").ends_with("-> typing.Any"), "{client}");
    assert!(
        signature("schemaless").ends_with("-> typing.Any"),
        "{client}"
    );
    assert!(signature("ranged").ends_with("-> Problem"), "{client}");
}

#[test]
fn off_string_parameter_examples_are_discarded_and_serialization_styles_survive() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Parameter Examples, version: 1.0.0 }
paths:
  /search/{ids}:
    get:
      operationId: search_run
      tags: [Search]
      parameters:
        - { name: ids, in: path, required: true, schema: { type: array, items: { type: string } } }
        - name: page
          in: query
          required: true
          example: 0
          schema: { type: integer, minimum: 0 }
        - name: ratio
          in: query
          required: true
          examples: { common: { value: 2 } }
          schema: { type: number }
        - name: filters
          in: query
          style: deepObject
          explode: true
          schema: { type: object, additionalProperties: true }
        - name: labels
          in: query
          style: spaceDelimited
          explode: false
          schema: { type: array, items: { type: string } }
        - name: term
          in: query
          explode: false
          schema: { type: string }
        - name: X-Limit
          in: header
          required: true
          example: 7
          schema: { type: integer }
      responses: { '204': { description: Done } }
  /search/health:
    get:
      operationId: search_health
      tags: [Search]
      responses: { '204': { description: Done } }
"##,
    );
    // The second operation keeps `X-Limit` a method argument rather than a
    // promoted client field.
    let raw = &files["src/acme/search/raw_client.py"];
    let client = &files["src/acme/search/client.py"];
    assert!(raw.contains("page: int"), "{raw}");
    assert!(raw.contains("ratio: float"), "{raw}");
    assert!(
        raw.contains("filters: typing.Optional[typing.Dict"),
        "{raw}"
    );
    assert!(raw.contains("\"filters\": filters"), "{raw}");
    assert!(raw.contains("\"labels\": labels"), "{raw}");
    assert!(raw.contains("\"term\": term"), "{raw}");
    assert!(
        !raw.contains("join(map(str, labels))") && !raw.contains("join(map(str, term))"),
        "only form-style arrays use comma serialization: {raw}"
    );
    assert!(client.contains("ids=\"ids\""), "{client}");
    // Every example here is declared on the *parameter* rather than its schema, and
    // no parameter is `type: string` — Fern 5.20.0 discarded a parameter-level
    // example in that case and synthesized the required argument instead, identically
    // for query, header and path parameters (probed directly against the generator,
    // not re-measured at the certified pair). A schema-level example on the same
    // parameter is used verbatim, whatever its type.
    assert!(client.contains("page=1"), "{client}");
    assert!(client.contains("ratio=1.1"), "{client}");
    assert!(client.contains("limit=1"), "{client}");
}

#[test]
fn unsupported_query_styles_are_discarded_before_standard_serialization() {
    let spec = |style: &str| {
        format!(
            r#"openapi: 3.0.3
info: {{ title: Query Style, version: 1.0.0 }}
paths:
  /search:
    get:
      operationId: search_run
      tags: [Search]
      parameters:
        - name: value
          in: query
          {style}
          schema: {{ type: object, additionalProperties: true }}
      responses: {{ '204': {{ description: Done }} }}
"#
        )
    };
    let unstyled = render(&spec(""));
    let deep_object = render(&spec("style: deepObject\n          explode: true"));
    let space_delimited = render(&spec("style: spaceDelimited"));
    let path = "src/acme/search/raw_client.py";
    // An unsupported style is discarded to Fern's deepObject encoding; the
    // default `form` style adds only the `object-query-parameter-form-style`
    // departure's entry and import to that.
    assert_eq!(space_delimited[path], deep_object[path]);
    let departed = deep_object[path]
        .replace(
            "from ..core.parse_error import ParsingError\n",
            "from ..core.parse_error import ParsingError\nfrom ..core.query_encoder import form_object_query\n",
        )
        .replace(
            "                \"value\": value,\n",
            "                \"value\": value,\n                **form_object_query(\"value\", value),\n",
        );
    assert_eq!(unstyled[path], departed);
    assert!(unstyled[path].contains("value: typing.Optional[typing.Dict"));
    assert!(unstyled[path].contains("params={\n                \"value\": value,"));
}

#[test]
fn integer_formats_drive_distinct_synthesized_examples() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Integer Formats, version: 1.0.0 }
paths:
  /numbers:
    get:
      operationId: numbers_get
      tags: [Numbers]
      parameters:
        - { name: regular, in: query, required: true, schema: { type: integer } }
        - { name: unsigned, in: query, required: true, schema: { type: integer, format: uint32 } }
        - { name: long_value, in: query, required: true, schema: { type: integer, format: int64 } }
      responses: { '204': { description: Done } }
"#,
    );
    let client = &files["src/acme/numbers/client.py"];
    assert!(client.contains("regular=1"), "{client}");
    assert!(client.contains("unsigned=1"), "{client}");
    assert!(client.contains("long_value=1000000"), "{client}");
}

/// The `title` on `Echo` is load bearing. A body whose referenced schema survives
/// in the public type layer and declares no `title` loses its explicit
/// `content-type` — SFTPGo's `Admin`, Audiobookshelf's `Podcast` and LORIS's
/// `QueryObject` all measure that in their goldens — so an untitled echo would
/// drop the header before the authenticated-echo carve-out this test pins could
/// reach it. A titled one is the shape that carve-out still governs.
#[test]
fn anonymous_request_metadata_and_schema_examples_drive_fern_shapes() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Request Ownership, version: 1.0.0 }
components:
  securitySchemes:
    Bearer: { type: http, scheme: bearer }
  schemas:
    Configuration:
      example: { user: charles }
    SchemaDocument:
      type: object
      description: Describes arbitrary fields.
      example: { user: { type: string } }
    SharedRequest:
      type: object
      properties:
        configuration: { $ref: '#/components/schemas/Configuration' }
        workspaceId: { type: string }
      required: [configuration, workspaceId]
    Echo:
      type: object
      title: Echo
      properties: { text: { type: string } }
paths:
  /one:
    post:
      operationId: jobs_one
      tags: [Jobs]
      requestBody:
        content: { application/json: { schema: { $ref: '#/components/schemas/SharedRequest' } } }
      responses: { '204': { description: Done } }
  /two:
    post:
      operationId: jobs_two
      tags: [Jobs]
      requestBody:
        content: { application/json: { schema: { $ref: '#/components/schemas/SharedRequest' } } }
      responses: { '204': { description: Done } }
  /private-echo:
    post:
      operationId: jobs_privateEcho
      tags: [Jobs]
      security: [ { Bearer: [] } ]
      requestBody:
        content: { application/json: { schema: { $ref: '#/components/schemas/Echo' } } }
      responses:
        '200':
          description: Echo
          content: { application/json: { schema: { $ref: '#/components/schemas/Echo' } } }
"##,
    );
    let raw = &files["src/acme/jobs/raw_client.py"];
    let client = &files["src/acme/jobs/client.py"];
    assert!(files["src/acme/types/schema_document.py"].contains("typing.Dict[str, typing.Any]"));
    assert!(
        client.contains("configuration={\"user\": \"charles\"}"),
        "{client}"
    );
    assert_eq!(
        raw.matches("\"content-type\": \"application/json\"")
            .count(),
        2,
        "{raw}"
    );
    let private = raw
        .split("def privateecho(")
        .nth(1)
        .expect("private method");
    assert!(
        private.contains("\"content-type\": \"application/json\""),
        "{private}"
    );
}

#[test]
fn reusable_request_examples_and_date_queries_keep_fern_semantics() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Museum, version: 1.0.0 }
paths:
  /events:
    get:
      operationId: events_list
      tags: [Events]
      parameters:
        - name: startDate
          in: query
          schema: { type: string, format: date, example: '2024-02-03' }
        - name: page
          in: query
          schema: { type: integer, example: 2 }
        - name: limit
          in: query
          schema: { type: integer, example: 15 }
        - name: updatedAfter
          in: query
          schema: { type: string, format: date-time }
      responses: { '204': { description: Found } }
    post:
      operationId: events_create
      tags: [Events]
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: '#/components/schemas/CreateEvent' }
            examples:
              primary: { $ref: '#/components/examples/PrimaryEvent' }
              alternate: { $ref: '#/components/examples/AlternateEvent' }
      responses: { '204': { description: Created } }
components:
  schemas:
    Date: { type: string, format: date }
    Dates: { type: array, items: { $ref: '#/components/schemas/Date' } }
    Price: { type: number, format: float }
    BaseEvent:
      type: object
      required: [dates, price]
      properties:
        dates: { $ref: '#/components/schemas/Dates' }
        price: { $ref: '#/components/schemas/Price' }
    CreateEvent:
      allOf:
        - { $ref: '#/components/schemas/BaseEvent' }
        - type: object
          properties:
            note: { type: string }
            code: { type: string }
  examples:
    PrimaryEvent:
      value:
        dates: ['2024-02-03', '2024-02-03', '2024-02-04']
        price: 0
        note: Primary
    AlternateEvent:
      value:
        dates: ['2024-03-05']
        price: 15
        code: ALT-1
        note: Alternate
"##,
    );

    let client = &files["src/acme/events/client.py"];
    let raw = &files["src/acme/events/raw_client.py"];
    let reference = &files["reference.md"];
    // Each sync/async example has one query date and two repeated body dates.
    assert_eq!(client.matches("\"2024-02-03\"").count(), 6, "{client}");
    assert!(
        client.contains("price=0.0") && client.contains("note=\"Primary\""),
        "{client}"
    );
    assert!(
        client.contains("start_date=datetime.date.fromisoformat(")
            && client.contains("page=2")
            && client.contains("limit=15"),
        "{client}"
    );
    assert!(
        raw.contains("\"startDate\": str(start_date) if start_date is not None else None,")
            && raw.contains(
                "\"updatedAfter\": serialize_datetime(updated_after) if updated_after is not None else None,"
            )
            && raw.matches("\"content-type\": \"application/json\"").count() == 2,
        "{raw}"
    );
    assert!(
        reference.contains("price=0") && reference.contains("note=\"Primary\""),
        "{reference}"
    );
    assert!(!reference.contains("code=\"ALT-1\""), "{reference}");
}

#[test]
fn single_use_request_components_move_their_synthetic_type_graph_to_the_tag() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Request Graph, version: 1.0.0 }
paths:
  /imports:
    post:
      operationId: imports_create
      tags: [Imports]
      requestBody:
        required: true
        content: { application/json: { schema: { $ref: '#/components/schemas/ImportRequest' } } }
      responses: { '204': { description: Imported } }
components:
  schemas:
    ImportRequest:
      type: object
      required: [settings, choice, modes]
      properties:
        settings:
          type: object
          required: [credentials]
          properties:
            credentials:
              type: object
              required: [token]
              properties: { token: { type: string } }
        choice:
          oneOf:
            - type: object
              required: [name]
              properties: { name: { type: string } }
            - type: object
              required: [count]
              properties: { count: { type: integer } }
        modes:
          type: array
          items: { type: string, enum: [fast, safe] }
"##,
    );
    let type_paths: Vec<&str> = files
        .keys()
        .map(String::as_str)
        .filter(|path| path.starts_with("src/acme/imports/types/"))
        .collect();
    assert!(type_paths.len() >= 4, "{type_paths:#?}");
    assert!(!files.contains_key("src/acme/types/import_request.py"));
    let raw = &files["src/acme/imports/raw_client.py"];
    assert!(raw.contains("settings: ImportRequestSettings"), "{raw}");
    assert!(raw.contains("choice: ImportRequestChoice"), "{raw}");
    assert!(
        raw.contains("modes: typing.Sequence[ImportRequestModesItem]"),
        "{raw}"
    );
}

#[test]
fn no_argument_binary_download_omits_method_examples_but_stays_in_reference() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Binary Probe, version: 1.0.0 }
paths:
  /archive:
    get:
      operationId: archives_download
      tags: [Archives]
      responses:
        '200':
          description: Zip archive
          content: { application/zip: { schema: { type: string, format: binary } } }
"##,
    );
    let raw = &files["src/acme/archives/raw_client.py"];
    let client = &files["src/acme/archives/client.py"];
    assert!(
        raw.contains("typing.Iterator[HttpResponse[typing.Iterator[bytes]]]"),
        "{raw}"
    );
    assert!(!raw.contains("parse_obj_as"), "{raw}");
    assert!(!client.contains("Examples\n"), "{client}");
    let reference = &files["reference.md"];
    assert!(reference.contains("## Archives"), "{reference}");
    assert!(reference.contains("download</a>()"), "{reference}");
    assert!(
        reference.contains("client.archives.download()"),
        "{reference}"
    );
}

#[test]
fn indexed_allof_and_recursive_composition_emit_models_with_forward_refs() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Indexed Composition, version: 1.0.0 }
components:
  schemas:
    Base:
      type: object
      required: [id]
      properties: { id: { type: string } }
    Combined:
      allOf:
        '3':
          type: object
          required: [count]
          properties: { count: { type: integer, format: uint32 } }
        '1': { $ref: '#/components/schemas/Base' }
    Recursive:
      allOf:
        - type: object
          properties:
            next: { $ref: '#/components/schemas/Recursive' }
paths:
  /combined:
    get:
      operationId: models_combined
      tags: [Models]
      responses:
        '200':
          description: Combined
          content: { application/json: { schema: { $ref: '#/components/schemas/Combined' } } }
  /recursive:
    get:
      operationId: models_recursive
      tags: [Models]
      responses:
        '200':
          description: Recursive
          content: { application/json: { schema: { $ref: '#/components/schemas/Recursive' } } }
"##,
    );
    let combined = &files["src/acme/types/combined.py"];
    let recursive = &files["src/acme/types/recursive.py"];
    assert!(combined.contains("class Combined(Base):"), "{combined}");
    assert!(combined.contains("count: int"), "{combined}");
    assert!(
        recursive.contains("from __future__ import annotations"),
        "{recursive}"
    );
    assert!(
        recursive.contains("next: typing.Optional[\"Recursive\"]"),
        "{recursive}"
    );
}

#[test]
fn inline_oneof_and_anyof_request_bodies_emit_tag_union_inputs() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Inline Request Unions, version: 1.0.0 }
paths:
  /one:
    post:
      operationId: unions_one
      tags: [Unions]
      requestBody:
        content:
          application/json:
            schema:
              oneOf:
                - { type: string }
                - { type: integer, format: int64 }
      responses: { '204': { description: Done } }
  /any/{id}:
    post:
      operationId: unions_any
      tags: [Unions]
      parameters:
        - { name: id, in: path, required: true, schema: { type: string } }
      requestBody:
        content:
          application/json:
            schema:
              anyOf:
                - { type: boolean }
                - { type: object, additionalProperties: true }
      responses: { '204': { description: Done } }
"##,
    );
    let raw = &files["src/acme/unions/raw_client.py"];
    let one = &files["src/acme/unions/types/unions_one_request.py"];
    let any = &files["src/acme/unions/types/unions_any_request_body.py"];
    assert!(one.contains("typing.Union[str, int]"), "{one}");
    assert!(any.contains("typing.Union[bool, typing.Dict"), "{any}");
    assert!(raw.contains("request: UnionsOneRequest"), "{raw}");
    assert!(raw.contains("request: UnionsAnyRequestBody"), "{raw}");
    assert!(
        raw.contains("object_=request, annotation=UnionsOneRequest"),
        "{raw}"
    );
}

#[test]
fn keyword_methods_jwt_and_wildcard_media_generate_valid_python() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Media Keywords, version: 1.0.0 }
paths:
  /tokens:
    post:
      operationId: del
      tags: [Tokens]
      requestBody:
        content: { application/jwt: { schema: { type: string } } }
      responses:
        '200':
          description: JWT
          content: { application/jwt: { schema: { type: string } } }
        '400':
          description: Invalid JWT
          content: { application/jwt: { schema: { type: string } } }
  /wild:
    post:
      operationId: tokens_wild
      tags: [Tokens]
      requestBody:
        content:
          '*/*': { schema: { type: object, additionalProperties: true } }
      responses:
        '200':
          description: Wildcard
          content: { '*/*': { schema: { type: integer, format: uint32 } } }
"##,
    );
    let raw = &files["src/acme/tokens/raw_client.py"];
    let client = &files["src/acme/tokens/client.py"];
    assert!(raw.contains("def del_("), "{raw}");
    assert!(client.contains("def del_("), "{client}");
    let del_method = raw.split("def del_(").nth(1).expect("del_ raw method");
    assert!(
        del_method.contains("self, *, request_options")
            && del_method.contains(") -> HttpResponse[None]:"),
        "{del_method}"
    );
    assert!(
        del_method.contains("if _response.status_code == 400:")
            && del_method.contains("raise BadRequestError(")
            && del_method.contains("type_=str,"),
        "{del_method}"
    );
    let wild_method = raw.split("def wild(").nth(1).expect("wild raw method");
    assert!(
        wild_method.contains("request: typing.Dict[str, typing.Any]"),
        "{wild_method}"
    );
    assert!(wild_method.contains("json=request"), "{wild_method}");
    assert!(
        !wild_method.contains("\"content-type\": \"*/*\""),
        "{wild_method}"
    );
    assert!(
        wild_method.contains(") -> HttpResponse[int]:") && wild_method.contains("type_=int,"),
        "{wild_method}"
    );
}

#[test]
fn ndjson_request_bodies_use_the_json_compatible_request_path() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: NDJSON, version: 1.0.0 }
paths:
  /bulk:
    post:
      operationId: records_create_bulk
      tags: [Records]
      requestBody:
        content:
          application/ndjson:
            schema:
              $ref: '#/components/schemas/Record'
      responses: { '204': { description: Done } }
  /vendor:
    post:
      operationId: records_create_vendor
      tags: [Records]
      requestBody:
        content:
          application/vnd.acme+json:
            schema:
              type: object
              properties:
                name: { type: string }
      responses: { '204': { description: Done } }
components:
  schemas:
    Record:
      type: object
      properties:
        name: { type: string }
"#,
    );
    let raw = &files["src/acme/records/raw_client.py"];
    assert!(raw.contains("name: typing.Optional[str] = OMIT"), "{raw}");
    assert!(
        raw.contains("json={\n                \"name\": name,"),
        "{raw}"
    );
    assert!(
        raw.contains("\"content-type\": \"application/ndjson\""),
        "{raw}"
    );
    // Fern 5.20.0, probed with this document's `/vendor` operation, sent a
    // vendor JSON body's own media type as its `content-type` (not re-measured
    // at the certified pair).
    assert!(
        raw.contains("\"content-type\": \"application/vnd.acme+json\""),
        "{raw}"
    );
}

#[test]
/// The certified pair reads the first JSON key in declaration order, and
/// `application/ndjson` is one: it spreads the ndjson schema and sends its key,
/// leaving the later `application/json` alternative unread (generated from this
/// very document; the rule is measured in
/// `docs/fern-measurements/handed-off/bodies-media/media-type-recognition/`).
fn earlier_ndjson_request_media_wins_over_later_application_json() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Mixed JSON Media, version: 1.0.0 }
paths:
  /records:
    post:
      operationId: records_create
      tags: [Records]
      requestBody:
        required: true
        content:
          application/ndjson:
            schema:
              type: object
              required: [ndjson_value]
              properties:
                ndjson_value: { type: integer }
          application/json:
            schema:
              type: object
              required: [json_value]
              properties:
                json_value: { type: string }
      responses: { '204': { description: Done } }
"#,
    );
    let raw = &files["src/acme/records/raw_client.py"];
    assert!(raw.contains("ndjson_value: int"), "{raw}");
    assert!(
        raw.contains("json={\n                \"ndjson_value\": ndjson_value,"),
        "{raw}"
    );
    assert!(!raw.contains("json_value: str"), "{raw}");
    assert!(
        raw.contains("\"content-type\": \"application/ndjson\""),
        "{raw}"
    );
    assert!(
        !raw.contains("\"content-type\": \"application/json\""),
        "{raw}"
    );
}

#[test]
fn array_item_examples_seed_generated_calls() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Item Examples, version: 1.0.0 }
paths:
  /config:
    put:
      operationId: config_update
      tags: [Config]
      requestBody:
        content:
          application/json:
            schema: { $ref: '#/components/schemas/Config' }
      responses: { '204': { description: Done } }
components:
  schemas:
    Config:
      type: object
      required: [emails]
      properties:
        emails:
          type: array
          items: { type: string, example: admin@example.com }
"#,
    );
    let client = &files["src/acme/config/client.py"];
    assert!(
        client.contains("emails=[\"admin@example.com\"]"),
        "{client}"
    );
}

#[test]
fn missing_operation_id_uses_summary_for_method_name() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Summary Naming, version: 1.0.0 }
paths:
  /things/{id}:
    get:
      summary: Fetch Thing
      tags: [Things]
      parameters:
        - { name: id, in: path, required: true, schema: { type: string } }
      responses: { '204': { description: Done } }
"#,
    );
    let raw = &files["src/acme/things/raw_client.py"];
    let client = &files["src/acme/things/client.py"];
    assert!(raw.contains("def fetch_thing("), "{raw}");
    assert!(client.contains("def fetch_thing("), "{client}");
}

#[test]
fn readme_keeps_bodyless_dictionary_get_simple() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Dictionary Readme, version: 1.0.0 }
paths:
  /settings:
    get:
      operationId: settings
      responses:
        '200':
          description: Settings
          content:
            application/json:
              schema: { type: object, additionalProperties: true }
"#,
    );
    let readme = &files["README.md"];
    assert!(readme.matches("client.settings()").count() >= 2, "{readme}");
}

#[test]
fn response_path_refs_resolve_escaped_nested_schema_pointers() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Path Response Refs, version: 1.0.0 }
paths:
  /source/~data:
    get:
      operationId: sources_get
      tags: [Sources]
      responses:
        '200':
          description: Source shapes
          content:
            application/vnd.test+json:
              schema:
                type: object
                properties:
                  scalar/name~: { type: string }
                  nested:
                    type: object
                    properties:
                      code: { type: integer }
                  list:
                    type: array
                    items: { type: boolean }
                  map:
                    type: object
                    additionalProperties: { type: number }
                  choice:
                    oneOf:
                      - { type: string }
                      - { type: integer }
                  alternate:
                    anyOf:
                      - { type: boolean }
                      - { type: string }
                  combined:
                    allOf:
                      - type: object
                        properties:
                          id: { type: string }
  /consumer:
    get:
      operationId: consumers_get
      tags: [Consumers]
      responses:
        '200':
          description: Resolved shapes
          content:
            application/json:
              schema:
                type: object
                properties:
                  direct:
                    $ref: '#/paths/~1source~1~0data/get/responses/200/content/application~1vnd.test+json/schema/properties/scalar~1name~0'
                  nested:
                    type: object
                    properties:
                      code_ref:
                        $ref: '#/paths/~1source~1~0data/get/responses/200/content/application~1vnd.test+json/schema/properties/nested/properties/code'
                  list_refs:
                    type: array
                    items:
                      $ref: '#/paths/~1source~1~0data/get/responses/200/content/application~1vnd.test+json/schema/properties/list/items'
                  map_refs:
                    type: object
                    additionalProperties:
                      $ref: '#/paths/~1source~1~0data/get/responses/200/content/application~1vnd.test+json/schema/properties/map/additionalProperties'
                  choice_ref:
                    oneOf:
                      - $ref: '#/paths/~1source~1~0data/get/responses/200/content/application~1vnd.test+json/schema/properties/choice/oneOf/0'
                      - $ref: '#/paths/~1source~1~0data/get/responses/200/content/application~1vnd.test+json/schema/properties/choice/oneOf/1'
                  alternate_ref:
                    anyOf:
                      - $ref: '#/paths/~1source~1~0data/get/responses/200/content/application~1vnd.test+json/schema/properties/alternate/anyOf/0'
                      - $ref: '#/paths/~1source~1~0data/get/responses/200/content/application~1vnd.test+json/schema/properties/alternate/anyOf/1'
                  combined_ref:
                    allOf:
                      - $ref: '#/paths/~1source~1~0data/get/responses/200/content/application~1vnd.test+json/schema/properties/combined/allOf/0'
"##,
    );
    let rendered = files
        .values()
        .map(String::as_str)
        .collect::<Vec<_>>()
        .join("\n");
    assert!(
        rendered.contains("direct: typing.Optional[str]"),
        "{rendered}"
    );
    assert!(
        rendered.contains("code_ref: typing.Optional[int]"),
        "{rendered}"
    );
    assert!(
        rendered.contains("list_refs: typing.Optional[typing.List[bool]]"),
        "{rendered}"
    );
    assert!(
        rendered.contains("map_refs: typing.Optional[typing.Dict[str, float]]"),
        "{rendered}"
    );
    assert!(rendered.contains("typing.Union[str, int]"), "{rendered}");
    assert!(rendered.contains("typing.Union[bool, str]"), "{rendered}");
    assert!(rendered.contains("id: typing.Optional[str]"), "{rendered}");
}

#[test]
fn explicit_empty_properties_and_omitted_properties_have_distinct_request_shapes() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Empty Objects, version: 1.0.0 }
paths:
  /closed:
    post:
      operationId: bodies_closed
      tags: [Bodies]
      requestBody:
        content:
          application/json:
            schema:
              type: object
              properties: {}
      responses: { '204': { description: Done } }
  /open:
    post:
      operationId: bodies_open
      tags: [Bodies]
      requestBody:
        content:
          application/json:
            schema:
              type: object
      responses: { '204': { description: Done } }
"#,
    );
    let raw = &files["src/acme/bodies/raw_client.py"];
    let closed_start = raw.find("def closed(").expect("closed method");
    let open_start = raw.find("def open(").expect("open method");
    let closed = &raw[closed_start..open_start];
    assert!(!closed.contains("request:"), "{closed}");
    assert!(
        raw[open_start..].contains("request: typing.Dict[str, typing.Any]"),
        "{raw}"
    );
}

#[test]
fn default_package_name_sanitizes_title_punctuation_in_process() {
    let dir = tempfile::tempdir().expect("tempdir");
    let spec = dir.path().join("api.yml");
    std::fs::write(
        &spec,
        "openapi: 3.0.3\ninfo: { title: 'Airflow API (Stable)', version: 1.0.0 }\npaths: {}\n",
    )
    .unwrap();
    let files = render_files(GenerateArgs {
        spec,
        output: PathBuf::from("unused"),
        package_name: None,
        project_name: None,
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Packaged,
    })
    .expect("render succeeds");
    assert!(files
        .iter()
        .any(|file| file.path.starts_with("src/airflow_api_stable")));
    let pyproject = files
        .iter()
        .find(|file| file.path.as_path() == Path::new("pyproject.toml"))
        .expect("pyproject emitted");
    assert!(
        pyproject.contents.contains("name = \"airflow-api-stable\""),
        "{}",
        pyproject.contents
    );
    let version = files
        .iter()
        .find(|file| file.path.as_path() == Path::new("src/airflow_api_stable/version.py"))
        .expect("version module emitted");
    assert!(
        version
            .contents
            .contains("metadata.version(\"airflow-api-stable\")"),
        "{}",
        version.contents
    );
}

#[test]
fn relative_server_urls_use_the_default_environment_member() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Relative Server, version: 1.0.0 }
servers:
  - url: api/v1/
    description: Internal route
paths:
  /health:
    get:
      operationId: health_get
      responses: { '204': { description: Healthy } }
"#,
    );
    let environment = &files["src/acme/environment.py"];
    assert!(
        environment.contains("DEFAULT = \"api/v1\""),
        "{environment}"
    );
    let client = &files["src/acme/client.py"];
    assert!(client.contains("AcmeApiEnvironment.DEFAULT"), "{client}");
}

#[test]
fn explicit_empty_operation_id_is_distinct_and_keeps_readme_body_fields() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Empty Operation Id, version: 1.0.0 }
paths:
  /explicit:
    post:
      operationId: ''
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [left, right]
              properties:
                left: { type: string }
                right: { type: string }
      responses: { '204': { description: Done } }
  /widgets:
    get:
      responses: { '204': { description: Done } }
"#,
    );
    let client = &files["src/acme/client.py"];
    assert!(client.contains("def _("), "{client}");
    assert!(client.contains("def get_widgets("), "{client}");
    let readme = &files["README.md"];
    assert!(
        readme.contains("client._(\n    left=\"left\",\n    right=\"right\",\n)"),
        "{readme}"
    );
}

#[test]
fn reference_preserves_a_terminal_description_space() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Reference Spacing, version: 1.0.0 }
paths:
  /notes:
    get:
      operationId: notes_get
      tags: [Notes]
      description: "Preserve this space "
      responses: { '204': { description: Done } }
"#,
    );
    let reference = &files["reference.md"];
    assert!(
        reference.contains("Preserve this space \n</dd>"),
        "{reference}"
    );
}

#[test]
fn root_client_future_annotations_follow_subclient_presence() {
    let root_only = render(
        r#"openapi: 3.0.3
info: { title: Root Only, version: 1.0.0 }
paths:
  /status:
    get:
      operationId: status
      responses: { '204': { description: Done } }
"#,
    );
    assert!(
        !root_only["src/acme/client.py"].contains("from __future__ import annotations"),
        "{}",
        root_only["src/acme/client.py"]
    );

    let with_subclient = render(
        r#"openapi: 3.0.3
info: { title: With Subclient, version: 1.0.0 }
paths:
  /widgets:
    get:
      operationId: widgets_list
      tags: [Widgets]
      responses: { '204': { description: Done } }
"#,
    );
    assert!(
        with_subclient["src/acme/client.py"].contains("from __future__ import annotations"),
        "{}",
        with_subclient["src/acme/client.py"]
    );
}

/// A component alias over an array of arrays names its leaf element with one
/// `Item` per nesting level, whatever that leaf is — an `anyOf` of `$ref`s
/// (WithSecure's `RequiredAuth`), a discriminated `oneOf`, or an inline object
/// three levels down. A leaf that is itself a plain `$ref` names nothing, so the
/// alias keeps the referenced model inline.
#[test]
fn nested_array_aliases_name_their_leaf_element_once_per_level() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Nested Arrays, version: 1.0.0 }
paths:
  /grids:
    get:
      operationId: grids_list
      tags: [Grids]
      responses: { '204': { description: Done } }
components:
  schemas:
    Ping:
      type: object
      properties: { id: { type: string } }
    Pong:
      type: object
      properties: { name: { type: string } }
    Started:
      type: object
      required: [kind]
      properties:
        kind: { type: string }
        at: { type: string }
    Stopped:
      type: object
      required: [kind]
      properties:
        kind: { type: string }
        why: { type: string }
    RequiredAuth:
      description: Nested anyOf leaf.
      type: array
      items:
        type: array
        items:
          anyOf:
            - { $ref: '#/components/schemas/Ping' }
            - { $ref: '#/components/schemas/Pong' }
    Matrix:
      type: array
      items:
        type: array
        items:
          type: array
          items:
            type: object
            properties: { cell: { type: string } }
    RefGrid:
      type: array
      items:
        type: array
        items: { $ref: '#/components/schemas/Ping' }
    Timeline:
      type: array
      items:
        type: array
        items:
          oneOf:
            - { $ref: '#/components/schemas/Started' }
            - { $ref: '#/components/schemas/Stopped' }
          discriminator:
            propertyName: kind
            mapping:
              started: '#/components/schemas/Started'
              stopped: '#/components/schemas/Stopped'
"#,
    );

    let required_auth = &files["src/acme/types/required_auth.py"];
    assert!(
        required_auth.contains("RequiredAuth = typing.List[typing.List[RequiredAuthItemItem]]"),
        "{required_auth}"
    );
    assert!(
        files["src/acme/types/required_auth_item_item.py"]
            .contains("RequiredAuthItemItem = typing.Union[Ping, Pong]"),
        "{}",
        files["src/acme/types/required_auth_item_item.py"]
    );

    let matrix = &files["src/acme/types/matrix.py"];
    assert!(
        matrix.contains("Matrix = typing.List[typing.List[typing.List[MatrixItemItemItem]]]"),
        "{matrix}"
    );
    assert!(
        files["src/acme/types/matrix_item_item_item.py"].contains("class MatrixItemItemItem("),
        "{}",
        files["src/acme/types/matrix_item_item_item.py"]
    );

    // A `$ref` leaf already has a name, so nothing is hoisted for it.
    let ref_grid = &files["src/acme/types/ref_grid.py"];
    assert!(
        ref_grid.contains("RefGrid = typing.List[typing.List[Ping]]"),
        "{ref_grid}"
    );
    assert!(!files.contains_key("src/acme/types/ref_grid_item_item.py"));

    let timeline = &files["src/acme/types/timeline.py"];
    assert!(
        timeline.contains("Timeline = typing.List[typing.List[TimelineItemItem]]"),
        "{timeline}"
    );
    let timeline_item = &files["src/acme/types/timeline_item_item.py"];
    assert!(
        timeline_item.contains("class TimelineItemItem_Started(")
            && timeline_item.contains(r#"pydantic.Field(discriminator="kind")"#),
        "{timeline_item}"
    );
}

/// The same one-`Item`-per-level rule applies to an element hoisted out of an
/// operation's inline response, alongside the two other element shapes that
/// path hoists: a multi-member `anyOf` becomes a `{Ctx}Item` union alias, and a
/// nullable inline object element stays `Optional` inside the list.
#[test]
fn hoisted_response_array_elements_nest_and_carry_their_own_optionality() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Hoisted Items, version: 1.0.0 }
paths:
  /grids:
    get:
      operationId: grids_list
      tags: [Grids]
      responses:
        '200':
          description: Grids
          content:
            application/json:
              schema:
                type: object
                properties:
                  result:
                    type: array
                    items:
                      type: array
                      items:
                        type: object
                        properties:
                          port: { type: integer }
                  mixed:
                    type: array
                    items:
                      anyOf:
                        - { $ref: '#/components/schemas/Ping' }
                        - { type: string }
                  optionals:
                    type: array
                    items:
                      type: object
                      nullable: true
                      properties:
                        note: { type: string }
components:
  schemas:
    Ping:
      type: object
      properties: { id: { type: string } }
"#,
    );

    let response = &files["src/acme/grids/types/grids_list_response.py"];
    assert!(
        response.contains(
            "result: typing.Optional[typing.List[typing.List[GridsListResponseResultItemItem]]]"
        ),
        "{response}"
    );
    assert!(
        response.contains("mixed: typing.Optional[typing.List[GridsListResponseMixedItem]]"),
        "{response}"
    );
    assert!(
        response.contains(
            "optionals: typing.Optional[typing.List[typing.Optional[GridsListResponseOptionalsItem]]]"
        ),
        "{response}"
    );
    assert!(
        files["src/acme/grids/types/grids_list_response_result_item_item.py"]
            .contains("class GridsListResponseResultItemItem("),
        "{}",
        files["src/acme/grids/types/grids_list_response_result_item_item.py"]
    );
    assert!(
        files["src/acme/grids/types/grids_list_response_mixed_item.py"]
            .contains("GridsListResponseMixedItem = typing.Union[Ping, str]"),
        "{}",
        files["src/acme/grids/types/grids_list_response_mixed_item.py"]
    );
}

/// An `allOf: [$ref, { annotation }]` is a use-site copy rather than a subclass,
/// and the copy cascades through array elements: CloudFront's `SignerList` copies
/// its annotated element into `SignerListItem`, and a property that annotates
/// `SignerList` in turn copies the element again under its own name. An annotated
/// `$ref` to a scalar resolves straight to that scalar.
#[test]
fn an_annotated_ref_copies_itself_through_array_elements() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Annotated Refs, version: 1.0.0 }
paths:
  /distributions:
    get:
      operationId: distributions_get
      tags: [Distributions]
      responses:
        '200':
          description: Distribution
          content:
            application/json:
              schema: { $ref: '#/components/schemas/Distribution' }
components:
  schemas:
    AwsAccountNumber:
      type: string
    Signer:
      type: object
      properties:
        awsAccountNumber:
          allOf:
            - { $ref: '#/components/schemas/AwsAccountNumber' }
            - { description: The account that signs. }
    SignerList:
      type: array
      items:
        allOf:
          - { $ref: '#/components/schemas/Signer' }
          - { xml: { name: Signer } }
    Distribution:
      type: object
      properties:
        signers:
          allOf:
            - { $ref: '#/components/schemas/SignerList' }
            - { description: The trusted signers. }
"#,
    );

    let signer_list = &files["src/acme/types/signer_list.py"];
    assert!(
        signer_list.contains("SignerList = typing.List[SignerListItem]"),
        "{signer_list}"
    );
    assert!(
        files["src/acme/types/signer_list_item.py"].contains("class SignerListItem("),
        "{}",
        files["src/acme/types/signer_list_item.py"]
    );

    let distribution = &files["src/acme/types/distribution.py"];
    assert!(
        distribution.contains("signers: typing.Optional[typing.List[DistributionSignersItem]]"),
        "{distribution}"
    );
    assert!(
        files["src/acme/types/distribution_signers_item.py"]
            .contains("class DistributionSignersItem("),
        "{}",
        files["src/acme/types/distribution_signers_item.py"]
    );

    // The scalar target is copied as the scalar, not as its `String` alias.
    let signer = &files["src/acme/types/signer.py"];
    assert!(
        signer.contains(
            "aws_account_number: typing_extensions.Annotated[\n        typing.Optional[str],"
        ),
        "{signer}"
    );
}

/// A query value that reaches nothing but scalars goes onto the URL as text, so
/// it is passed through without the annotation converter, while a sibling union
/// that can hold a list is converted. The same document pins how a `null`
/// alternative collapses: one surviving member becomes `Optional`, two or more
/// stay an undiscriminated union that carries nullability at its use sites.
#[test]
fn a_scalar_only_query_union_skips_the_annotation_converter() {
    let files = render(
        r#"openapi: 3.1.0
info: { title: Scalar Queries, version: 1.0.0 }
paths:
  /blocks:
    get:
      operationId: blocks_get
      tags: [Blocks]
      parameters:
        - name: block
          in: query
          required: true
          schema: { $ref: '#/components/schemas/BlockId' }
        - name: address
          in: query
          required: true
          schema: { $ref: '#/components/schemas/AddressFilter' }
      responses:
        '200':
          description: Block
          content:
            application/json:
              schema: { $ref: '#/components/schemas/Block' }
components:
  schemas:
    Uint: { type: string }
    Hash32: { type: string }
    Address: { type: string }
    BlockTag:
      type: string
      enum: [earliest, latest, pending]
    Addresses:
      type: array
      items: { $ref: '#/components/schemas/Address' }
    BlockId:
      anyOf:
        - { $ref: '#/components/schemas/Uint' }
        - { $ref: '#/components/schemas/BlockTag' }
        - { $ref: '#/components/schemas/Hash32' }
    AddressFilter:
      anyOf:
        - { $ref: '#/components/schemas/Address' }
        - { $ref: '#/components/schemas/Addresses' }
    FilterTopic:
      anyOf:
        - { $ref: '#/components/schemas/Hash32' }
        - { type: array, items: { $ref: '#/components/schemas/Hash32' } }
        - { type: 'null' }
    MaybeHash:
      anyOf:
        - { $ref: '#/components/schemas/Hash32' }
        - { type: 'null' }
    Block:
      type: object
      properties:
        id: { $ref: '#/components/schemas/BlockId' }
        topic: { $ref: '#/components/schemas/FilterTopic' }
        parent: { $ref: '#/components/schemas/MaybeHash' }
"#,
    );

    let raw = &files["src/acme/blocks/raw_client.py"];
    assert!(raw.contains("\"block\": block,"), "{raw}");
    assert!(
        raw.contains("\"address\": convert_and_respect_annotation_metadata("),
        "{raw}"
    );

    assert!(
        files["src/acme/types/filter_topic.py"]
            .contains("FilterTopic = typing.Union[Hash32, typing.List[Hash32]]"),
        "{}",
        files["src/acme/types/filter_topic.py"]
    );
    assert!(
        files["src/acme/types/maybe_hash.py"].contains("MaybeHash = typing.Optional[Hash32]"),
        "{}",
        files["src/acme/types/maybe_hash.py"]
    );
}

#[test]
fn consent_shapes_drive_the_form_convert_and_documentation_dict_paths() {
    // The shapes the `mosip-esignet` and `openbankingproject-ch-kundenbeziehung`
    // goldens pin, in one operation: a urlencoded field that is a `$ref` to a named
    // model, an enum query parameter whose example names no member, and a body
    // example carrying an empty array, an empty object, and a map wide enough to
    // wrap.
    let files = render(
        r#"openapi: 3.0.1
info: { title: Consent, version: 1.0.0 }
paths:
  /token:
    post:
      operationId: token
      tags: [oidc]
      parameters:
        - in: query
          name: scope
          required: true
          example: openid profile
          schema: { type: string, enum: [openid, profile] }
      requestBody:
        required: true
        content:
          application/x-www-form-urlencoded:
            schema: { $ref: '#/components/schemas/TokenRequest' }
            example:
              grant_type: authorization_code
              claims:
                permittedAuthorizeScopes: []
                userClaims: {}
                labels:
                  aVeryLongLabelKeyThatForcesWrapping: a rather long label value string
                  second: value
      responses:
        '200':
          description: ok
          content: { application/json: { schema: { $ref: '#/components/schemas/Consent' } } }
components:
  schemas:
    UserClaim:
      type: object
      properties:
        essential: { type: boolean }
    Claim:
      type: object
      required: [permittedAuthorizeScopes, labels]
      properties:
        permittedAuthorizeScopes: { type: array, items: { type: string } }
        userClaims: { $ref: '#/components/schemas/UserClaim' }
        labels: { type: object, additionalProperties: { type: string } }
    TokenRequest:
      type: object
      required: [grant_type, claims, metadata]
      properties:
        grant_type: { type: string }
        claims: { $ref: '#/components/schemas/Claim' }
        metadata: { type: object, additionalProperties: { type: string } }
        subject: { allOf: [{ $ref: '#/components/schemas/UserClaim' }], nullable: true }
    Consent:
      type: object
      required: [status]
      properties:
        status: { type: string }
"#,
    );

    // The urlencoded `claims` field is a `$ref` to `Claim`, so it serializes
    // through the annotation converter exactly as a JSON body field would, while
    // the scalar `grant_type` beside it goes onto the wire raw.
    let raw = &files["src/acme/oidc/raw_client.py"];
    assert!(
        raw.contains(
            "\"claims\": convert_and_respect_annotation_metadata(object_=claims, annotation=Claim, direction=\"write\"),"
        ),
        "{raw}"
    );
    assert!(raw.contains("\"grant_type\": grant_type,"), "{raw}");
    // A nullable model field carries the `Optional` wrapper into the annotation,
    // and `{allOf: [$ref X], nullable: true}` is `Optional[X]` itself, never a
    // hoisted wrapper model (the `registered-literals-hashgraph-guardian` golden
    // pins it in a `$ref`'d body: `vc_document: typing.Optional[SubjectDto]`).
    assert!(
        raw.contains("object_=subject, annotation=typing.Optional[UserClaim], direction=\"write\""),
        "{raw}"
    );

    let readme = &files["README.md"];
    // An enum query parameter whose example (`openid profile`) names no member
    // takes the enum's own synthesized value rather than the raw literal.
    assert!(
        readme.contains("    scope=TokenRequestScope.OPENID,\n"),
        "{readme}"
    );
    assert!(!readme.contains("openid profile"), "{readme}");
    // An empty array carries no value, so the example is synthesized from the
    // field name; an empty object selects nothing, so `user_claims` is absent.
    assert!(
        readme.contains("        permitted_authorize_scopes=[\n            \"permittedAuthorizeScopes\"\n        ],\n"),
        "{readme}"
    );
    assert!(!readme.contains("user_claims"), "{readme}");
    // The markdown writers end a length-wrapped dict without Python's magic
    // trailing comma.
    assert!(
        readme.contains(concat!(
            "        labels={\n",
            "            \"aVeryLongLabelKeyThatForcesWrapping\": \"a rather long label value string\",\n",
            "            \"second\": \"value\"\n",
            "        },\n",
        )),
        "{readme}"
    );

    // The reference writer expands a map example even where it would fit on one
    // line, and that flavor survives the markdown dict conversion.
    let reference = &files["reference.md"];
    assert!(
        reference.contains("    metadata={\n        \"key\": \"value\"\n    },\n"),
        "{reference}"
    );
}

#[test]
fn oauth_admin_shapes_pin_the_basic_auth_header_and_documentation_list_paths() {
    // The `blackadi-oauth2` golden's own shapes, which no other registered source
    // carries: a Basic-auth operation whose undocumented body is written inline
    // and flattened field by field keeps the JSON content-type header, while a
    // bare `type: object` body carries it only where the schema is documented,
    // and a status two operations both declare downgrades its error class to
    // `typing.Any` while the shared body model is the last declaration's.
    // Beside them the example writer's two list paths: a map example whose value
    // is a JSON array, and a list of a string alias whose example carries `null`.
    let files = render(
        r#"openapi: 3.0.1
info: { title: Admin, version: 1.0.0 }
paths:
  /backchannel_logout/issue:
    post:
      operationId: issueBackchannelLogoutToken
      security: [{ basicAuth: [] }]
      requestBody:
        content:
          application/json:
            schema:
              type: object
              required: [clientIdentifier]
              properties:
                clientIdentifier: { type: string }
                sessionId: { type: string }
      responses:
        '204': { description: issued }
        '400':
          description: bad
          content:
            application/json:
              schema:
                type: object
                properties:
                  error: { type: string }
  /client/dcr/register:
    post:
      operationId: registerClient
      security: [{ basicAuth: [] }]
      requestBody:
        content: { application/json: { schema: { type: object } } }
      responses:
        '204': { description: registered }
        '400':
          description: bad
          content:
            application/json:
              schema:
                type: object
                required: [errorDescription]
                properties:
                  errorDescription: { type: string }
  /federation/registration:
    post:
      operationId: registerFederationEntity
      requestBody:
        content:
          application/json:
            schema: { type: object, description: Federation registration request }
      responses: { '204': { description: registered } }
  /entities:
    post:
      operationId: createEntity
      requestBody:
        content:
          application/json:
            schema: { $ref: '#/components/schemas/Entity' }
            example:
              scopes: ["openid", null]
              roles: ["ADMIN", null]
              labels: { roles: ["admin"] }
      responses: { '204': { description: created } }
components:
  securitySchemes:
    basicAuth: { type: http, scheme: basic }
  schemas:
    Scope: { type: string }
    Role: { type: string, enum: [ADMIN, USER] }
    Entity:
      type: object
      required: [scopes, roles, labels]
      properties:
        scopes:
          type: array
          items: { $ref: '#/components/schemas/Scope' }
        roles:
          type: array
          items: { $ref: '#/components/schemas/Role' }
        labels:
          type: object
          additionalProperties: { type: array, items: { type: string } }
"#,
    );

    let raw = &files["src/acme/raw_client.py"];
    // The Basic-auth body written inline and flattened field by field keeps the
    // header; the bare `type: object` body beside it, undocumented, does not.
    let issue = raw.split("\"backchannel_logout/issue\",").nth(1).unwrap();
    assert!(
        issue.starts_with(concat!(
            "\n            method=\"POST\",\n",
            "            json={\n",
            "                \"clientIdentifier\": client_identifier,\n",
            "                \"sessionId\": session_id,\n",
            "            },\n",
            "            headers={\n",
            "                \"content-type\": \"application/json\",\n",
            "            },\n",
        )),
        "{issue}"
    );
    let register = raw.split("\"client/dcr/register\",").nth(1).unwrap();
    assert!(
        register.starts_with(concat!(
            "\n            method=\"POST\",\n",
            "            json=request,\n",
            "            request_options=request_options,\n",
        )),
        "{register}"
    );
    // The same bare object, documented, does carry it.
    let federation = raw.split("\"federation/registration\",").nth(1).unwrap();
    assert!(
        federation.starts_with(concat!(
            "\n            method=\"POST\",\n",
            "            json=request,\n",
            "            headers={\n",
            "                \"content-type\": \"application/json\",\n",
            "            },\n",
        )),
        "{federation}"
    );

    // Two operations declare `400`, so the error class's body is `typing.Any`
    // while one shared `BadRequestErrorBody` model is still emitted.
    assert!(
        raw.contains("                        type_=typing.Any,\n"),
        "{raw}"
    );
    let body = &files["src/acme/types/bad_request_error_body.py"];
    // At Fern CLI 5.163.1 the shared model is the last declaration whole, not
    // the union of both: the second operation's required `errorDescription`
    // alone, without the first's `error` — as the `short-io` fern-python-sdk
    // 5.41.3 golden's `InternalServerErrorBody` holds only its final `500`'s
    // `message`.
    assert!(
        body.contains(concat!(
            "    error_description: typing_extensions.Annotated[\n",
            "        str, FieldMetadata(alias=\"errorDescription\"), pydantic.Field(alias=\"errorDescription\")\n",
            "    ]\n",
        )) && !body.contains("    error: "),
        "{body}"
    );

    // A `null` in a list whose items are a string alias is filled from the field
    // name; the same `null` in a list of an enum is not — it takes the enum's own
    // synthesized member. A map example whose value is a JSON array keeps that
    // array, wrapped as a list the way Fern 5.20.0 wrapped it for this fragment
    // (not re-measured at the certified pair).
    let reference = &files["reference.md"];
    assert!(
        reference.contains(concat!(
            "client.create_entity(\n",
            "    scopes=[\n",
            "        \"openid\",\n",
            "        \"scopes\"\n",
            "    ],\n",
            "    roles=[\n",
            "        Role.ADMIN,\n",
            "        Role.ADMIN\n",
            "    ],\n",
            "    labels={\n",
            "        \"roles\": [\n",
            "            \"admin\"\n",
            "        ]\n",
            "    },\n",
            ")\n",
        )),
        "{reference}"
    );
}

/// A property that declares a scalar `type` beside an `allOf` of constraint-only
/// subschemas is that scalar, not a hoisted model: VolView's `TaskSpec.id` is
/// `type: string` with two `pattern` members, and Fern types it `str`.
#[test]
fn a_scalar_typed_property_with_a_constraint_all_of_stays_a_scalar() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Tasks, version: 1.0.0 }
paths:
  /tasks:
    get:
      operationId: tasks_list
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/TaskSpec" }
components:
  schemas:
    TaskSpec:
      type: object
      required: [id]
      properties:
        id:
          type: string
          minLength: 1
          allOf:
            - { pattern: "^(?!\\.{1,2}$)" }
            - { pattern: "\\S" }
"##,
    );
    assert!(files["src/acme/types/task_spec.py"].contains("    id: str\n"));
    assert!(!files.contains_key("src/acme/types/task_spec_id.py"));
}

/// A server URL variable whose snake-case spelling collides with the root
/// client's own `base_url` parameter is prefixed `server_url_`, the way Fern
/// names VolView's `{baseUrl}` template; a non-colliding one is left alone.
/// The value fills the environment's URL template through
/// `_environment_url_templates`, as VolView's fern-python-sdk 5.41.3 golden
/// (`volview-backend-contract`) resolves it.
#[test]
fn a_server_variable_colliding_with_base_url_is_prefixed() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Neutral, version: 1.0.0 }
servers:
  - url: "{baseUrl}"
    variables:
      baseUrl: { default: "/" }
paths:
  /ping:
    get:
      operationId: health_ping
      responses:
        "200":
          content:
            application/json:
              schema: { type: string }
"##,
    );
    let client = &files["src/acme/client.py"];
    assert!(
        client.contains("server_url_base_url: typing.Optional[str] = None,"),
        "{client}"
    );
    assert!(
        client.contains(
            "_server_url_base_url = server_url_base_url if server_url_base_url is not None else \"/\""
        ) && client.contains("_url_template = _environment_url_templates.get(environment, \"{baseUrl}\")")
            && client.contains("base_url = _url_template.format(baseUrl=_server_url_base_url)"),
        "{client}"
    );

    let named = render(
        r##"openapi: 3.1.0
info: { title: Regional, version: 1.0.0 }
servers:
  - url: "https://{region}.example.com"
    variables:
      region: { default: us-east-1 }
paths:
  /ping:
    get:
      operationId: health_ping
      responses:
        "200":
          content:
            application/json:
              schema: { type: string }
"##,
    );
    assert!(named["src/acme/client.py"].contains("region: typing.Optional[str] = None,"));
}

/// A map whose `additionalProperties` value declares its own structure hoists
/// that value to `{Owner}{Prop}Value` — a model for an inline object, a union
/// alias for a `oneOf` — and a `null` member of that union leaves the alias and
/// makes the map's value `Optional`.
#[test]
fn structured_additional_properties_hoist_a_value_type() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Labels, version: 1.0.0 }
paths:
  /annotations:
    get:
      operationId: annotations_get
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/AnnotationsFile" }
components:
  schemas:
    InputValue:
      type: object
      required: [type]
      properties:
        type: { type: string }
    AnnotationsFile:
      type: object
      properties:
        rulers:
          type: object
          additionalProperties:
            type: object
            properties:
              color: { type: string }
        values:
          type: object
          additionalProperties:
            oneOf:
              - { $ref: "#/components/schemas/InputValue" }
              - { type: string }
              - { type: "null" }
"##,
    );
    let annotations = &files["src/acme/types/annotations_file.py"];
    assert!(
        annotations
            .contains("rulers: typing.Optional[typing.Dict[str, AnnotationsFileRulersValue]]"),
        "{annotations}"
    );
    assert!(
        annotations.contains(
            "values: typing.Optional[typing.Dict[str, typing.Optional[AnnotationsFileValuesValue]]]"
        ),
        "{annotations}"
    );
    assert!(files["src/acme/types/annotations_file_rulers_value.py"]
        .contains("class AnnotationsFileRulersValue(UniversalBaseModel):"));
    assert!(files["src/acme/types/annotations_file_values_value.py"]
        .contains("AnnotationsFileValuesValue = typing.Union[InputValue, str]"));
}

/// A union member that is itself an inline composition is a *named* union to
/// Fern: VolView's `ResultIntent.anyOf[0]` is a `oneOf` of `intent`-const
/// objects, hoisted to the discriminated union `ResultIntentZero` the enclosing
/// alias then references by name.
#[test]
fn a_composition_union_member_hoists_to_its_own_named_union() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Intents, version: 1.0.0 }
paths:
  /results:
    get:
      operationId: results_get
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/ResultIntent" }
components:
  schemas:
    ResultIntentId:
      type: object
      required: [id]
      properties:
        id: { type: string }
    ResultIntent:
      anyOf:
        - oneOf:
            - type: object
              required: [intent, name]
              properties:
                intent: { type: string, const: add-layer }
                name: { type: string }
            - type: object
              required: [intent, url]
              properties:
                intent: { type: string, const: add-base-image }
                url: { type: string }
        - $ref: "#/components/schemas/ResultIntentId"
"##,
    );
    assert!(files["src/acme/types/result_intent.py"]
        .contains("ResultIntent = typing.Union[ResultIntentZero, ResultIntentId]"));
    let zero = &files["src/acme/types/result_intent_zero.py"];
    assert!(
        zero.contains("class ResultIntentZero_AddLayer(UniversalBaseModel):"),
        "{zero}"
    );
    assert!(
        zero.contains("pydantic.Field(discriminator=\"intent\")"),
        "{zero}"
    );
}

/// An optional map value has no value to show, so its example is the empty map —
/// where a required one takes the `{"key": ...}` pair.
#[test]
fn an_optional_map_value_examples_as_an_empty_map() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Bindings, version: 1.0.0 }
paths:
  /run:
    post:
      operationId: tasks_run
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/RunTaskRequest" }
      responses: { "204": { description: "" } }
components:
  schemas:
    InputValue:
      type: object
      required: [type]
      properties:
        type: { type: string }
    RunTaskRequest:
      type: object
      required: [values]
      properties:
        values:
          type: object
          additionalProperties:
            oneOf:
              - { $ref: "#/components/schemas/InputValue" }
              - { type: string }
              - { type: "null" }
"##,
    );
    let reference = &files["reference.md"];
    assert!(reference.contains("values={},"), "{reference}");
    assert!(files["src/acme/client.py"].contains("values={},"));
}

/// Example imports order a discriminated-union variant before the models named
/// after it, the way Fern writes `StageInputDescriptor_Labelmap` ahead of
/// `StageInputDescriptorLabelmap…`, where a plain sort puts the underscore last.
#[test]
fn example_imports_put_a_union_variant_before_its_prefixed_siblings() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Staging, version: 1.0.0 }
paths:
  /stage:
    post:
      operationId: context_stage_input
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [descriptor]
              properties:
                descriptor: { $ref: "#/components/schemas/StageInputDescriptor" }
      responses: { "204": { description: "" } }
components:
  schemas:
    StageInputDescriptor:
      oneOf:
        - type: object
          required: [type, labelmapReferenceImage, labelmapReferenceImageOwner]
          properties:
            type: { type: string, const: labelmap }
            labelmapReferenceImage:
              type: object
              required: [uri]
              properties:
                uri: { type: string }
            labelmapReferenceImageOwner:
              type: object
              required: [name]
              properties:
                name: { type: string }
        - type: object
          required: [type]
          properties:
            type: { type: string, const: image }
"##,
    );
    let client = &files["src/acme/client.py"];
    let variant = client
        .find("    StageInputDescriptor_Labelmap,")
        .expect("the variant is imported");
    let sibling = client
        .find("    StageInputDescriptorLabelmapLabelmapReferenceImage,")
        .expect("the prefixed sibling is imported");
    assert!(variant < sibling, "{client}");
}

/// The two remaining shapes of the same two rules: a map value union with no
/// `null` member keeps the map value required, and a composition member Fern
/// cannot discriminate becomes a plain named union alias rather than a
/// discriminated one.
#[test]
fn undiscriminated_nested_compositions_still_hoist_a_named_union() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Bindings, version: 1.0.0 }
paths:
  /bindings:
    get:
      operationId: bindings_get
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Bindings" }
components:
  schemas:
    InputValue:
      type: object
      required: [type]
      properties:
        type: { type: string }
    Bindings:
      type: object
      properties:
        values:
          type: object
          additionalProperties:
            oneOf:
              - { $ref: "#/components/schemas/InputValue" }
              - { type: string }
        choice: { $ref: "#/components/schemas/Choice" }
    Choice:
      anyOf:
        - oneOf:
            - { type: string }
            - { type: integer }
        - { $ref: "#/components/schemas/InputValue" }
"##,
    );
    let bindings = &files["src/acme/types/bindings.py"];
    assert!(
        bindings.contains("values: typing.Optional[typing.Dict[str, BindingsValuesValue]]"),
        "{bindings}"
    );
    assert!(files["src/acme/types/bindings_values_value.py"]
        .contains("BindingsValuesValue = typing.Union[InputValue, str]"));
    assert!(files["src/acme/types/choice_zero.py"].contains("ChoiceZero = typing.Union[str, int]"));
    assert!(
        files["src/acme/types/choice.py"].contains("Choice = typing.Union[ChoiceZero, InputValue]")
    );
}

/// Two composition paths the corpus goldens reach and no in-process journey did:
/// an array of arrays whose innermost items are a union hoists to
/// `{Owner}{Prop}ItemItem`, and a union member that is itself a multi-member
/// `type` list becomes its own named alias the enclosing union references.
#[test]
fn nested_array_and_multi_type_union_members_hoist_named_aliases() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Grids, version: 1.0.0 }
paths:
  /grids:
    get:
      operationId: grids_get
      responses:
        "200":
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Grid" }
    put:
      operationId: grids_put
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/MultiValued" }
      responses: { "204": { description: "" } }
components:
  schemas:
    Grid:
      type: object
      properties:
        cells:
          type: array
          items:
            type: array
            items:
              oneOf:
                - { type: string }
                - { type: integer }
    MultiValued:
      anyOf:
        - type: [string, number, boolean]
        - { type: array, items: { type: string } }
"##,
    );
    assert!(files["src/acme/types/grid.py"]
        .contains("cells: typing.Optional[typing.List[typing.List[GridCellsItemItem]]]"));
    assert!(files["src/acme/types/grid_cells_item_item.py"]
        .contains("GridCellsItemItem = typing.Union[str, int]"));
    assert!(files["src/acme/types/multi_valued_zero.py"]
        .contains("MultiValuedZero = typing.Union[str, float, bool]"));
    assert!(files["src/acme/types/multi_valued.py"]
        .contains("MultiValued = typing.Union[MultiValuedZero, typing.List[str]]"));
}

/// A request body written as a one-member `oneOf` is that member, and a header
/// carried by three quarters of the operations becomes a client-wrapper field.
///
/// Corpus row 112, `flowdapt`, declares both: its `update_config` body is
/// `{"oneOf": [{"$ref": …}]}` and its fern-python-sdk 5.41.3 golden spreads the
/// referenced component's properties as method arguments with no union alias
/// beside them, and its `x-api-version` header rides 24 of its 26 operations
/// and is promoted as an optional constructor argument.
#[test]
fn a_sole_composition_member_body_inlines_and_a_prevalent_header_promotes() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Prevalent, version: 1.0.0 }
paths:
  /configs:
    put:
      operationId: configs_update
      tags: [Configs]
      parameters:
        - { name: x-api-version, in: header, required: false, schema: { type: string } }
      requestBody:
        required: true
        content:
          application/json:
            schema:
              oneOf:
                - { $ref: "#/components/schemas/ConfigUpdate" }
      responses: { '204': { description: OK } }
  /configs/status:
    get:
      operationId: configs_status
      tags: [Configs]
      parameters:
        - { name: x-api-version, in: header, required: false, schema: { type: string } }
      responses: { '204': { description: OK } }
  /configs/health:
    get:
      operationId: configs_health
      tags: [Configs]
      parameters:
        - { name: x-api-version, in: header, required: false, schema: { type: string } }
      responses: { '204': { description: OK } }
  /ping:
    get:
      operationId: configs_ping
      tags: [Configs]
      responses: { '204': { description: OK } }
components:
  schemas:
    ConfigUpdate:
      type: object
      required: [name]
      properties:
        name: { type: string }
        note: { type: string }
"##,
    );
    let client = &files["src/acme/configs/client.py"];
    assert!(client.contains("name: str,"), "{client}");
    assert!(!client.contains("ConfigUpdate"), "{client}");
    assert!(
        !files.contains_key("src/acme/configs/types/configs_update_request_body.py"),
        "a one-member composition body coins no union alias"
    );
    let wrapper = &files["src/acme/core/client_wrapper.py"];
    assert!(
        wrapper.contains("api_version: typing.Optional[str] = None"),
        "{wrapper}"
    );
    assert!(wrapper.contains("\"x-api-version\""), "{wrapper}");
    assert!(
        !client.contains("api_version: typing.Optional[str] = None,\n"),
        "a promoted header is no longer a per-method argument: {client}"
    );
}

/// A one-member composition that carries a `discriminator` beside it is not a
/// bare alternative, so it keeps its union shape and its `request` argument.
///
/// The collapse reads a wrapper whose *whole* content is the composition;
/// dropping a sibling keyword would lose what that keyword says.
#[test]
fn a_sole_composition_member_beside_another_keyword_is_left_alone() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Guarded, version: 1.0.0 }
paths:
  /shapes:
    post:
      operationId: shapes_create
      tags: [Shapes]
      responses: { '204': { description: OK } }
      requestBody:
        required: true
        content:
          application/json:
            schema:
              discriminator:
                propertyName: kind
                mapping:
                  circle: "#/components/schemas/Circle"
              oneOf:
                - { $ref: "#/components/schemas/Circle" }
components:
  schemas:
    Circle:
      type: object
      required: [kind, radius]
      properties:
        kind: { type: string, const: circle }
        radius: { type: number }
"##,
    );
    let client = &files["src/acme/shapes/client.py"];
    assert!(client.contains("request:"), "{client}");
    assert!(!client.contains("radius: float,"), "{client}");
}

/// A two-member composition body with no other parameter collapses to its bare
/// type, which carries no content type at all.
///
/// Corpus row 112's `create_config` is exactly that shape and its golden sends
/// no `content-type` header, where the same body beside a path parameter does.
#[test]
fn a_bare_composition_body_argument_sends_no_content_type() {
    let spec = r##"openapi: 3.1.0
info: { title: Bare, version: 1.0.0 }
paths:
  /configs:
    post:
      operationId: configs_create
      tags: [Configs]
      responses: { '204': { description: OK } }
      requestBody:
        required: true
        content:
          application/json:
            schema:
              oneOf:
                - { $ref: "#/components/schemas/Alpha" }
                - { $ref: "#/components/schemas/Beta" }
  /configs/{identifier}:
    post:
      operationId: configs_replace
      tags: [Configs]
      parameters:
        - { name: identifier, in: path, required: true, schema: { type: string } }
      responses: { '204': { description: OK } }
      requestBody:
        required: true
        content:
          application/json:
            schema:
              oneOf:
                - { $ref: "#/components/schemas/Alpha" }
                - { $ref: "#/components/schemas/Beta" }
components:
  schemas:
    Alpha: { type: object, required: [a], properties: { a: { type: string } } }
    Beta: { type: object, required: [b], properties: { b: { type: string } } }
"##;
    let files = render(spec);
    let raw = &files["src/acme/configs/raw_client.py"];
    let create = raw.split("def create(").nth(1).expect("create method");
    let create = create.split("def ").next().expect("method body");
    assert!(!create.contains("content-type"), "{create}");
    let replace = raw.split("def replace(").nth(1).expect("replace method");
    let replace = replace.split("def ").next().expect("method body");
    assert!(
        replace.contains("\"content-type\": \"application/json\""),
        "{replace}"
    );
}

/// A map whose value is an array of an inline union hoists the union under the
/// value slot's own name, and a `$ref` to a nullable component in a map value
/// slot is optional at that use site.
///
/// Corpus row 112 declares the first (`V1Alpha1Metrics`) and corpus row 111 the
/// second (`QueryParameters`), and both goldens byte-match.
#[test]
fn a_map_value_hoists_its_array_item_union_and_carries_ref_nullability() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Maps, version: 1.0.0 }
paths:
  /metrics:
    get:
      operationId: metrics_read
      tags: [Metrics]
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Metrics" }
components:
  schemas:
    Counter: { type: object, required: [count], properties: { count: { type: integer } } }
    Bucket: { type: object, required: [bounds], properties: { bounds: { type: string } } }
    Metrics:
      type: object
      additionalProperties:
        type: array
        items:
          anyOf:
            - { $ref: "#/components/schemas/Counter" }
            - { $ref: "#/components/schemas/Bucket" }
    Nullable:
      anyOf:
        - { type: "null" }
        - { type: string }
    Holder:
      type: object
      additionalProperties: { $ref: "#/components/schemas/Nullable" }
"##,
    );
    let metrics = &files["src/acme/types/metrics.py"];
    assert!(
        metrics.contains("Metrics = typing.Dict[str, typing.List[MetricsValueItem]]"),
        "{metrics}"
    );
    let item = &files["src/acme/types/metrics_value_item.py"];
    assert!(
        item.contains("MetricsValueItem = typing.Union[Counter, Bucket]"),
        "{item}"
    );
    let holder = &files["src/acme/types/holder.py"];
    assert!(
        holder.contains("Holder = typing.Dict[str, typing.Optional[Nullable]]"),
        "{holder}"
    );
}

/// A parameter composition's `type: null` alternative is nullability, its
/// inline enum alternative is an ordinal-suffixed enum of its own, and a
/// composition whose members all lower to one type hoists nothing.
///
/// Corpus row 110, `osparc-simcore-webserver`, declares all three — `file_size`,
/// `product_name` and `folder_id` — and corpus row 112 the fourth,
/// `identifier`.
#[test]
fn a_parameter_composition_reads_null_as_nullability_and_hoists_its_enum() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Params, version: 1.0.0 }
paths:
  /files/{folder_id}:
    put:
      operationId: files_upload
      tags: [Files]
      parameters:
        - name: folder_id
          in: path
          required: true
          schema:
            anyOf:
              - { type: integer }
              - { type: "null" }
        - name: file_size
          in: query
          required: true
          schema:
            anyOf:
              - { type: string }
              - { type: integer }
              - { type: "null" }
        - name: product_name
          in: query
          required: false
          schema:
            title: Product Name
            anyOf:
              - { type: string }
              - { type: string, const: current }
        - name: identifier
          in: query
          required: false
          schema:
            anyOf:
              - { type: string }
              - { type: string, format: uuid }
        - name: tags
          in: query
          required: false
          schema:
            anyOf:
              - { type: array, items: { type: string } }
              - { type: "null" }
      responses: { '204': { description: OK } }
"##,
    );
    let raw = &files["src/acme/files/raw_client.py"];
    assert!(raw.contains("folder_id: typing.Optional[int]"), "{raw}");
    assert!(
        raw.contains("file_size: typing.Optional[FilesUploadRequestFileSize] = None"),
        "{raw}"
    );
    assert!(
        raw.contains("identifier: typing.Optional[str] = None"),
        "{raw}"
    );
    assert!(
        raw.contains("tags: typing.Optional[typing.Sequence[str]] = None"),
        "{raw}"
    );
    assert!(
        raw.contains("\"file_size\": file_size,"),
        "a scalar union reaches the URL raw: {raw}"
    );
    let size = &files["src/acme/types/files_upload_request_file_size.py"];
    assert!(
        size.contains("FilesUploadRequestFileSize = typing.Union[str, int]"),
        "{size}"
    );
    // An optional, non-null query composition is declared in the package root
    // whatever its `title`: measured at fern-python-sdk 5.41.3 in
    // `docs/fern-measurements/parameter-lowering/` (oSPARC's own `product_name`
    // is a required path parameter, which stays in its tag).
    let product = &files["src/acme/types/files_upload_request_product_name.py"];
    assert!(
        product.contains(
            "FilesUploadRequestProductName = typing.Union[str, FilesUploadRequestProductNameOne]"
        ),
        "{product}"
    );
    assert!(
        files.contains_key("src/acme/types/files_upload_request_product_name_one.py"),
        "the enum alternative is hoisted under its ordinal name"
    );
    assert!(
        !files.contains_key("src/acme/types/files_upload_request_identifier.py"),
        "a composition whose members lower to one type hoists nothing"
    );
    let client = &files["src/acme/files/client.py"];
    assert!(
        client.contains("file_size=\"file_size\","),
        "a required-but-nullable parameter is still passed in the worked call: {client}"
    );
}

/// A map to unknown takes Fern's placeholder example whatever the schema
/// declares, and an object with a *required* unknown field cannot be exampled
/// at all, so a list of it renders empty.
///
/// Corpus row 111's `OperationTree` is the first and corpus row 110's
/// `ProjectInputUpdate` the second; both goldens byte-match.
#[test]
fn an_unknown_map_takes_the_placeholder_and_an_unexampleable_list_renders_empty() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Unknowns, version: 1.0.0 }
paths:
  /queries:
    post:
      operationId: queries_run
      tags: [Queries]
      responses: { '204': { description: OK } }
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/RunRequest" }
  /inputs:
    patch:
      operationId: inputs_update
      tags: [Inputs]
      responses: { '204': { description: OK } }
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: array
              items: { $ref: "#/components/schemas/InputUpdate" }
components:
  schemas:
    OperationTree:
      type: object
      additionalProperties: true
      examples:
        - { nodes: { reference: all } }
    NamedQuery:
      type: object
      required: [root]
      properties:
        root: { $ref: "#/components/schemas/OperationTree" }
    RunRequest:
      type: object
      required: [query]
      properties:
        query: { $ref: "#/components/schemas/NamedQuery" }
    InputUpdate:
      type: object
      required: [key, value]
      properties:
        key: { type: string }
        value: { title: Value, description: Value assigned to this port }
"##,
    );
    let queries = &files["src/acme/queries/client.py"];
    assert!(queries.contains("root={\"key\": \"value\"}"), "{queries}");
    assert!(!queries.contains("nodes"), "{queries}");
    assert!(queries.contains("query=NamedQuery("), "{queries}");
    let inputs = &files["src/acme/inputs/client.py"];
    assert!(inputs.contains("request=[],"), "{inputs}");
    let update = &files["src/acme/types/input_update.py"];
    assert!(
        update.contains("value: typing.Any\n"),
        "a bare unknown carries no docstring: {update}"
    );
    assert!(!update.contains("Value assigned to this port"), "{update}");
}

/// A binary media type loses to an `application/json` declared beside it, and a
/// binary *schema* wins either way.
///
/// Corpus row 110's `create_captcha` is `image/png: {}` beside an
/// `application/json` and returns `typing.Any`; corpus row 112's
/// `get_plugin_file` is a schemaless `application/octet-stream` alone and
/// streams.
#[test]
fn a_binary_media_type_loses_to_json_beside_it() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Media, version: 1.0.0 }
paths:
  /captcha:
    get:
      operationId: media_captcha
      tags: [Media]
      responses:
        '200':
          description: OK
          content:
            application/json: { schema: {} }
            image/png: {}
  /file:
    get:
      operationId: media_file
      tags: [Media]
      responses:
        '200':
          description: OK
          content:
            application/octet-stream: {}
"##,
    );
    let raw = &files["src/acme/media/raw_client.py"];
    let captcha = raw.split("def captcha(").nth(1).expect("captcha method");
    assert!(
        captcha
            .split("def ")
            .next()
            .unwrap()
            .contains("HttpResponse[typing.Any]"),
        "{captcha}"
    );
    let file = raw.split("def file(").nth(1).expect("file method");
    assert!(
        file.split("def ")
            .next()
            .unwrap()
            .contains("typing.Iterator[bytes]"),
        "{file}"
    );
}

/// `x-enum-varnames` names a string enum's members positionally, and a keyed
/// `x-fern-enum` declaration wins over it for the same value.
///
/// Corpus row 113's `Error.type` enumerates seven RFC 9457 problem-type URIs and
/// names them `INVALIDARGUMENT`, `NOTFOUND`, … that way; its fern-python-sdk
/// 5.41.3 golden emits those members rather than the identifiers derived from
/// the URIs, which would spell the whole scheme and host.
#[test]
fn an_enum_takes_its_member_names_from_x_enum_varnames() {
    let files = render(
        r##"openapi: 3.0.4
info: { title: Problems, version: 1.0.0 }
paths:
  /errors:
    get:
      operationId: errors_get
      tags: [Errors]
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Error" }
components:
  schemas:
    Error:
      type: object
      properties:
        type:
          type: string
          description: URI reference identifying the error type
          enum:
            - https://example.test/problems/invalid-argument
            - https://example.test/problems/not-found
          x-enum-varnames:
            - INVALIDARGUMENT
            - NOTFOUND
        unit:
          type: string
          enum: ["$", "%"]
          x-enum-varnames:
            - DOLLAR
            - PERCENT
          x-fern-enum:
            "$": { name: USD }
"##,
    );
    let error_type = &files["src/acme/types/error_type.py"];
    assert!(
        error_type.contains("INVALIDARGUMENT = \"https://example.test/problems/invalid-argument\""),
        "{error_type}"
    );
    assert!(
        error_type.contains("NOTFOUND = \"https://example.test/problems/not-found\""),
        "{error_type}"
    );
    assert!(
        !error_type.contains("HTTPS_EXAMPLE_TEST"),
        "a named member does not fall back to the identifier derived from the URI: {error_type}"
    );
    assert!(
        error_type.contains("invalidargument: typing.Callable[[], T_Result]"),
        "the `visit` parameter is the declared name cased down: {error_type}"
    );
    let unit = &files["src/acme/types/error_unit.py"];
    assert!(
        unit.contains("USD = \"$\""),
        "a keyed declaration wins over the positional one: {unit}"
    );
    assert!(unit.contains("PERCENT = \"%\""), "{unit}");
    assert!(!unit.contains("DOLLAR"), "{unit}");
}

/// A documented, mostly-`readOnly` body schema with exactly one required member,
/// echoed back as the response, keeps its explicit `content-type` header only
/// through a query parameter beside it; without one it drops the header like
/// any other request/response same-`$ref` body.
///
/// Corpus row 113's `create_container` sends a `Container` whose six `readOnly`
/// properties surround the single required `spec` beside an `id` query
/// parameter, and its certified golden sends `content-type: application/json`.
/// Fern CLI 5.216.0 / fern-python-sdk 5.42.0 over this spec keeps the header
/// on `create_container` and drops it on `create_widget`; over the same spec
/// with the `id` parameter removed it drops both, as it does on openmeter's
/// `createPortalToken`.
#[test]
fn a_resource_envelope_keeps_its_content_type_header_only_beside_a_query_parameter() {
    let files = render(
        r##"openapi: 3.0.4
info: { title: Envelopes, version: 1.0.0 }
paths:
  /containers:
    post:
      operationId: resources_create_container
      tags: [Resources]
      parameters:
        - name: id
          in: query
          required: false
          schema: { type: string }
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/Container" }
      responses:
        '201':
          description: OK
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Container" }
  /widgets:
    post:
      operationId: resources_create_widget
      tags: [Resources]
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/Widget" }
      responses:
        '201':
          description: OK
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Widget" }
components:
  schemas:
    Container:
      type: object
      description: Container resource representing a container instance
      required: [spec]
      properties:
        id: { type: string, readOnly: true }
        path: { type: string, readOnly: true }
        spec: { type: string }
        create_time: { type: string, readOnly: true }
    Widget:
      type: object
      required: [spec]
      properties:
        id: { type: string, readOnly: true }
        path: { type: string, readOnly: true }
        spec: { type: string }
        create_time: { type: string, readOnly: true }
"##,
    );
    let raw = &files["src/acme/resources/raw_client.py"];
    let container = raw
        .split("def create_container(")
        .nth(1)
        .expect("create_container method");
    assert!(
        container
            .split("\n    def ")
            .next()
            .unwrap()
            .contains("\"content-type\": \"application/json\","),
        "{container}"
    );
    let widget = raw
        .split("def create_widget(")
        .nth(1)
        .expect("create_widget method");
    assert!(
        !widget
            .split("\n    def ")
            .next()
            .unwrap()
            .contains("\"content-type\""),
        "an envelope with no query parameter beside it drops the header: {widget}"
    );
}

/// The rule corpus row 122 pins, driven through the compiled generator. Each of
/// the AWS Import/Export Service's six paths declares `Action` and `Version`
/// through `components.parameters` as a plain `type: string`, and each path's
/// `get` and `post` redeclare both `(name, in)` pairs inline as a single-member
/// enum. The specification says the operation-level declaration wins, and Fern's
/// golden types the argument as the enum — so a generator that took the
/// path-level one would emit `str` and coin no enum module at all.
#[test]
fn an_operation_parameter_overrides_the_path_item_one_it_shadows() {
    let files = render(
        r##"openapi: 3.0.0
info: { title: Dispatch, version: 1.0.0 }
paths:
  /dispatch:
    parameters:
      - { $ref: "#/components/parameters/AccessKey" }
      - { $ref: "#/components/parameters/Action" }
      - { $ref: "#/components/parameters/Signature" }
    get:
      operationId: cancelJob
      parameters:
        - name: jobId
          in: query
          required: true
          schema: { type: string }
        - name: Action
          in: query
          required: true
          schema: { type: string, enum: [CancelJob] }
      responses: { '200': { description: OK, content: { text/plain: { schema: { type: string } } } } }
components:
  parameters:
    AccessKey: { name: AccessKey, in: query, required: true, schema: { type: string } }
    Action: { name: Action, in: query, required: true, schema: { type: string } }
    Signature: { name: Signature, in: query, required: true, schema: { type: string } }
"##,
    );
    let signature = files["src/acme/client.py"]
        .split("def cancel_job(")
        .nth(1)
        .expect("cancel_job method")
        .split(')')
        .next()
        .expect("argument list");
    // The operation's enum schema wins, and it wins *in place* — the overridden
    // parameter keeps the position its path-level declaration held, so `action`
    // stays between `access_key` and `signature` rather than moving to the end.
    assert!(
        signature.contains("access_key: str,")
            && signature.contains("action: CancelJobRequestAction,")
            && signature.contains("signature: str,")
            && signature.find("action:") > signature.find("access_key:")
            && signature.find("action:") < signature.find("signature:"),
        "{signature}"
    );
    // The losing path-level declaration would have been a bare `str`, which
    // coins no module at all.
    assert!(
        files.contains_key("src/acme/types/cancel_job_request_action.py"),
        "the operation's enum coined no module: {:?}",
        files.keys().collect::<Vec<_>>()
    );
    // And it is declared once, not twice.
    assert_eq!(
        signature.matches("action:").count(),
        1,
        "the shadowed parameter was emitted beside its override: {signature}"
    );
}

/// A `oneOf` pairing `type: null` with exactly one member is Fern's *optional
/// element*, not a hoisted alias — and every position that pair can stand in
/// reads it the same way. Corpus row 125 (discord) declares it as a response
/// array item (`get_entitlements`), inside a named union's array variant and as a
/// request field's array element (`PruneGuildRequest.include_roles`, `roles`);
/// none of the three coins a `…Item` of its own.
#[test]
fn a_null_paired_member_is_an_optional_element_in_every_array_position() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Rosters, version: 1.0.0 }
paths:
  /rosters:
    get:
      operationId: list_rosters
      tags: [Rosters]
      responses:
        '200':
          description: Rosters
          content:
            application/json:
              schema:
                type: array
                items:
                  oneOf:
                    - type: "null"
                    - $ref: "#/components/schemas/Member"
  /rosters/prune:
    post:
      operationId: prune_roster
      tags: [Rosters]
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/PruneRequest" }
      responses: { '204': { description: Pruned } }
components:
  schemas:
    Member:
      type: object
      properties: { id: { type: string } }
    Selector:
      oneOf:
        - type: string
        - type: array
          items:
            oneOf:
              - type: "null"
              - $ref: "#/components/schemas/Member"
    PruneRequest:
      type: object
      required: [selector]
      properties:
        selector: { $ref: "#/components/schemas/Selector" }
        roles:
          type: array
          items:
            oneOf:
              - type: "null"
              - $ref: "#/components/schemas/Member"
        include_roles:
          oneOf:
            - type: string
            - type: array
              items:
                oneOf:
                  - type: "null"
                  - $ref: "#/components/schemas/Member"
"##,
    );
    let raw = &files["src/acme/rosters/raw_client.py"];
    assert!(
        raw.contains("-> HttpResponse[typing.List[typing.Optional[Member]]]"),
        "the response array element is optional, not a hoisted item: {raw}"
    );
    assert!(
        raw.contains("roles: typing.Optional[typing.Sequence[typing.Optional[Member]]] = OMIT"),
        "the request field's array element is optional: {raw}"
    );
    let selector = &files["src/acme/types/selector.py"];
    assert_eq!(
        selector.lines().last().unwrap(),
        "Selector = typing.Union[str, typing.List[typing.Optional[Member]]]",
        "a named union's array variant reads the pair the same way: {selector}"
    );
    let include_roles = &files["src/acme/rosters/types/prune_request_include_roles.py"];
    assert_eq!(
        include_roles.lines().last().unwrap(),
        "PruneRequestIncludeRoles = typing.Union[str, typing.List[typing.Optional[Member]]]",
        "and so does a request field's own inline union: {include_roles}"
    );
    assert!(
        !files.keys().any(|path| path.contains("roles_item")),
        "no `…Item` is coined for any of the three: {:?}",
        files.keys().collect::<Vec<_>>()
    );
}

/// An annotated `$ref` — `allOf: [{$ref}, {description}]` — whose target is a
/// *union* is a use-site copy, exactly as an object target is: braintrust (corpus
/// row 126) declares `FacetData.preprocessor` and `RunEval.scores` that way and
/// Fern coins `FacetDataPreprocessor…`/`RunEvalScoresItem` of their own rather
/// than pointing at the referenced schema's pair. The same document's nullable
/// and plain `additionalProperties` maps name their *value* — or, for a map of
/// arrays, the element — after the property.
#[test]
fn an_annotated_union_ref_copies_itself_and_map_values_name_themselves() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Facets, version: 1.0.0 }
paths:
  /facets:
    post:
      operationId: create_facet
      tags: [Facets]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [preprocessor]
              properties:
                preprocessor:
                  allOf:
                    - $ref: "#/components/schemas/SavedFunctionId"
                    - description: The preprocessor to run.
                scores:
                  type: array
                  items:
                    allOf:
                      - $ref: "#/components/schemas/SavedFunctionId"
                      - description: One score.
      responses:
        '200':
          description: Facet
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Facet" }
components:
  schemas:
    SavedFunctionId:
      oneOf:
        - type: object
          required: [function_id]
          properties:
            function_id: { type: string }
        - type: object
          required: [global_function]
          properties:
            global_function: { type: string }
    Facet:
      type: object
      properties:
        preprocessor:
          allOf:
            - $ref: "#/components/schemas/SavedFunctionId"
            - description: The preprocessor.
        scores:
          type: array
          items:
            allOf:
              - $ref: "#/components/schemas/SavedFunctionId"
              - description: One score.
        experiment:
          type: object
          nullable: true
          additionalProperties:
            type: object
            properties: { name: { type: string } }
        classifications:
          type: object
          nullable: true
          additionalProperties:
            type: array
            items:
              type: object
              properties: { label: { type: string } }
        topic_maps:
          type: object
          additionalProperties:
            type: array
            items:
              type: object
              properties: { topic: { type: string } }
        credentials:
          oneOf:
            - type: object
              properties: { token: { type: string } }
        comments:
          type: array
          items: { nullable: true }
"##,
    );
    // The model's annotated `$ref`s copy the referenced union under their own
    // names rather than reusing `SavedFunctionId`'s members.
    let preprocessor = &files["src/acme/types/facet_preprocessor.py"];
    assert_eq!(
        preprocessor.lines().last().unwrap(),
        "FacetPreprocessor = typing.Union[FacetPreprocessorFunctionId, FacetPreprocessorGlobalFunction]",
        "{preprocessor}"
    );
    assert!(files.contains_key("src/acme/types/facet_scores_item.py"));
    assert!(files.contains_key("src/acme/types/facet_scores_item_function_id.py"));
    // …and an inline body's do the same, under the operation's request name.
    assert!(files.contains_key("src/acme/facets/types/create_facet_request_preprocessor.py"));
    assert!(files.contains_key("src/acme/facets/types/create_facet_request_scores_item.py"));
    let facet = &files["src/acme/types/facet.py"];
    assert!(
        facet.contains(
            "experiment: typing.Optional[typing.Dict[str, typing.Optional[FacetExperimentValue]]] = None"
        ),
        "a nullable map of an inline object names its value: {facet}"
    );
    assert!(
        facet.contains(
            "typing.Dict[str, typing.Optional[typing.List[FacetClassificationsValueItem]]]"
        ),
        "a nullable map of arrays names the element, not the array: {facet}"
    );
    assert!(
        facet.contains("topic_maps: typing.Optional[typing.Dict[str, typing.List[FacetTopicMapsValueItem]]] = None"),
        "and so does a plain map of arrays: {facet}"
    );
    assert!(
        facet.contains("credentials: typing.Optional[FacetCredentials] = None"),
        "a one-member `oneOf` becomes the member itself, not a one-element union: {facet}"
    );
    assert!(
        facet
            .contains("comments: typing.Optional[typing.List[typing.Optional[typing.Any]]] = None"),
        "a `{{nullable: true}}` array element keeps its `Optional`: {facet}"
    );
}

/// Three braintrust shapes (corpus row 126) that each move a whole method or
/// model: an `operationId` carrying a path-template expression is named by that
/// expression's contents, a `{nullable: true}` success body returns
/// `Optional[Any]` rather than the bare unknown, and an `allOf` member that is
/// itself a set of `anyOf` branches contributes every branch's properties to the
/// object.
#[test]
fn a_path_template_operation_id_a_nullable_unknown_body_and_merged_any_of_branches() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Proxy, version: 1.0.0 }
paths:
  /v1/proxy/{path+}:
    post:
      operationId: "proxy{path+}"
      tags: [Proxy]
      parameters:
        - name: "path+"
          in: path
          required: true
          schema: { type: array, items: { type: string } }
      requestBody:
        content:
          application/json:
            schema: { nullable: true }
      responses:
        '200':
          description: Proxied
          content:
            application/json:
              schema: { nullable: true }
  /snapshots:
    get:
      operationId: list_snapshots
      tags: [Snapshots]
      responses:
        '200':
          description: Snapshots
          content:
            application/json:
              schema:
                type: array
                nullable: true
                items:
                  type: object
                  properties: { label: { type: string } }
  /automations:
    post:
      operationId: create_automation
      tags: [Automations]
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/TopicMapFunctionAutomation" }
      responses:
        '200':
          description: Automation
          content:
            application/json:
              schema: { $ref: "#/components/schemas/FunctionData" }
components:
  schemas:
    SavedFunctionId:
      type: object
      required: [id]
      properties:
        id: { type: string }
        version: { type: string }
    TopicMapData:
      type: object
      required: [topic]
      properties:
        topic: { type: string }
        weight: { type: integer }
    TopicMapFunctionAutomation:
      allOf:
        - $ref: "#/components/schemas/SavedFunctionId"
        - anyOf:
            - type: object
              properties:
                function_type: { type: string, enum: [scorer, task] }
            - type: object
              properties:
                name: { type: string }
    FunctionData:
      oneOf:
        - allOf:
            - $ref: "#/components/schemas/TopicMapData"
            - description: A topic map function.
        - type: object
          required: [prompt]
          properties:
            prompt: { type: string }
"##,
    );
    let proxy = &files["src/acme/proxy/raw_client.py"];
    assert!(
        proxy.contains("    def path(\n"),
        "the method is named by the template's contents, not by `proxy`: {proxy}"
    );
    assert!(
        proxy.contains("-> HttpResponse[typing.Optional[typing.Any]]"),
        "a nullable unknown body keeps its `Optional`: {proxy}"
    );
    let snapshots = &files["src/acme/snapshots/raw_client.py"];
    assert!(
        snapshots
            .contains("-> HttpResponse[typing.Optional[typing.List[ListSnapshotsResponseItem]]]"),
        "a nullable response array hoists its item and stays optional: {snapshots}"
    );
    let automations = &files["src/acme/automations/raw_client.py"];
    assert!(
        automations.contains(
            "function_type: typing.Optional[TopicMapFunctionAutomationFunctionType] = OMIT"
        ) && automations.contains("name: typing.Optional[str] = OMIT"),
        "both `anyOf` branches of the `allOf` member reach the request: {automations}"
    );
    let variant = &files["src/acme/types/function_data_zero.py"];
    assert!(
        variant.contains("topic: str") && variant.contains("weight: typing.Optional[int] = None"),
        "an annotated `$ref` union variant copies the target's fields: {variant}"
    );
}

/// Nullability spelled three ways in one `openapi: 3.1` document. A `type: null`
/// member beside *two* others is dropped and the rest deduped — so a pair that
/// lowers to the same Python type collapses to one `Optional[...]` rather than a
/// `Union` of duplicates — and `type: [object, "null"]` on an unknown-valued map
/// keeps the `Optional` outside the `Dict` rather than on its value. The
/// discriminated union declared inline in the body moves, with its variant
/// models, into the tag's own `types/` package.
#[test]
fn null_in_a_type_list_reads_the_same_across_unions_maps_and_moved_variants() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Signals, version: 1.0.0 }
paths:
  /signals:
    post:
      operationId: record_signal
      tags: [Signals]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [event]
              properties:
                event:
                  oneOf:
                    - $ref: "#/components/schemas/ClickEvent"
                    - $ref: "#/components/schemas/ViewEvent"
                  discriminator:
                    propertyName: kind
                    mapping:
                      click: "#/components/schemas/ClickEvent"
                      view: "#/components/schemas/ViewEvent"
                scalar: { $ref: "#/components/schemas/NullableScalar" }
                widened: { $ref: "#/components/schemas/WidenedScalar" }
                bag: { $ref: "#/components/schemas/NullableBag" }
      responses: { '204': { description: Recorded } }
components:
  schemas:
    ClickEvent:
      type: object
      required: [kind, target]
      properties:
        kind: { type: string, enum: [click] }
        target: { $ref: "#/components/schemas/Target" }
    ViewEvent:
      type: object
      required: [kind]
      properties:
        kind: { type: string, enum: [view] }
        seconds: { type: integer }
    Target:
      type: object
      properties: { selector: { type: string } }
    NullableScalar:
      oneOf:
        - type: "null"
        - type: string
        - type: string
    WidenedScalar:
      oneOf:
        - type: "null"
        - type: string
        - type: integer
    NullableBag:
      type: [object, "null"]
      additionalProperties: {}
"##,
    );
    let scalar = &files["src/acme/types/nullable_scalar.py"];
    assert_eq!(
        scalar.lines().last().unwrap(),
        "NullableScalar = typing.Optional[str]",
        "two members lowering to `str` dedupe to one, under the dropped null's `Optional`: {scalar}"
    );
    // Two surviving members are a `Union`, which is where the collapse stops:
    // the `Optional` above comes from the dedupe leaving exactly one.
    let widened = &files["src/acme/types/widened_scalar.py"];
    assert_eq!(
        widened.lines().last().unwrap(),
        "WidenedScalar = typing.Union[str, int]",
        "{widened}"
    );
    let bag = &files["src/acme/types/nullable_bag.py"];
    assert_eq!(
        bag.lines().last().unwrap(),
        "NullableBag = typing.Optional[typing.Dict[str, typing.Any]]",
        "the `null` in the type list is the map's, not its value's: {bag}"
    );
    assert!(
        files.contains_key("src/acme/signals/types/record_signal_request_event.py"),
        "the inline discriminated union moves into the tag's package: {:?}",
        files.keys().collect::<Vec<_>>()
    );
    let raw = &files["src/acme/signals/raw_client.py"];
    assert!(raw.contains("event: RecordSignalRequestEvent"), "{raw}");
}

/// OpenAPI's *other* polymorphism spelling: a base object whose
/// `discriminator.mapping` names the subtypes that `allOf` it, with no `oneOf` of
/// its own. Fern reads the mapping as the variant list, lifts the base's
/// non-discriminant properties into a shared `Base`, gives each wrapper only what
/// it declares beyond the base, and — for a mapping entry naming the base itself —
/// holds the payload in a `value` field.
#[test]
fn an_inheritance_discriminator_mapping_is_a_union_over_base() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Reasons, version: 1.0.0 }
paths:
  /reasons:
    post:
      operationId: submit_reason
      tags: [Reasons]
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/SubmitReasonRequest" }
      responses:
        '200':
          description: Reason
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Reason" }
components:
  schemas:
    Reason:
      type: object
      required: [kind]
      description: Why a decision was taken.
      discriminator:
        propertyName: kind
        mapping:
          weather: "#/components/schemas/WeatherReason"
          strike: "#/components/schemas/StrikeReason"
          unknown: "#/components/schemas/Reason"
      properties:
        kind: { type: string }
        note: { type: string }
    WeatherReason:
      allOf:
        - $ref: "#/components/schemas/Reason"
        - type: object
          required: [conditions]
          properties:
            conditions: { type: string }
    StrikeReason:
      allOf:
        - $ref: "#/components/schemas/Reason"
        - type: object
          properties:
            union_name: { type: string }
    SubmitReasonRequest:
      type: object
      required: [reason]
      properties:
        reason: { $ref: "#/components/schemas/Reason" }
"##,
    );
    let reason = &files["src/acme/types/reason.py"];
    assert!(
        reason.contains("class Base(UniversalBaseModel):\n    note: typing.Optional[str] = None"),
        "the base's non-discriminant properties become the shared `Base`: {reason}"
    );
    assert!(
        reason.contains("class Reason_Weather(Base):")
            && reason.contains(
                "    kind: typing.Literal[\"weather\"] = \"weather\"\n    conditions: str"
            ),
        "a variant carries its discriminant literal and only what it adds: {reason}"
    );
    assert!(
        reason.contains("class Reason_Unknown(Base):\n    value: \"Reason\""),
        "a mapping entry naming the base itself holds the payload in `value`: {reason}"
    );
    assert!(
        reason.contains(
            "Reason = typing_extensions.Annotated[\n    typing.Union[Reason_Weather, Reason_Strike, Reason_Unknown], pydantic.Field(discriminator=\"kind\")\n]"
        ) && reason.contains("update_forward_refs(Reason_Unknown, Reason=Reason)"),
        "{reason}"
    );
}

/// An array standing as a *union member* reads its element the same way an array
/// property does, in a parameter and in an inline body alike — braintrust's
/// `score_type` query parameter is `anyOf: [$ref ProjectScoreType, {items:
/// allOf[$ref ProjectScoreType, {title}]}]` and Fern's list element is a
/// `GetProjectScoreRequestScoreTypeOneItem` of its own, while a `type: null`
/// paired with one member stays an optional element with no `…Item` at all.
#[test]
fn an_array_union_member_names_its_element_in_a_parameter_and_an_inline_body() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Scores, version: 1.0.0 }
paths:
  /project_scores:
    get:
      operationId: get_project_score
      tags: [Scores]
      parameters:
        - name: score_type
          in: query
          schema:
            anyOf:
              - $ref: "#/components/schemas/ProjectScoreType"
              - type: array
                items:
                  allOf:
                    - $ref: "#/components/schemas/ProjectScoreType"
                    - title: One score type.
      responses:
        '200':
          description: Scores
          content:
            application/json:
              schema:
                type: array
                items:
                  oneOf:
                    - type: "null"
                    - type: string
  /project_scores/search:
    post:
      operationId: search_project_scores
      tags: [Scores]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [selector]
              properties:
                selector:
                  oneOf:
                    - type: string
                    - type: array
                      items:
                        oneOf:
                          - type: "null"
                          - $ref: "#/components/schemas/Score"
                    - type: array
                      items:
                        allOf:
                          - $ref: "#/components/schemas/ProjectScoreType"
                          - title: One score type.
                tags:
                  type: array
                  items:
                    oneOf:
                      - type: "null"
                      - $ref: "#/components/schemas/Score"
      responses: { '204': { description: Searched } }
components:
  schemas:
    Score:
      type: object
      properties: { name: { type: string } }
    ProjectScoreType:
      oneOf:
        - type: object
          required: [slider]
          properties: { slider: { type: number } }
        - type: object
          required: [categorical]
          properties: { categorical: { type: string } }
"##,
    );
    let score_type = &files["src/acme/types/get_project_score_request_score_type.py"];
    assert_eq!(
        score_type.lines().last().unwrap(),
        "GetProjectScoreRequestScoreType = typing.Union[ProjectScoreType, typing.List[GetProjectScoreRequestScoreTypeOneItem]]",
        "the parameter union's array member copies the annotated target: {score_type}"
    );
    assert!(files.contains_key("src/acme/types/get_project_score_request_score_type_one_item.py"));
    let selector = &files["src/acme/scores/types/search_project_scores_request_selector.py"];
    assert!(
        selector.contains(
            "typing.Union[\n    str, typing.List[typing.Optional[Score]], typing.List[SearchProjectScoresRequestSelectorTwoItem]\n]"
        ),
        "an inline body's union reads the null pair and the annotated `$ref` side by side: {selector}"
    );
    let raw = &files["src/acme/scores/raw_client.py"];
    assert!(
        raw.contains("tags: typing.Optional[typing.Sequence[typing.Optional[Score]]] = OMIT"),
        "{raw}"
    );
    assert!(
        raw.contains("-> HttpResponse[typing.List[typing.Optional[str]]]"),
        "a null-paired scalar response element is optional, not hoisted: {raw}"
    );
}

/// A discriminated union declared *inline* under a flattened request body moves,
/// with its variant models, into the owning tag's `types/` package — and the same
/// union standing as a nullable map's value names itself after the property.
#[test]
fn an_inline_discriminated_union_moves_to_its_tag_and_names_a_map_value() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Events, version: 1.0.0 }
paths:
  /events:
    post:
      operationId: record_event
      tags: [Events]
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/RecordEventRequest" }
      responses:
        '200':
          description: Recorded
          content:
            application/json:
              schema: { $ref: "#/components/schemas/EventBatch" }
components:
  schemas:
    ClickEvent:
      type: object
      required: [kind]
      properties:
        kind: { type: string, enum: [click] }
        target: { type: string }
    ViewEvent:
      type: object
      required: [kind]
      properties:
        kind: { type: string, enum: [view] }
        seconds: { type: integer }
    RecordEventRequest:
      type: object
      required: [payload]
      properties:
        payload:
          oneOf:
            - $ref: "#/components/schemas/ClickEvent"
            - $ref: "#/components/schemas/ViewEvent"
          discriminator:
            propertyName: kind
            mapping:
              click: "#/components/schemas/ClickEvent"
              view: "#/components/schemas/ViewEvent"
    EventBatch:
      type: object
      properties:
        by_session:
          type: object
          nullable: true
          additionalProperties:
            oneOf:
              - $ref: "#/components/schemas/ClickEvent"
              - $ref: "#/components/schemas/ViewEvent"
            discriminator:
              propertyName: kind
              mapping:
                click: "#/components/schemas/ClickEvent"
                view: "#/components/schemas/ViewEvent"
"##,
    );
    assert!(
        files.contains_key("src/acme/events/types/record_event_request_payload.py"),
        "the flattened body's inline union moves into the tag's package: {:?}",
        files.keys().collect::<Vec<_>>()
    );
    let payload = &files["src/acme/events/types/record_event_request_payload.py"];
    assert!(
        payload.contains("class RecordEventRequestPayload_Click(UniversalBaseModel):")
            && payload.contains("pydantic.Field(discriminator=\"kind\")"),
        "{payload}"
    );
    let batch = &files["src/acme/types/event_batch.py"];
    assert!(
        batch.contains(
            "by_session: typing.Optional[typing.Dict[str, typing.Optional[EventBatchBySessionValue]]] = None"
        ),
        "a nullable map of a discriminated union names its value after the property: {batch}"
    );
    let value = &files["src/acme/types/event_batch_by_session_value.py"];
    assert!(
        value.contains("class EventBatchBySessionValue_View(UniversalBaseModel):"),
        "{value}"
    );
}

// The tests below each take a fragment of the opencode server API as
// `lehhair/OpenCodeUI` publishes it (`openapi_doc.json` at
// 8a6d4eae9424317f01e88f3819b14b24e57bab10) and assert lines of the
// fern-python-sdk 5.41.3 output measured for that document. The whole document
// is corpus row 196 (`opencodeui`), whose golden needs the network; these
// fragments hold each repair offline, one shape at a time.

/// An untagged dotted `operationId` names no sub-client: `global.health` is the
/// root client's `global_health`, and no `global` package is generated.
#[test]
fn an_untagged_dotted_operation_id_hangs_off_the_root_client() {
    let files = render(
        r##"openapi: 3.1.1
info: { title: opencode, version: 0.0.3 }
paths:
  /global/health:
    get:
      operationId: global.health
      summary: Get health
      responses:
        '200':
          description: Health information
          content:
            application/json:
              schema:
                type: object
                properties: { healthy: { type: boolean, const: true }, version: { type: string } }
                required: [healthy, version]
"##,
    );
    let client = &files["src/acme/client.py"];
    assert!(
        client.contains(
            "def global_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> GlobalHealthResponse:"
        ),
        "{client}"
    );
    assert!(!files
        .keys()
        .any(|path| path.starts_with("src/acme/global/")));
}

/// The README anchors on the first `POST` it meets walking every sub-client
/// before the root client: OpenCodeUI's `Session`-tagged operations offer none,
/// and its README shows the root's `client.global_dispose()`.
#[test]
fn the_readme_walks_the_root_client_after_its_sub_clients() {
    let files = render(
        r##"openapi: 3.1.1
info: { title: opencode, version: 0.0.3 }
paths:
  /global/dispose:
    post:
      operationId: global.dispose
      summary: Dispose instance
      responses:
        '200':
          description: Global disposed
          content: { application/json: { schema: { type: boolean } } }
  /session/status:
    get:
      operationId: session.status
      tags: [Session]
      responses:
        '200':
          description: Get session status
          content: { application/json: { schema: { type: object, additionalProperties: { type: string } } } }
"##,
    );
    let readme = &files["README.md"];
    assert!(readme.contains("\nclient.global_dispose()\n"), "{readme}");
    assert!(
        readme.contains("    await client.global_dispose()\n"),
        "{readme}"
    );
}

/// A component schema named for an error class the document raises is that
/// error's `{Name}Body`, and a body shared by several operations keeps it: the
/// forty-nine `400`s naming `BadRequestError` generate
/// `def __init__(self, body: BadRequestErrorBody, …)`.
#[test]
fn a_schema_named_for_a_raised_error_class_is_its_body() {
    let files = render(
        r##"openapi: 3.1.1
info: { title: opencode, version: 0.0.3 }
paths:
  /project/{projectID}:
    patch:
      operationId: project.update
      parameters: [{ name: projectID, in: path, required: true, schema: { type: string } }]
      responses:
        '200': { description: Updated project information, content: { application/json: { schema: { type: boolean } } } }
        '400':
          description: Bad request
          content: { application/json: { schema: { $ref: '#/components/schemas/BadRequestError' } } }
  /pty:
    post:
      operationId: pty.create
      responses:
        '200': { description: Created PTY session, content: { application/json: { schema: { type: boolean } } } }
        '400':
          description: Bad request
          content: { application/json: { schema: { $ref: '#/components/schemas/BadRequestError' } } }
components:
  schemas:
    BadRequestError:
      type: object
      properties:
        data: {}
        errors: { type: array, items: { type: object, propertyNames: { type: string }, additionalProperties: {} } }
        success: { type: boolean, const: false }
      required: [data, errors, success]
"##,
    );
    let error = &files["src/acme/errors/bad_request_error.py"];
    assert!(
        error.contains("from ..types.bad_request_error_body import BadRequestErrorBody"),
        "{error}"
    );
    assert!(
        error.contains(
            "def __init__(self, body: BadRequestErrorBody, headers: typing.Optional[typing.Dict[str, str]] = None):"
        ),
        "{error}"
    );
    assert!(files["src/acme/types/bad_request_error_body.py"]
        .contains("class BadRequestErrorBody(UniversalBaseModel):"));
    assert!(!files.contains_key("src/acme/types/bad_request_error.py"));
}

/// `status` joins the properties Fern discriminates a `$ref`-only union on:
/// `ToolState` is an `anyOf` of four schemas each requiring a `const` `status`.
#[test]
fn a_required_const_status_discriminates_a_ref_union() {
    let files = render(
        r##"openapi: 3.1.1
info: { title: opencode, version: 0.0.3 }
paths:
  /tool:
    get:
      operationId: tool.state
      responses:
        '200': { description: ok, content: { application/json: { schema: { $ref: '#/components/schemas/ToolState' } } } }
components:
  schemas:
    ToolStatePending:
      type: object
      properties:
        status: { type: string, const: pending }
        input: { type: object, propertyNames: { type: string }, additionalProperties: {} }
        raw: { type: string }
      required: [status, input, raw]
    ToolStateRunning:
      type: object
      properties:
        status: { type: string, const: running }
        input: { type: object, propertyNames: { type: string }, additionalProperties: {} }
        title: { type: string }
      required: [status, input]
    ToolState:
      anyOf:
        - $ref: '#/components/schemas/ToolStatePending'
        - $ref: '#/components/schemas/ToolStateRunning'
"##,
    );
    let union = &files["src/acme/types/tool_state.py"];
    assert!(union.contains("class ToolState_Pending(UniversalBaseModel):\n    status: typing.Literal[\"pending\"] = \"pending\""), "{union}");
    assert!(
        union.contains("class ToolState_Running(UniversalBaseModel):"),
        "{union}"
    );
}

/// A union member that is a map of inline objects names its value
/// `{Variant}Value`: `Config.lsp` is `false` or a map of two objects, and Fern
/// generates `ConfigLsp = typing.Union[bool, typing.Dict[str, ConfigLspOneValue]]`
/// over `ConfigLspOneValue = typing.Union[ConfigLspOneValueZero, ConfigLspOneValueCommand]`.
#[test]
fn a_union_member_map_names_its_value() {
    let files = render(
        r##"openapi: 3.1.1
info: { title: opencode, version: 0.0.3 }
paths:
  /config:
    get:
      operationId: config.get
      responses:
        '200': { description: Get config info, content: { application/json: { schema: { $ref: '#/components/schemas/Config' } } } }
components:
  schemas:
    Config:
      type: object
      properties:
        lsp:
          anyOf:
            - { type: boolean, const: false }
            - type: object
              propertyNames: { type: string }
              additionalProperties:
                anyOf:
                  - type: object
                    properties: { disabled: { type: boolean, const: true } }
                    required: [disabled]
                  - type: object
                    properties:
                      command: { type: array, items: { type: string } }
                      extensions: { type: array, items: { type: string } }
                      disabled: { type: boolean }
                    required: [command]
"##,
    );
    let lsp = &files["src/acme/types/config_lsp.py"];
    assert!(
        lsp.contains("ConfigLsp = typing.Union[bool, typing.Dict[str, ConfigLspOneValue]]"),
        "{lsp}"
    );
    let value = &files["src/acme/types/config_lsp_one_value.py"];
    assert!(
        value.contains("typing.Union[ConfigLspOneValueZero, ConfigLspOneValueCommand]"),
        "{value}"
    );
}

/// A union of one schema written twice is that schema: `Command.template` is
/// `anyOf: [string, string]` and Fern types it `str`.
#[test]
fn a_union_of_one_schema_written_twice_is_that_schema() {
    let files = render(
        r##"openapi: 3.1.1
info: { title: opencode, version: 0.0.3 }
paths:
  /command:
    get:
      operationId: command.list
      responses:
        '200': { description: List of commands, content: { application/json: { schema: { type: array, items: { $ref: '#/components/schemas/Command' } } } } }
components:
  schemas:
    Command:
      type: object
      properties:
        name: { type: string }
        template: { anyOf: [{ type: string }, { type: string }] }
      required: [name, template]
"##,
    );
    let command = &files["src/acme/types/command.py"];
    assert!(command.contains("    template: str\n"), "{command}");
    assert!(!files.contains_key("src/acme/types/command_template.py"));
}

/// A hoisted model's map of inline objects names its value: `provider.list`
/// answers `all` items whose `models` is `Dict[str, ProviderListResponseAllItemModelsValue]`.
#[test]
fn a_hoisted_models_map_of_inline_objects_names_its_value() {
    let files = render(
        r##"openapi: 3.1.1
info: { title: opencode, version: 0.0.3 }
paths:
  /provider:
    get:
      operationId: provider.list
      responses:
        '200':
          description: List of providers
          content:
            application/json:
              schema:
                type: object
                properties:
                  all:
                    type: array
                    items:
                      type: object
                      properties:
                        id: { type: string }
                        models:
                          type: object
                          propertyNames: { type: string }
                          additionalProperties:
                            type: object
                            properties: { id: { type: string }, name: { type: string } }
                            required: [id, name]
                      required: [id, models]
                required: [all]
"##,
    );
    let item = &files["src/acme/types/provider_list_response_all_item.py"];
    assert!(
        item.contains("    models: typing.Dict[str, ProviderListResponseAllItemModelsValue]\n"),
        "{item}"
    );
    assert!(
        files["src/acme/types/provider_list_response_all_item_models_value.py"]
            .contains("class ProviderListResponseAllItemModelsValue(UniversalBaseModel):")
    );
}

/// A query parameter beside a body keeps the `content-type` header:
/// `config.update` rides `directory` and sends it, while `global.config.update`
/// posts the same `Config` with no parameter and leaves it to httpx.
#[test]
fn a_query_parameter_beside_a_body_keeps_the_content_type_header() {
    let files = render(
        r##"openapi: 3.1.1
info: { title: opencode, version: 0.0.3 }
paths:
  /global/config:
    patch:
      operationId: global.config.update
      requestBody: { content: { application/json: { schema: { $ref: '#/components/schemas/Config' } } } }
      responses:
        '200': { description: Successfully updated global config, content: { application/json: { schema: { $ref: '#/components/schemas/Config' } } } }
  /config:
    patch:
      operationId: config.update
      parameters: [{ in: query, name: directory, schema: { type: string } }]
      requestBody: { content: { application/json: { schema: { $ref: '#/components/schemas/Config' } } } }
      responses:
        '200': { description: Successfully updated config, content: { application/json: { schema: { $ref: '#/components/schemas/Config' } } } }
components:
  schemas:
    Config:
      type: object
      properties: { theme: { type: string }, username: { type: string } }
"##,
    );
    let raw = &files["src/acme/raw_client.py"];
    let method = |name: &str| {
        let start = raw.find(&format!("    def {name}(")).expect(name);
        let rest = &raw[start..];
        rest[..rest[1..]
            .find("\n    def ")
            .map_or(rest.len(), |end| end + 1)]
            .to_string()
    };
    assert!(
        method("config_update").contains("\"content-type\": \"application/json\""),
        "{raw}"
    );
    assert!(
        !method("global_config_update").contains("\"content-type\""),
        "{raw}"
    );
}

/// Deep Search's `bag_key` path parameter is `{title: Bag Key}`, a schema with no
/// type, and its golden documents the endpoint by the other example writer: the
/// parameter by its own name and the free-form `{type: object}` body as one
/// `"string"` entry. The same body beside a typed path parameter keeps
/// `{"key": "value"}`. A query parameter whose schema declares no type is text,
/// while `anyOf: [{}, null]` stays `Optional[Any]`.
#[test]
fn an_untyped_path_parameter_examples_a_free_form_body_as_one_string_entry() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Deep Search (DS) API, version: 3.0.0 }
paths:
  /backend/project/{proj_key}/bags/{bag_key}:
    patch:
      tags: [Knowledge Graphs]
      operationId: update_project_knowledge_graph_metadata
      parameters:
        - { name: bag_key, in: path, required: true, schema: { title: Bag Key } }
        - { name: proj_key, in: path, required: true, schema: { type: string, title: Proj Key } }
      requestBody:
        required: true
        content: { application/json: { schema: { type: object, title: Data } } }
      responses:
        '200': { description: Successful Response, content: { application/json: { schema: { type: object } } } }
  /backend/project/{proj_key}/bags:
    get:
      tags: [Knowledge Graphs]
      operationId: backend_list_project_kgs
      parameters:
        - { name: proj_key, in: path, required: true, schema: { type: string, title: Proj Key } }
        - { name: term, in: query, required: false, schema: { title: Term } }
      responses:
        '200': { description: Successful Response, content: { application/json: { schema: { type: array, items: { type: object } } } } }
    post:
      tags: [Knowledge Graphs]
      operationId: create_project_knowledge_graph
      parameters:
        - { name: proj_key, in: path, required: true, schema: { type: string, title: Proj Key } }
      requestBody:
        required: true
        content: { application/json: { schema: { type: object, title: Data } } }
      responses:
        '200': { description: Successful Response, content: { application/json: { schema: { type: object } } } }
  /project/public/bags:
    get:
      tags: [Knowledge Graphs]
      operationId: list_public_knowledge_graphs
      parameters:
        - { name: term, in: query, required: false, schema: { anyOf: [{}, { type: 'null' }], title: Term } }
      responses:
        '200': { description: Successful Response, content: { application/json: { schema: { type: array, items: { type: object } } } } }
"##,
    );
    let client = &files["src/acme/knowledge_graphs/client.py"];
    let flat = client.split_whitespace().collect::<Vec<_>>().join(" ");
    assert!(
        flat.contains(
            "update_project_knowledge_graph_metadata( proj_key=\"proj_key\", bag_key=\"bag_key\", request={\"string\": {\"key\": \"value\"}}, )"
        ),
        "{client}"
    );
    assert!(
        flat.contains(
            "create_project_knowledge_graph( proj_key=\"proj_key\", request={\"key\": \"value\"}, )"
        ),
        "{client}"
    );
    assert!(
        flat.contains("term: typing.Optional[str] = None"),
        "{client}"
    );
    assert!(
        flat.contains("term: typing.Optional[typing.Any] = None"),
        "{client}"
    );
    let reference = files["reference.md"]
        .split_whitespace()
        .collect::<Vec<_>>()
        .join(" ");
    assert!(
        reference.contains("bag_key=\"bag_key\", request={ \"string\": {\"key\": \"value\"} },"),
        "{reference}"
    );
}

/// A nullable map whose value is an inline union names that value
/// `{Owner}{Prop}Value`, as the non-nullable map does: Deep Search's
/// `ProjectDataIndexWithStatus.record_properties` is `anyOf` [a map of `anyOf`
/// two `$ref`s, `null`] and its golden generates
/// `Dict[str, Optional[ProjectDataIndexWithStatusRecordPropertiesValue]]`.
#[test]
fn a_nullable_map_of_an_inline_union_names_its_value() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Deep Search (DS) API, version: 3.0.0 }
paths:
  /indices:
    get:
      operationId: get_index
      responses:
        '200': { description: ok, content: { application/json: { schema: { $ref: '#/components/schemas/ProjectDataIndexWithStatus' } } } }
components:
  schemas:
    ProjectDataIndexWithStatus:
      type: object
      properties:
        record_properties:
          anyOf:
            - type: object
              additionalProperties:
                anyOf:
                  - $ref: '#/components/schemas/ElasticIndexPropertyPrimitive'
                  - $ref: '#/components/schemas/ElasticIndexPropertyObject'
            - type: 'null'
          title: Record Properties
    ElasticIndexPropertyPrimitive:
      type: object
      properties: { type: { type: string } }
      required: [type]
    ElasticIndexPropertyObject:
      type: object
      properties:
        properties:
          type: object
          additionalProperties: { $ref: '#/components/schemas/ElasticIndexPropertyPrimitive' }
      required: [properties]
"##,
    );
    let model = files["src/acme/types/project_data_index_with_status.py"]
        .split_whitespace()
        .collect::<Vec<_>>()
        .join(" ");
    assert!(
        model.contains(
            "record_properties: typing.Optional[ typing.Dict[str, typing.Optional[ProjectDataIndexWithStatusRecordPropertiesValue]] ]"
        ),
        "{model}"
    );
    let value = &files["src/acme/types/project_data_index_with_status_record_properties_value.py"];
    let value = value.split_whitespace().collect::<Vec<_>>().join(" ");
    assert!(
        value.contains(
            "ProjectDataIndexWithStatusRecordPropertiesValue = typing.Union[ ElasticIndexPropertyPrimitive, ElasticIndexPropertyObject ]"
        ),
        "{value}"
    );
}

/// A union member that is a map of an inline object names that object
/// `{Variant}Value` and generates it as a model: OpenCodeUI's `Config.formatter`
/// is `anyOf: [false, {additionalProperties: {an object}}]` and its golden
/// generates `Union[bool, Dict[str, ConfigFormatterOneValue]]` over the model
/// `ConfigFormatterOneValue`.
#[test]
fn a_union_member_map_of_an_inline_object_names_its_value_model() {
    let files = render(
        r##"openapi: 3.1.1
info: { title: opencode, version: 0.0.3 }
paths:
  /config:
    get:
      operationId: config.get
      responses:
        '200': { description: Get config info, content: { application/json: { schema: { $ref: '#/components/schemas/Config' } } } }
components:
  schemas:
    Config:
      type: object
      properties:
        formatter:
          anyOf:
            - { type: boolean, const: false }
            - type: object
              propertyNames: { type: string }
              additionalProperties:
                type: object
                properties:
                  disabled: { type: boolean }
                  command: { type: array, items: { type: string } }
                  environment: { type: object, propertyNames: { type: string }, additionalProperties: { type: string } }
                  extensions: { type: array, items: { type: string } }
"##,
    );
    let formatter = &files["src/acme/types/config_formatter.py"];
    assert!(
        formatter.contains(
            "ConfigFormatter = typing.Union[bool, typing.Dict[str, ConfigFormatterOneValue]]"
        ),
        "{formatter}"
    );
    let value = &files["src/acme/types/config_formatter_one_value.py"];
    assert!(
        value.contains("class ConfigFormatterOneValue(UniversalBaseModel):"),
        "{value}"
    );
    assert!(
        value.contains("environment: typing.Optional[typing.Dict[str, str]] = None"),
        "{value}"
    );
}

/// The `{Name}Body` rename reaches every pointer at the schema, a discriminator
/// mapping's included, and leaves every other schema's pointers alone: a union
/// whose mapping names the raised `NotFoundError` resolves that member through
/// `NotFoundErrorBody` (its hoisted `data` is `NotFoundErrorBodyData`), and no
/// `NotFoundError` model is generated beside the error class.
#[test]
fn a_raised_error_class_rename_follows_references_and_mappings() {
    let files = render(
        r##"openapi: 3.1.1
info: { title: opencode, version: 0.0.3 }
paths:
  /session/{sessionID}:
    get:
      operationId: session.get
      parameters: [{ name: sessionID, in: path, required: true, schema: { type: string } }]
      responses:
        '200': { description: Get session, content: { application/json: { schema: { $ref: '#/components/schemas/Event' } } } }
        '404':
          description: Not found
          content: { application/json: { schema: { $ref: '#/components/schemas/NotFoundError' } } }
components:
  schemas:
    Event:
      oneOf:
        - $ref: '#/components/schemas/NotFoundError'
        - $ref: '#/components/schemas/Session'
      discriminator:
        propertyName: name
        mapping:
          NotFoundError: '#/components/schemas/NotFoundError'
          Session: '#/components/schemas/Session'
    NotFoundError:
      type: object
      properties:
        name: { type: string, const: NotFoundError }
        data: { type: object, properties: { message: { type: string } }, required: [message] }
      required: [name, data]
    Session:
      type: object
      properties:
        name: { type: string, const: Session }
        time: { $ref: '#/components/schemas/SessionTime' }
      required: [name]
    SessionTime:
      type: object
      properties: { created: { type: number } }
"##,
    );
    let error = &files["src/acme/errors/not_found_error.py"];
    assert!(
        error.contains("from ..types.not_found_error_body import NotFoundErrorBody"),
        "{error}"
    );
    assert!(!files.contains_key("src/acme/types/not_found_error.py"));
    let event = &files["src/acme/types/event.py"];
    assert!(event.contains("data: NotFoundErrorBodyData"), "{event}");
    assert!(
        event.contains("typing.Union[Event_NotFoundError, Event_Session]"),
        "{event}"
    );
    let session = &files["src/acme/types/session.py"];
    assert!(
        session.contains("time: typing.Optional[SessionTime] = None"),
        "{session}"
    );
}

/// A `4XX`/`5XX` range response is an error class of its own, raised for any
/// status in the range after every concrete status, and carrying the actual
/// status; a component schema named for a range's class is renamed whether or
/// not the document declares that range (bunq's `ServerError` request body is
/// `ServerErrorBody`). Measured at Fern CLI 5.163.1 with fern-python-sdk 5.41.3.
#[test]
fn a_status_range_raises_its_own_error_class_with_the_actual_status() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Acme, version: 1.0.0 }
paths:
  /widgets:
    post:
      operationId: createWidget
      tags: [widgets]
      requestBody:
        required: true
        content: { application/json: { schema: { $ref: '#/components/schemas/ServerError' } } }
      responses:
        '200': { description: ok, content: { application/json: { schema: { type: string } } } }
        4xx:
          description: rejected
          content: { application/json: { schema: { $ref: '#/components/schemas/Problem' } } }
        '404': { description: missing }
components:
  schemas:
    Problem:
      type: object
      properties: { detail: { type: string } }
    ServerError:
      type: object
"##,
    );
    let range = &files["src/acme/errors/client_request_error.py"];
    assert!(
        range.contains("class ClientRequestError(ApiError):"),
        "{range}"
    );
    assert!(
        range.contains("status_code: typing.Optional[int] = None"),
        "{range}"
    );
    assert!(
        range.contains(
            "super().__init__(status_code=status_code if status_code is not None else 400, headers=headers, body=body)"
        ),
        "{range}"
    );
    let concrete = &files["src/acme/errors/not_found_error.py"];
    assert!(!concrete.contains("status_code: typing"), "{concrete}");

    let raw = &files["src/acme/widgets/raw_client.py"];
    let missing = raw.find("if _response.status_code == 404:").expect(raw);
    let rejected = raw
        .find("if 400 <= _response.status_code < 500:\n                raise ClientRequestError(")
        .expect(raw);
    assert!(missing < rejected, "{raw}");
    assert!(
        raw.contains("                    status_code=_response.status_code,\n                )"),
        "{raw}"
    );
    assert!(raw.contains("request: ServerErrorBody"), "{raw}");
    assert!(files.contains_key("src/acme/types/server_error_body.py"));
    assert!(!files.contains_key("src/acme/types/server_error.py"));
    assert!(!files.contains_key("src/acme/errors/server_error.py"));
}

/// Three TrueForge shapes in one document: a package that owns endpoints *and*
/// nests a sub-client, a one-member `oneOf` tagged by a single-valued `enum`,
/// and an ignored operation whose body schema nothing else references.
#[test]
fn a_nesting_package_with_its_own_body_orders_and_spaces_like_trueforge() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Forge, version: 1.0.0 }
paths:
  /internal/permissions:
    post:
      x-fern-sdk-group-name: [internal]
      x-fern-sdk-method-name: grant
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/Manifest" }
      responses: { "204": { description: "" } }
  /internal/metrics:
    get:
      x-fern-sdk-group-name: [internal, metrics]
      x-fern-sdk-method-name: list
      responses:
        "200":
          description: ""
          content: { application/json: { schema: { $ref: "#/components/schemas/Manifest" } } }
  /agents:
    get:
      x-fern-sdk-group-name: [agents]
      x-fern-sdk-method-name: list
      responses: { "204": { description: "" } }
  /catalogs/skills:
    get:
      x-fern-sdk-group-name: [catalogs, skills]
      x-fern-sdk-method-name: list
      responses: { "204": { description: "" } }
  /internal/import:
    post:
      x-fern-ignore: true
      requestBody:
        content:
          application/json:
            schema: { $ref: "#/components/schemas/ImportRequest" }
      responses: { "204": { description: "" } }
components:
  schemas:
    Manifest:
      oneOf:
        - type: object
          additionalProperties: false
          required: [type]
          properties:
            type: { type: string, enum: [parallel], description: Parallel provider. }
            note: { type: string }
    ImportRequest:
      type: object
      properties: { tenant: { type: string } }
"##,
    );
    // The one-member union is its member's own model, tagged by a plain enum. The
    // model is declared for the response that returns it: a body alone is spread into
    // the method's arguments (`docs/fern-measurements/bodies-responses/request-bodies-typed`,
    // `save_workspace`).
    let manifest = &files["src/acme/types/manifest.py"];
    assert!(
        manifest.contains("class Manifest(UniversalBaseModel):"),
        "{manifest}"
    );
    assert!(files.contains_key("src/acme/types/manifest_type.py"));
    // The ignored operation's schema stays in the type layer.
    assert!(files.contains_key("src/acme/types/import_request.py"));
    // `OMIT` follows the `TYPE_CHECKING` block after one blank line.
    let internal = &files["src/acme/internal/client.py"];
    assert!(internal.contains("type: ManifestType,"), "{internal}");
    assert!(
        internal.contains("MetricsClient\n\nOMIT = typing.cast(typing.Any, ...)"),
        "{internal}"
    );
    // Nested sub-clients follow every package that owns endpoints, by parent name.
    let reference = &files["reference.md"];
    let order: Vec<usize> = [
        "## Internal\n",
        "## Agents\n",
        "## Catalogs Skills\n",
        "## Internal Metrics\n",
    ]
    .iter()
    .map(|heading| {
        reference
            .find(heading)
            .unwrap_or_else(|| panic!("{heading}{reference}"))
    })
    .collect();
    assert!(
        order.windows(2).all(|pair| pair[0] < pair[1]),
        "{reference}"
    );
}

/// The Fergus shapes, each the way its fern-python-sdk 5.41.3 golden generates it.
#[test]
fn fergus_shaped_compositions_generate_like_fern() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Fergus, version: 1.0.0 }
paths:
  /customers:
    get:
      operationId: getCustomers
      tags: [customers]
      description: "Lists customers.\n    <ul>\n      <li>One. \n    "
      parameters:
        - in: query
          name: sortOrder
          schema:
            enum: [asc, desc]
            anyOf:
              - { type: string, enum: [asc] }
              - { type: string, enum: [desc] }
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Customer" }
  /enquiries:
    post:
      operationId: postEnquiries
      tags: [enquiries]
      requestBody:
        content:
          application/json:
            schema:
              type: object
              allOf:
                - type: object
                  required: [name]
                  properties:
                    name: { type: string }
                    city: { type: string }
                - type: object
                  required: [city]
                  properties:
                    city: { type: string }
      responses: { "204": { description: "" } }
  /contacts:
    post:
      operationId: postContacts
      tags: [contacts]
      requestBody:
        content:
          application/json:
            schema: { $ref: "#/components/schemas/ContactPayload" }
      responses: { "204": { description: "" } }
components:
  schemas:
    ContactPayload:
      type: object
      allOf:
        - allOf:
            - type: object
              required: [firstName]
              properties: { firstName: { type: string } }
            - type: object
              properties: { isMain: { type: boolean } }
        - type: object
          required: [email]
          properties: { email: { type: string } }
    Customer:
      type: object
      properties:
        dueDays:
          anyOf:
            - description: Days or a keyword.
              anyOf: [{ type: number }, { type: string }]
            - { type: "null" }
        contact:
          anyOf:
            - type: object
              properties: { firstName: { type: string } }
            - { type: "null" }
        sections:
          anyOf:
            - type: array
              items:
                type: object
                properties: { id: { type: number } }
            - { type: "null" }
        sectionIds:
          anyOf:
            - { type: array, items: { type: number } }
            - type: array
              items:
                type: object
                required: [value]
                properties: { value: { type: number } }
        summary:
          anyOf:
            - type: object
              properties:
                jobId: { type: number }
                quoteSummary: { type: object, properties: { total: { type: number } } }
            - type: object
              properties:
                jobId: { type: number }
"##,
    );
    // An enum-only composition with a sibling `enum`, Fergus's spelling, is that
    // enum to Fern, and tag-local like one; without the sibling an optional one
    // is a union in the package root.
    assert!(files.contains_key("src/acme/customers/types/get_customers_request_sort_order.py"));
    let customer = &files["src/acme/types/customer.py"];
    // The lone composition beside `null` is the alias itself, documented by it.
    assert!(files["src/acme/types/customer_due_days.py"].contains("typing.Union[float, str]"));
    assert!(customer.contains("Days or a keyword."), "{customer}");
    // An inline object beside `null` is a model named for the property, and so
    // is an inline array element beside `null`.
    assert!(
        customer.contains("typing.Optional[CustomerContact]"),
        "{customer}"
    );
    assert!(
        customer.contains("typing.Optional[typing.List[CustomerSectionsItem]]"),
        "{customer}"
    );
    // An array-of-objects variant is a list of a variant-named model.
    assert!(files["src/acme/types/customer_section_ids.py"]
        .contains("typing.List[CustomerSectionIdsOneItem]"));
    // Variant names follow Fern's unique-subtype rule.
    let summary = &files["src/acme/types/customer_summary.py"];
    assert!(
        summary.contains("CustomerSummaryQuoteSummary, CustomerSummaryOne"),
        "{summary}"
    );
    // A nested `allOf` flattens into one body, and an inline `allOf` body merges
    // its members, prefixing the property two of them declare.
    let contacts = &files["src/acme/contacts/raw_client.py"];
    assert!(
        contacts.contains("first_name: str,") && contacts.contains("is_main:"),
        "{contacts}"
    );
    assert!(
        contacts.contains("\"content-type\": \"application/json\""),
        "{contacts}"
    );
    let enquiries = &files["src/acme/enquiries/raw_client.py"];
    assert!(
        enquiries.contains("post_enquiries_request_city: str,"),
        "{enquiries}"
    );
    assert_eq!(enquiries.matches("\"city\":").count(), 2, "{enquiries}");
    // A trailing indentation-only line is a blank docstring line of its own.
    let customers = &files["src/acme/customers/raw_client.py"];
    assert!(
        customers.contains("<li>One.\n\n\n        Parameters"),
        "{customers}"
    );
}

/// The Groupe PSA shapes, each the way its fern-python-sdk 5.41.3 golden generates it.
#[test]
fn groupe_psa_shaped_documents_generate_like_fern() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Psa, version: 1.0.0 }
paths:
  /vehicles/{vid}:
    get:
      operationId: getVehicle
      tags: [vehicles]
      parameters:
        - { in: path, name: vid, required: true, schema: { type: string } }
        - { in: query, name: extension, schema: { $ref: "#/components/schemas/ExtensionType" } }
      responses:
        "200":
          description: OK
          content:
            application/json:
              schema: { allOf: [{ $ref: "#/components/schemas/Vehicle" }] }
  /callbacks:
    post:
      operationId: postCallback
      tags: [remote]
      requestBody:
        content:
          application/json:
            schema: { $ref: "#/components/schemas/RemoteSubscribe" }
      responses: { "200": { description: ok } }
  /callbacks/{cbid}:
    put:
      operationId: putCallback
      tags: [remote]
      parameters:
        - { in: path, name: cbid, required: true, schema: { type: string } }
      requestBody:
        content:
          application/json:
            schema: { $ref: "#/components/schemas/RemoteSubscribe" }
      responses: { "200": { description: ok } }
components:
  schemas:
    ExtensionType:
      type: array
      items: { type: string, enum: [odometer, fuel] }
    Vehicle:
      type: object
      description: "\nA vehicle.\n \n"
      required: [true]
      properties:
        "true": { type: boolean }
        accr: { type: string, enum: [On, false] }
        position: { allOf: [{ $ref: "#/components/schemas/Position" }, { description: Lost. }] }
    Position:
      allOf:
        - type: object
          title: Position
          properties: { lat: { type: number } }
    Telemetry:
      allOf:
        - { description: Telemetry data. }
        - { properties: { speed: { type: number } } }
    Alarm:
      type: object
      properties: { status: { type: string } }
    StatusAlarm:
      allOf:
        - { $ref: "#/components/schemas/Alarm" }
        - { description: The current alarm. }
    RemoteRef:
      type: object
      properties: { id: { type: string } }
    RemoteAction:
      allOf:
        - { $ref: "#/components/schemas/RemoteRef" }
        - type: object
          properties:
            id: { type: string }
            label: { type: string }
    Program:
      type: object
      properties:
        occurence:
          type: object
          required: [day]
          properties: { day: { type: array, items: { type: string } } }
    Entry:
      allOf:
        - { $ref: "#/components/schemas/Program" }
        - properties:
            occurence:
              type: object
              properties:
                day: { type: array, items: { type: string } }
                week: { type: string }
    Subscribe:
      type: object
      required: [callback]
      properties:
        callback: { type: object, properties: { url: { type: string } } }
    RemoteSubscribe:
      allOf:
        - { $ref: "#/components/schemas/Subscribe" }
        - type: object
          required: [kinds]
          properties:
            kinds: { type: array, items: { type: string, enum: [horn, lights] } }
            callback:
              type: object
              properties:
                hook: { allOf: [{ $ref: "#/components/schemas/Alarm" }, { properties: {} }] }
"##,
    );
    let vehicle = &files["src/acme/types/vehicle.py"];
    // A non-string `required` entry requires nothing; a mixed-kind enum is `str`.
    assert!(
        vehicle.contains("true: typing.Optional[bool] = None"),
        "{vehicle}"
    );
    assert!(
        vehicle.contains("accr: typing.Optional[str] = None"),
        "{vehicle}"
    );
    // An opening line break and an indentation-only last line both survive.
    assert!(
        vehicle.contains("\"\"\"\n\n    A vehicle.\n\n    \"\"\""),
        "{vehicle}"
    );
    // A target wrapping one `allOf` element loses the annotation's docs.
    assert!(!vehicle.contains("Lost."), "{vehicle}");
    assert!(!files["src/acme/types/vehicle_position.py"].contains("\"\"\""));
    // A short-circuited component keeps the merged description.
    assert!(files["src/acme/types/telemetry.py"].contains("Telemetry data."));
    // An annotated component `$ref` is a flat copy, not a subclass.
    let status_alarm = &files["src/acme/types/status_alarm.py"];
    assert!(
        status_alarm.contains("class StatusAlarm(UniversalBaseModel):"),
        "{status_alarm}"
    );
    // An optional restatement of a base property flattens rather than extends.
    assert!(files["src/acme/types/remote_action.py"]
        .contains("class RemoteAction(UniversalBaseModel):"));
    // A restatement takes the base's `required` with it.
    let occurence = &files["src/acme/types/entry_occurence.py"];
    assert!(occurence.contains("day: typing.List[str]\n"), "{occurence}");
    // An array component's enum element is a class of its own, and a query
    // `$ref` to it takes the allow-multiple shorthand.
    assert!(files.contains_key("src/acme/types/extension_type_item.py"));
    let vehicles = &files["src/acme/vehicles/raw_client.py"];
    assert!(
        vehicles.contains("typing.Union[ExtensionTypeItem, typing.Sequence[ExtensionTypeItem]]"),
        "{vehicles}"
    );
    // A lone-`allOf` response is its `$ref`.
    assert!(vehicles.contains("HttpResponse[Vehicle]"), "{vehicles}");
    // Fern's importer gives up on this body, so its fallback example builds
    // the list; at Fern 5.163.1 that fallback lists one item, as the
    // `groupe-psa` fern-python-sdk 5.41.3 golden's `set_fleet_vehicle_remote`
    // shows (`remote_types=[RemoteType.THERMAL_PRECONDITIONING]`).
    let remote = &files["src/acme/remote/client.py"];
    assert!(
        remote.contains("kinds=[RemoteSubscribeKindsItem.HORN],")
            && !remote.contains("RemoteSubscribeKindsItem.HORN, RemoteSubscribeKindsItem.HORN"),
        "{remote}"
    );
}

/// The Timely shapes: an empty-object union member and a property extending a
/// `$ref` with properties of its own.
#[test]
fn timely_shaped_objects_generate_like_fern() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Timely, version: 1.0.0 }
paths: {}
components:
  schemas:
    State:
      type: object
      properties: { id: { type: integer } }
    Project:
      type: object
      properties:
        cost:
          description: A cost or an empty object.
          anyOf:
            - type: object
              required: [amount]
              properties: { amount: { type: number } }
            - { type: object, properties: {} }
        state:
          type: object
          description: Workflow state.
          allOf: [{ $ref: "#/components/schemas/State" }]
          properties:
            name: { type: string }
"##,
    );
    assert!(files["src/acme/types/project_cost.py"].contains("ProjectCostOne"));
    assert!(files["src/acme/types/project_cost_one.py"]
        .contains("class ProjectCostOne(UniversalBaseModel):"));
    let project = &files["src/acme/types/project.py"];
    assert!(
        project.contains("state: typing.Optional[ProjectState]"),
        "{project}"
    );
    assert!(files["src/acme/types/project_state.py"].contains("Workflow state."));
}

/// The NextGen shapes: a Postman-exported URL as schema name and operationId, an
/// untyped request body, and a bare string body with a schema example.
#[test]
fn postman_exported_names_and_untyped_bodies_generate_like_fern() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: NextGen, version: 1.0.0 }
paths:
  /persons/{personId}/allergies:
    post:
      tags: [Allergies]
      operationId: "{{baseUrl}}/persons/:personId/allergies"
      parameters:
        - { in: path, name: personId, required: true, schema: { type: string } }
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/%7B%7BbaseUrl%7D%7D~1persons~1%3ApersonId~1allergiesRequest" }
      responses: { "200": { description: ok } }
  /persons/{personId}/documents:
    post:
      tags: [Documents]
      operationId: "{{baseUrl}}/persons/:personId/documents"
      parameters:
        - { in: path, name: personId, required: true, schema: { type: string } }
      requestBody:
        required: true
        content:
          application/json:
            schema: { type: string, example: "<string>" }
      responses: { "200": { description: ok } }
components:
  schemas:
    "{{baseUrl}}/persons/:personId-Request":
      type: object
      properties: { name: { type: string } }
"##,
    );
    assert!(files.contains_key("src/acme/types/base_url_persons_person_id_request.py"));
    let allergies = &files["src/acme/allergies/client.py"];
    assert!(
        allergies.contains("def base_url_persons_person_id_allergies("),
        "{allergies}"
    );
    assert!(allergies.contains("request: typing.Any,"), "{allergies}");
    let documents = &files["src/acme/documents/client.py"];
    assert!(documents.contains("request=\"<string>\","), "{documents}");
    // The untyped body's placeholder stays on one line in the README.
    let readme = &files["README.md"];
    assert!(
        readme.contains("    request={\"key\": \"value\"},\n"),
        "{readme}"
    );
}

/// The Auto Agent Protocol shapes: `$defs` pointers, a presence-constraint
/// `anyOf`, a narrowing restatement, and a one-pair dict argument in the README.
#[test]
fn auto_agent_protocol_shapes_generate_like_fern() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Aap, version: 1.0.0 }
paths:
  /message:
    post:
      operationId: sendMessage
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/Part" }
            example: { data: { type: "dealer.information.request" } }
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Detail" }
components:
  schemas:
    Part:
      type: object
      required: [data]
      properties:
        data: { type: object, additionalProperties: true }
    Dealer:
      type: object
      properties:
        rooftops: { type: array, items: { $ref: "#/components/schemas/Dealer/$defs/rooftop" } }
        bodies:
          $ref: "#/components/schemas/Dealer/$defs/term"
          description: Dropped with the pointer.
    Customer:
      type: object
      properties:
        contact: { type: string, enum: [email, phone] }
      anyOf: [{ required: [email] }, { required: [phone] }]
    Vehicle:
      type: object
      properties:
        condition: { type: string, enum: [new, used, fair], description: Combined vocabulary. }
    Detail:
      type: object
      properties:
        data:
          allOf:
            - { $ref: "#/components/schemas/Vehicle" }
            - { type: object, properties: { condition: { enum: [new, used] } } }
"##,
    );
    let dealer = &files["src/acme/types/dealer.py"];
    assert!(
        dealer.contains("rooftops: typing.Optional[typing.List[typing.Any]] = None"),
        "{dealer}"
    );
    assert!(!dealer.contains("Dropped with the pointer."), "{dealer}");
    assert!(files["src/acme/types/customer.py"].contains("Customer = typing.Union[typing.Any]"));
    assert!(files.contains_key("src/acme/types/customer_contact.py"));
    assert!(files["src/acme/types/detail_data_condition.py"].contains("Combined vocabulary."));
    let readme = &files["README.md"];
    assert!(
        readme.contains("    data={\n        \"type\": \"dealer.information.request\"\n    },"),
        "{readme}"
    );
}

/// Skool's `GET …/comments/` answers `$ref: SuccessResponse`, a component the
/// document never declares. Fern types the body `typing.Any` and guards an empty
/// response, and a written `{}` success schema in a 3.0 document is typed and
/// guarded the same: measured at Fern 5.20.0 (not re-measured at the certified
/// pair), the version does not gate the guard.
#[test]
fn an_undeclared_success_component_guards_the_empty_body_like_skool() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Skool, version: 1.0.0 }
paths:
  /comments:
    get:
      operationId: listComments
      tags: [posts]
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: { $ref: "#/components/schemas/SuccessResponse" }
  /likes:
    get:
      operationId: listLikes
      tags: [posts]
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: {}
components:
  schemas:
    ErrorResponse:
      type: object
      properties:
        error: { type: string }
"##,
    );
    let raw = &files["src/acme/posts/raw_client.py"];
    let comments = &raw[raw.find("def list_comments").expect(raw)..];
    let comments = &comments[..comments.find("def list_likes").expect(raw)];
    assert!(
        comments.contains("if _response is None or not _response.text.strip():"),
        "{raw}"
    );
    assert!(comments.contains("typing.Any"), "{raw}");
    let likes = &raw[raw.find("def list_likes").expect(raw)..];
    let likes = &likes[..likes.find("class AsyncRawPostsClient").expect(raw)];
    assert!(
        likes.contains("if _response is None or not _response.text.strip():"),
        "{raw}"
    );
    assert!(likes.contains("typing.Any"), "{raw}");
}

/// Spendesk's `request_access_token` posts a bare `type: object` and answers a
/// `$ref` to a component the document never declares. Fern's importer builds no
/// example for such an operation, and its IR fallback keys the map-to-unknown
/// body by the key type's sample.
#[test]
fn an_undeclared_success_component_falls_back_to_ferns_map_example_like_spendesk() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Spendesk, version: 1.0.0 }
paths:
  /oauth/token:
    post:
      operationId: requestAccessToken
      tags: [authentication]
      requestBody:
        required: true
        content:
          application/json:
            schema: { type: object }
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: { $ref: "#/components/schemas/ApiResponse" }
components:
  schemas:
    TokenResponse:
      type: object
      properties:
        access_token: { type: string }
"##,
    );
    let client = &files["src/acme/authentication/client.py"];
    assert!(
        client.contains("request={\"string\": {\"key\": \"value\"}},"),
        "{client}"
    );
    let reference = &files["reference.md"];
    assert!(
        reference.contains("    request={\n        \"string\": {\"key\": \"value\"}\n    },"),
        "{reference}"
    );
}

/// Billie Direct lists a `Production` and a `Sandbox` server. Fern names both,
/// so `environment.py` carries two members and the root client defaults to the
/// first.
#[test]
fn production_and_sandbox_servers_are_both_environments_like_billie() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Billie, version: 2.0.0 }
servers:
  - { url: "https://paella.billie.io/api/v2", description: Production }
  - { url: "https://paella-sandbox.billie.io/api/v2", description: Sandbox }
paths:
  /orders:
    get:
      operationId: listOrders
      responses:
        "200": { description: ok }
"##,
    );
    let environment = &files["src/acme/environment.py"];
    assert!(
        environment.contains(
            "    PRODUCTION = \"https://paella.billie.io/api/v2\"\n    SANDBOX = \"https://paella-sandbox.billie.io/api/v2\"\n"
        ),
        "{environment}"
    );
    assert!(files["src/acme/client.py"].contains("AcmeApiEnvironment.PRODUCTION"));
}

/// Outreach posts its `$ref` object bodies only under `application/vnd.api+json`.
/// Fern flattens each body into arguments, as it does a JSON one, and its header
/// names the vendor media type rather than `application/json`.
#[test]
fn a_vendor_json_body_sends_its_own_media_type_like_outreach() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Outreach, version: 2.0.0 }
paths:
  /accounts/{id}:
    patch:
      operationId: updateAccount
      tags: [accounts]
      parameters:
        - { name: id, in: path, required: true, schema: { type: integer } }
      requestBody:
        required: true
        content:
          application/vnd.api+json:
            schema: { $ref: "#/components/schemas/AccountUpdateRequest" }
      responses:
        "200": { description: ok }
components:
  schemas:
    AccountUpdateRequest:
      type: object
      properties:
        name: { type: string }
"##,
    );
    let raw = &files["src/acme/accounts/raw_client.py"];
    assert!(
        raw.contains("\"content-type\": \"application/vnd.api+json\","),
        "{raw}"
    );
    assert!(
        !raw.contains("\"content-type\": \"application/json\""),
        "{raw}"
    );
    assert!(files["src/acme/accounts/client.py"].contains("name: typing.Optional[str] = OMIT,"));
}

/// Tally's shapes: a `discriminator` that maps nothing over variants whose own
/// one-value tags name the union, enum values whose names collide, and an inline
/// response that restates an `allOf` parent's enum property as a plain string.
#[test]
fn tally_shapes_generate_like_fern() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Tally, version: 1.0.0 }
paths:
  /forms:
    get:
      operationId: listForms
      tags: [forms]
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: { type: array, items: { $ref: "#/components/schemas/Block" } }
  /users/me:
    get:
      operationId: getCurrentUser
      tags: [users]
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                type: object
                allOf: [{ $ref: "#/components/schemas/User" }]
                properties:
                  subscriptionPlan: { type: string }
components:
  schemas:
    Block:
      oneOf:
        - { $ref: "#/components/schemas/TextBlock" }
        - { $ref: "#/components/schemas/EmbedBlock" }
      discriminator: { propertyName: type }
    TextBlock:
      type: object
      required: [type, text]
      properties:
        type: { type: string, enum: [TEXT] }
        text: { type: string }
    EmbedBlock:
      type: object
      required: [type, kind]
      properties:
        type: { type: string, enum: [EMBED] }
        kind: { type: string, enum: [video, image, video/*, image/*] }
    User:
      type: object
      properties:
        id: { type: string }
        subscriptionPlan: { type: string, enum: [FREE, PRO] }
"##,
    );
    let text = &files["src/acme/types/text_block.py"];
    assert!(!text.contains("\n    type:"), "{text}");
    let kind = &files["src/acme/types/embed_block_kind.py"];
    assert!(
        kind.contains("    VIDEO = \"video\"\n    IMAGE = \"image\"\n"),
        "{kind}"
    );
    assert!(
        !kind.contains("video/*") && !kind.contains("image/*"),
        "{kind}"
    );
    let me = &files["src/acme/users/types/get_current_user_response.py"];
    assert!(
        me.contains("class GetCurrentUserResponse(UniversalBaseModel):"),
        "{me}"
    );
    let plan = me.find("subscription_plan:").expect(me);
    let id = me.find("    id: typing.Optional[str] = None").expect(me);
    assert!(plan < id, "{me}");
    assert!(!me.contains("UserSubscriptionPlan"), "{me}");
}

/// Cradl's union shapes:
/// - a list of lists of inline objects names its leaf one `Item` per level;
/// - a `$ref` member's sibling `nullable` is not read;
/// - a property's `nullable` array member keeps its `Optional`;
/// - a `nullable` closed empty object member is an optional map.
#[test]
fn cradl_union_members_generate_like_fern() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Cradl, version: 1.0.0 }
paths:
  /predictions:
    get:
      operationId: listPredictions
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Prediction" }
components:
  schemas:
    Prediction:
      type: object
      required: [predictions, truth]
      properties:
        truth:
          anyOf:
            - { $ref: "#/components/schemas/GroundTruthList", nullable: true }
            - { type: string }
        predictions:
          anyOf:
            - type: array
              nullable: true
              items:
                anyOf:
                  - type: object
                    additionalProperties: false
                    required: [label]
                    properties: { label: { type: string } }
                  - type: object
                    additionalProperties: false
                    required: [value]
                    properties: { value: { type: string } }
            - { type: object, additionalProperties: false, nullable: true }
    GroundTruthList:
      anyOf:
        - type: array
          items:
            type: object
            additionalProperties: false
            required: [label]
            properties: { label: { type: string } }
        - type: array
          items:
            type: array
            items:
              type: object
              required: [value]
              properties: { value: { type: string } }
"##,
    );
    let predictions = &files["src/acme/types/prediction_predictions.py"];
    assert!(
        predictions.contains("typing.Optional[typing.List[PredictionPredictionsZeroItem]]"),
        "{predictions}"
    );
    assert!(
        predictions.contains("typing.Optional[typing.Dict[str, typing.Any]]"),
        "{predictions}"
    );
    let truth = &files["src/acme/types/prediction_truth.py"];
    assert!(
        truth.contains("typing.Union[GroundTruthList, str]"),
        "{truth}"
    );
    assert!(files.contains_key("src/acme/types/ground_truth_list_one_item_item.py"));
}

/// Zulip's shapes, each checked against its fern-python-sdk 5.41.3 golden (corpus row 164).
#[test]
fn zulip_shapes_generate_like_fern() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Chat, version: 1.0.0 }
paths:
  /events:
    get:
      operationId: getEvents
      tags: [events]
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                allOf:
                  - { $ref: "#/components/schemas/JsonSuccessBase" }
                  - additionalProperties: false
                    properties:
                      result: {}
                      events:
                        type: array
                        items:
                          oneOf:
                            - type: object
                              additionalProperties: false
                              properties:
                                type:
                                  allOf:
                                    - { $ref: "#/components/schemas/EventTypeSchema" }
                                    - { enum: [alert_words] }
                                alert_words: { type: array, items: { type: string } }
                            - type: object
                              additionalProperties: false
                              properties:
                                type:
                                  allOf:
                                    - { $ref: "#/components/schemas/EventTypeSchema" }
                                    - { enum: [heartbeat] }
                      user_status:
                        type: object
                        additionalProperties:
                          allOf:
                            - { description: A user's status. }
                            - { $ref: "#/components/schemas/UserStatus" }
        "400":
          description: bad
          content:
            application/json:
              schema:
                oneOf:
                  - allOf:
                      - { $ref: "#/components/schemas/CodedError" }
                      - { description: The queue is gone. }
                  - allOf:
                      - { $ref: "#/components/schemas/CodedError" }
                      - { description: The queue is stale. }
        "429":
          description: slow down
          content:
            application/json:
              schema:
                oneOf:
                  - { $ref: "#/components/schemas/RateLimitedError" }
  /register:
    post:
      operationId: registerQueue
      tags: [events]
      requestBody:
        required: true
        content:
          application/x-www-form-urlencoded:
            schema:
              type: object
              required: [anchor]
              properties:
                narrow:
                  type: array
                  items:
                    oneOf:
                      - type: object
                        additionalProperties: false
                        required: [operator]
                        properties:
                          operator: { type: string }
                          negated: { type: boolean }
                      - { type: array, items: { type: string } }
                idle_queue_timeout:
                  oneOf:
                    - { type: integer }
                    - { type: string, enum: [mobile] }
                anchor:
                  allOf:
                    - { $ref: "#/components/schemas/Anchor" }
                    - { description: Where to start., example: "43" }
            encoding:
              narrow: { contentType: application/json }
      responses:
        "400":
          description: bad
          content:
            application/json:
              schema:
                oneOf:
                  - { $ref: "#/components/schemas/InvalidApiKeyError" }
                  - { $ref: "#/components/schemas/RateLimitedError" }
  /views/{fragment}:
    patch:
      operationId: editView
      tags: [views]
      parameters:
        - { name: fragment, in: path, required: true, schema: { type: string }, example: narrow/is/alerted }
      requestBody:
        required: true
        content:
          application/x-www-form-urlencoded:
            schema:
              type: object
              properties:
                is_pinned: { type: boolean }
                name: { type: string }
              anyOf:
                - { required: [is_pinned] }
                - { required: [name] }
      responses:
        "200": { description: ok }
components:
  schemas:
    JsonSuccessBase:
      type: object
      properties:
        result: { type: string }
    EventTypeSchema: { type: string, description: The event's type. }
    Anchor: { type: string }
    UserStatus:
      type: object
      properties:
        away: { type: boolean }
    ProfileData: { type: object, description: Free-form data., example: { python: { text: Python } } }
    CodedErrorBase:
      allOf:
        - { $ref: "#/components/schemas/JsonResponseBase" }
        - required: [code]
          properties:
            code: { type: string, description: A string that identifies the error. }
    JsonResponseBase:
      type: object
      properties:
        result: { type: string }
    CodedError:
      allOf:
        - { $ref: "#/components/schemas/CodedErrorBase" }
        - additionalProperties: false
          properties:
            result: {}
            code: {}
    InvalidApiKeyError:
      allOf:
        - { $ref: "#/components/schemas/CodedError" }
        - { description: The API key is invalid. }
    RateLimitedError:
      allOf:
        - { $ref: "#/components/schemas/CodedError" }
        - { description: Too many requests. }
"##,
    );
    // An `allOf` narrowing a string `$ref` to one value is an enum documented by
    // the reference, and the field keeps that description.
    let alert_type =
        &files["src/acme/events/types/get_events_response_events_item_alert_words_type.py"];
    assert!(
        alert_type.contains("class GetEventsResponseEventsItemAlertWordsType(enum.StrEnum):"),
        "{alert_type}"
    );
    assert!(alert_type.contains("The event's type."), "{alert_type}");
    // A map value annotating an object `$ref` is a flat copy.
    let status = &files["src/acme/events/types/get_events_response_user_status_value.py"];
    assert!(
        status.contains("class GetEventsResponseUserStatusValue(UniversalBaseModel):"),
        "{status}"
    );
    assert!(status.contains("A user's status."), "{status}");
    // An annotated `$ref` to a composed target is a flat copy, and an empty
    // restatement over a property the parent declares inside its own `allOf`
    // stays an undocumented unknown. At Fern CLI 5.163.1 it keeps the base's
    // `required`: the `zulip` fern-python-sdk 5.41.3 golden's
    // `InvalidApiKeyError` declares `code: typing.Any` (5.20.0 had it optional),
    // while `result`, which no `required` names here, stays optional.
    let invalid = &files["src/acme/types/invalid_api_key_error.py"];
    assert!(
        invalid.contains("class InvalidApiKeyError(UniversalBaseModel):"),
        "{invalid}"
    );
    assert!(
        invalid.contains("    code: typing.Any\n")
            && invalid.contains("    result: typing.Optional[typing.Any] = None\n")
            && !invalid.contains("identifies the error"),
        "{invalid}"
    );
    // Error bodies: the last declaration of a status wins, an earlier `oneOf`
    // leaves its variant models behind, and a one-member `oneOf` is its member.
    // At Fern CLI 5.163.1 the earlier `oneOf`'s two annotated `CodedError`s
    // compare alike, so only its last survives, under its own index — as the
    // `zulip` fern-python-sdk 5.41.3 golden declares only
    // `BadRequestErrorBodyThree` for `/users/me/avatar`'s four annotated
    // `CodedError`s.
    assert!(files["src/acme/types/bad_request_error_body.py"]
        .contains("BadRequestErrorBody = typing.Union[InvalidApiKeyError, RateLimitedError]"));
    assert!(files["src/acme/types/bad_request_error_body_one.py"].contains("The queue is stale."));
    assert!(!files.contains_key("src/acme/types/bad_request_error_body_zero.py"));
    assert!(files["src/acme/errors/too_many_requests_error.py"].contains("body: RateLimitedError,"));
    // A bare object component is a map whatever its example.
    assert!(files["src/acme/types/profile_data.py"]
        .contains("ProfileData = typing.Dict[str, typing.Any]"));
    // Array-item and form unions hoist an untitled object and a string enum.
    assert!(
        files["src/acme/events/types/register_queue_request_narrow_item.py"]
            .contains("typing.Union[RegisterQueueRequestNarrowItemNegated, typing.List[str]]")
    );
    assert!(
        files["src/acme/events/types/register_queue_request_idle_queue_timeout.py"]
            .contains("typing.Union[int, RegisterQueueRequestIdleQueueTimeoutOne]")
    );
    // A urlencoded body ignores a part's `contentType`, documents and examples
    // an annotated field from its annotation.
    let events_raw = &files["src/acme/events/raw_client.py"];
    assert!(!events_raw.contains("with_content_type"), "{events_raw}");
    assert!(
        events_raw.contains("            Where to start."),
        "{events_raw}"
    );
    assert!(files["src/acme/events/client.py"].contains(r#"anchor="43","#));
    // A urlencoded union body is one `request` sent through `data=`, and without an
    // importer example the path parameter passes its name.
    let views_raw = &files["src/acme/views/raw_client.py"];
    assert!(
        views_raw.contains("data=convert_and_respect_annotation_metadata("),
        "{views_raw}"
    );
    assert!(files["src/acme/views/types/edit_view_request_body.py"]
        .contains("EditViewRequestBody = typing.Union[typing.Any]"));
    assert!(files["src/acme/views/client.py"].contains(r#"fragment="fragment","#));
}

/// Zulip's model shapes (corpus row 164): restatements measured against the
/// parent without its `required`, an empty restatement taking the parent's
/// inline property, an `allOf` property's docstring, and a list-of-models form
/// example.
#[test]
fn zulip_model_restatements_generate_like_fern() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: Chat, version: 1.0.0 }
paths:
  /channels:
    get:
      operationId: getChannels
      tags: [channels]
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: { $ref: "#/components/schemas/BasicChannel" }
  /message:
    get:
      operationId: getMessage
      tags: [messages]
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    description: The message.
                    allOf:
                      - { $ref: "#/components/schemas/MessagesBase" }
                      - additionalProperties: false
                        properties:
                          id: {}
                          reaction_type: {}
                          display_recipient: {}
  /subscriptions:
    post:
      operationId: updateSubscriptions
      tags: [channels]
      requestBody:
        required: true
        content:
          application/x-www-form-urlencoded:
            schema:
              type: object
              required: [subscription_data]
              properties:
                subscription_data:
                  type: array
                  items:
                    type: object
                    additionalProperties: false
                    required: [stream_id, value]
                    properties:
                      stream_id: { type: integer }
                      value: { type: boolean }
                  example: [{ stream_id: 1, value: true }, { stream_id: 3, value: false }]
      responses:
        "200": { description: ok }
components:
  schemas:
    BasicChannelBase:
      type: object
      properties:
        stream_id: { type: integer, description: The channel ID. }
        creator_id: { type: integer, nullable: true, description: Who made it. }
    BasicChannel:
      allOf:
        - { $ref: "#/components/schemas/BasicChannelBase" }
        - additionalProperties: false
          required: [stream_id, creator_id]
          properties:
            stream_id: {}
            creator_id: { nullable: true }
            weekly_traffic: { type: integer, nullable: true }
    MessagesBase:
      type: object
      properties:
        id: { type: integer }
        reaction_type: { type: string, enum: [unicode_emoji, realm_emoji] }
        display_recipient:
          oneOf:
            - { type: string }
            - type: array
              items:
                type: object
                additionalProperties: false
                properties:
                  id: { type: integer }
"##,
    );
    // At Fern CLI 5.163.1 a restatement keeps the base's field order and takes
    // the restatement's `required`: `stream_id` is first and required, the
    // nullable `creator_id` keeps its base position, and the restatement's own
    // `weekly_traffic` follows — the `zulip` fern-python-sdk 5.41.3 golden's
    // `BasicChannel` opens `stream_id: int = pydantic.Field()` and ends with
    // `stream_weekly_traffic`.
    let channel = &files["src/acme/types/basic_channel.py"];
    let stream = channel
        .find("    stream_id: int = pydantic.Field()")
        .expect(channel);
    let creator = channel
        .find("    creator_id: typing.Optional[int]")
        .expect(channel);
    let traffic = channel.find("    weekly_traffic:").expect(channel);
    assert!(stream < creator && creator < traffic, "{channel}");
    assert!(channel.contains("The channel ID."), "{channel}");
    // The message keeps its own description and the parent's union.
    let message = &files["src/acme/messages/types/get_message_response_message.py"];
    assert!(message.contains("    The message.\n"), "{message}");
    assert!(
        message.contains(
            "display_recipient: typing.Optional[GetMessageResponseMessageDisplayRecipient] = None"
        ),
        "{message}"
    );
    // A list-of-models example keeps each item, `true` included.
    let client = &files["src/acme/channels/client.py"];
    assert!(
        client.contains("                    stream_id=3,\n                    value=False,"),
        "{client}"
    );
}

/// A model that overrides one composed base inlines only that base, and keeps
/// extending the base's untouched parent and its other untouched bases — the
/// shape of the Vonage Messages API's SMS channel, which Fern generates as
/// `class SendMessageRequestZero(ChannelOptionsSms, BaseMessageType)`.
#[test]
fn an_overriding_model_inlines_only_the_base_it_overrides() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Messages, version: 1.0.0 }
paths:
  /messages:
    post:
      operationId: sendMessage
      requestBody:
        required: true
        content: { application/json: { schema: { $ref: '#/components/schemas/SmsMessage' } } }
      responses:
        '200':
          description: sent
          content: { application/json: { schema: { $ref: '#/components/schemas/SmsMessage' } } }
components:
  schemas:
    BaseMessageType:
      type: object
      required: [message_type]
      properties:
        message_type: { type: string }
        to: { type: string }
    Text:
      allOf:
        - $ref: '#/components/schemas/BaseMessageType'
        - type: object
          properties:
            text: { type: string, description: The text of the message. }
    ChannelOptionsSms:
      type: object
      properties:
        channel: { type: string }
    SmsMessage:
      allOf:
        - $ref: '#/components/schemas/Text'
        - type: object
          required: [text]
          properties:
            text: { type: string }
        - $ref: '#/components/schemas/ChannelOptionsSms'
"#,
    );
    // `Text` is inlined for the `text` it restates; its parent `BaseMessageType`
    // is extended in its place, after the untouched `ChannelOptionsSms`.
    let sms = &files["src/acme/types/sms_message.py"];
    assert!(
        sms.contains(
            "class SmsMessage(ChannelOptionsSms, BaseMessageType):\n    text: str = pydantic.Field()"
        ),
        "{sms}"
    );
    assert!(!sms.contains("    message_type:"), "{sms}");
    assert!(!sms.contains("    channel:"), "{sms}");
}

/// A lone `204` is the typed success and keeps its declared type rather than
/// becoming optional: Fergus's `postDisconnect`, a lone `204` declaring
/// `{type: object}`, returns `Dict[str, Any]` in Fern's golden.
#[test]
fn a_lone_204_keeps_its_declared_type() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Disconnect, version: 1.0.0 }
paths:
  /disconnect:
    post:
      operationId: postDisconnect
      responses:
        '204':
          description: disconnected
          content: { application/json: { schema: { type: object } } }
"#,
    );
    let client = &files["src/acme/client.py"];
    assert!(
        client.contains(
            "def post_disconnect(\n        self, *, request_options: typing.Optional[RequestOptions] = None\n    ) -> typing.Dict[str, typing.Any]:"
        ),
        "{client}"
    );
    assert!(
        !client.contains("typing.Optional[typing.Dict[str, typing.Any]]"),
        "{client}"
    );
}

/// Palo Alto's `code/Technologies.json` (corpus row 220) writes `"servers": null`;
/// Fern generates it as a document declaring no servers, so crozier reads the
/// `null` as the absent key rather than refusing the document.
#[test]
fn a_null_servers_list_reads_as_no_servers() {
    let files = render(
        r#"{"openapi": "3.0.0", "info": {"title": "Technologies", "version": "Latest"},
"servers": null,
"paths": {"/code/api/v1/ci-inventory": {"get": {"operationId": "getCiInventory",
  "responses": {"200": {"description": "ok", "content": {"application/json": {"schema": {"type": "string"}}}}}}}}}"#,
    );
    let client = &files["src/acme/client.py"];
    assert!(client.contains("def get_ci_inventory("), "{client}");
    assert!(client.contains("base_url: str"), "{client}");
}

/// Fragments of `vfarcic/dot-ai`'s `schema/openapi.json` (corpus row 219), with the
/// bytes its fern-python-sdk 5.41.3 golden holds: a `Dict[str, Any]` field whose
/// media example is `{}` is exampled `{"key": "value"}`, as an empty array is
/// synthesized; and a client built with neither auth nor a base URL — the document
/// declares a server — is constructed on one line in the README's streaming
/// section.
#[test]
fn dot_ai_empty_map_examples_and_an_argument_free_client() {
    let files = render(
        r#"openapi: 3.0.0
info: { title: DevOps AI Toolkit REST API, version: 2.3.1 }
servers: [{ url: 'https://example.com' }]
paths:
  /api/v1/tools/manageKnowledge:
    post:
      tags: [knowledge]
      operationId: manageKnowledge
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: '#/components/schemas/manageKnowledgeRequest' }
            example: { operation: ingest, metadata: {} }
      responses: { '200': { description: ok } }
  /api/v1/events:
    get:
      tags: [mcp-protocol]
      operationId: openMcpSseStream
      responses:
        '200':
          description: stream
          content: { text/event-stream: { schema: { type: string } } }
components:
  schemas:
    manageKnowledgeRequest:
      type: object
      required: [operation]
      properties:
        operation: { type: string }
        metadata:
          type: object
          propertyNames: { type: string }
          additionalProperties: {}
"#,
    );
    let knowledge = &files["src/acme/knowledge/client.py"];
    assert!(
        knowledge.contains("metadata={\"key\": \"value\"},"),
        "{knowledge}"
    );
    let readme = &files["README.md"];
    assert!(
        readme.contains("client = AcmeApi()\n\nclient.mcp_protocol.open_mcp_sse_stream()"),
        "{readme}"
    );
}

/// Fragments of Vellum's gateway (corpus row 218): Fern's `getEndpointLocation`
/// strips a tag's words from an operationId they prefix, so
/// `credential_requests_peek` under `credential-requests` is `peek`; and a
/// property that is an inline-object array beside `null` hoists its element as a
/// bare array property does.
#[test]
fn vellum_tag_word_prefixes_and_nullable_array_elements() {
    let files = render(
        r#"openapi: 3.1.0
info: { title: Vellum Gateway API, version: 0.11.8 }
paths:
  /v1/credential-requests/peek:
    post:
      tags: [credential-requests]
      operationId: credential_requests_peek
      responses: { '200': { description: ok } }
  /v1/trust-rules/suggest:
    post:
      tags: [trust-rules]
      operationId: trust_rule_suggest
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema:
                type: object
                properties:
                  suggestion:
                    type: object
                    properties:
                      directoryScopeOptions:
                        anyOf:
                          - type: array
                            items:
                              type: object
                              properties: { scope: { type: string }, label: { type: string } }
                              required: [scope, label]
                              additionalProperties: false
                          - type: 'null'
"#,
    );
    assert!(
        files["src/acme/credential_requests/client.py"].contains("    def peek(self, *,"),
        "{}",
        files["src/acme/credential_requests/client.py"]
    );
    let suggestion = &files["src/acme/trust_rules/types/trust_rule_suggest_response_suggestion.py"];
    assert!(
        suggestion.contains(
            "typing.Optional[typing.List[TrustRuleSuggestResponseSuggestionDirectoryScopeOptionsItem]]"
        ),
        "{suggestion}"
    );
}

/// Fragments of marimo's `frontend/plugins.openapi.yaml` (corpus row 221), each
/// assertion a line of its fern-python-sdk 5.41.3 golden:
/// - a `type: "null"` component is `Optional[Any]`; reading it returns it
///   optionally, and writing it takes an optional request with no example argument,
///   documented optional in `reference.md`; crozier sends the required body as
///   the JSON `null` it must be, where the golden sends none (the
///   `required-null-json-body` departure);
/// - a `$ref` to a `{}` component is one required request, and a 3.1 response
///   naming it guards the empty body;
/// - a propertyless model that is the operation's only input is documented as
///   `request` although the method takes nothing;
/// - a response naming a `type: [string, "null"]` component is optional;
/// - `Union[float, <one-const enum>]` is exampled by the enum's member;
/// - a union whose members tag `type` with an optional `const` is discriminated;
/// - a nullable map's nullability reaches a map nested as its value;
/// - a required `{}` property fails the importer's request example, so the
///   fallback's two-item lists show.
#[test]
fn marimo_plugins_null_unknown_and_propertyless_components() {
    let files = render(
        r#"openapi: 3.1.0
info: { title: marimo plugin contracts, version: 1.0.0 }
paths:
  /plugins/cancel/output:
    get:
      operationId: read_cancel_output
      tags: [rpc-output]
      responses:
        '200': { description: ok, content: { application/json: { schema: { $ref: '#/components/schemas/cancel.output' } } } }
    put:
      operationId: write_cancel_output
      tags: [rpc-output]
      requestBody:
        required: true
        content: { application/json: { schema: { $ref: '#/components/schemas/cancel.output' } } }
      responses: { '204': { description: Accepted. } }
  /plugins/send/output:
    get:
      operationId: read_send_output
      tags: [rpc-output]
      responses:
        '200': { description: ok, content: { application/json: { schema: { $ref: '#/components/schemas/send.output' } } } }
    put:
      operationId: write_send_output
      tags: [rpc-output]
      requestBody:
        required: true
        content: { application/json: { schema: { $ref: '#/components/schemas/send.output' } } }
      responses: { '204': { description: Accepted. } }
  /plugins/validate/output:
    get:
      operationId: read_validate_output
      tags: [rpc-output]
      responses:
        '200': { description: ok, content: { application/json: { schema: { $ref: '#/components/schemas/validate.output' } } } }
  /plugins/tex/data:
    get:
      operationId: read_tex_data
      tags: [plugin-data]
      responses:
        '200': { description: ok, content: { application/json: { schema: { $ref: '#/components/schemas/tex.data' } } } }
    put:
      operationId: write_tex_data
      tags: [plugin-data]
      requestBody:
        required: true
        content: { application/json: { schema: { $ref: '#/components/schemas/tex.data' } } }
      responses: { '204': { description: Accepted. } }
  /plugins/table/data:
    put:
      operationId: write_table_data
      tags: [plugin-data]
      requestBody:
        required: true
        content: { application/json: { schema: { $ref: '#/components/schemas/table.data' } } }
      responses: { '204': { description: Accepted. } }
  /plugins/widget/input:
    put:
      operationId: write_widget_input
      tags: [rpc-input]
      requestBody:
        required: true
        content: { application/json: { schema: { $ref: '#/components/schemas/widget.input' } } }
      responses: { '204': { description: Accepted. } }
components:
  schemas:
    cancel.output: { type: 'null' }
    send.output: {}
    validate.output: { type: [string, 'null'] }
    tex.data: { type: object, properties: {} }
    widget.input:
      type: object
      properties:
        message: {}
        buffers: { type: array, items: { type: string } }
      required: [message, buffers]
    table.data:
      type: object
      properties:
        totalRows:
          anyOf:
            - { type: number }
            - { type: string, const: too_many }
        filters: { $ref: '#/components/schemas/table.filter' }
        cellStyles:
          anyOf:
            - type: object
              additionalProperties:
                type: object
                additionalProperties: { type: object, properties: {}, additionalProperties: {} }
            - type: 'null'
      required: [totalRows]
    table.filter:
      type: object
      properties:
        type: { default: group, type: string, const: group }
        children:
          type: array
          items:
            anyOf:
              - type: object
                properties:
                  type: { default: condition, type: string, const: condition }
                  column_id: { type: string }
                required: [column_id]
              - $ref: '#/components/schemas/table.filter'
"#,
    );
    assert!(
        files["src/acme/types/cancel_output.py"]
            .contains("CancelOutput = typing.Optional[typing.Any]"),
        "{}",
        files["src/acme/types/cancel_output.py"]
    );
    let output = &files["src/acme/rpc_output/client.py"];
    assert!(
        output.contains(") -> typing.Optional[CancelOutput]:"),
        "{output}"
    );
    assert!(
        output.contains("request: typing.Optional[CancelOutput] = None,"),
        "{output}"
    );
    assert!(
        output.contains("client.rpc_output.write_cancel_output()\n"),
        "{output}"
    );
    assert!(
        output.contains("self, *, request: SendOutput, request_options"),
        "{output}"
    );
    assert!(
        output.contains(") -> typing.Optional[ValidateOutput]:"),
        "{output}"
    );
    let raw_output = &files["src/acme/rpc_output/raw_client.py"];
    assert!(
        raw_output.contains(
            "            method=\"PUT\",\n            content=b\"null\",\n            headers={\n                \"content-type\": \"application/json\",\n            },"
        ),
        "{raw_output}"
    );
    assert!(
        raw_output.contains(
            "            if _response is None or not _response.text.strip():\n                return HttpResponse(response=_response, data=None)\n            if 200 <= _response.status_code < 300:\n                _data = typing.cast(\n                    SendOutput,"
        ),
        "{raw_output}"
    );
    let reference = &files["reference.md"];
    assert!(
        reference.contains("**request:** `typing.Optional[CancelOutput]`"),
        "{reference}"
    );
    assert!(
        reference.contains("write_tex_data</a>(...)</code>")
            && reference.contains("**request:** `TexData`"),
        "{reference}"
    );
    let plugin_data = &files["src/acme/plugin_data/client.py"];
    assert!(
        plugin_data.contains("total_rows=TableDataTotalRowsOne.TOO_MANY,"),
        "{plugin_data}"
    );
    let cell_styles = "typing.Dict[str, typing.Optional[typing.Dict[str, typing.Optional[typing.Dict[str, typing.Any]]]]]";
    assert!(plugin_data.contains(cell_styles), "{plugin_data}");
    let children = &files["src/acme/types/table_filter_children_item.py"];
    assert!(
        children.contains("pydantic.Field(discriminator=\"type\")"),
        "{children}"
    );
    let input = &files["src/acme/rpc_input/client.py"];
    assert!(
        input.contains("buffers=[\"buffers\", \"buffers\"],"),
        "{input}"
    );
}

/// Fragments of Sim's `apps/docs/openapi-v2-tables.json` (corpus row 217), each
/// assertion a line of its fern-python-sdk 5.41.3 golden:
/// - a `$ref` union whose members each require a string `const` `method` is
///   discriminated on it, so the standalone models drop `method`;
/// - a body component's 3.1 `examples` array fills its fields, optional ones too;
/// - a `$ref` to a map declaring only `examples` gives a field no example, since
///   Fern's importer reads a map's own `example` alone;
/// - a map property whose value is `anyOf: [string, null]` is
///   `Dict[str, Optional[str]]`;
/// - the docstring documents a header before a query parameter, and
///   `reference.md` the other way round.
#[test]
fn sim_tables_examples_arrays_const_tags_and_parameter_order() {
    let files = render(
        r##"{"openapi": "3.1.0", "info": {"title": "Sim Tables API v2", "version": "2.0.0"},
"paths": {
  "/rows": {"delete": {"tags": ["tables"], "operationId": "deleteTableRows",
    "requestBody": {"required": true, "content": {"application/json": {"schema": {"$ref": "#/components/schemas/DeleteTableRowsRequest"}}}},
    "responses": {"200": {"description": "ok", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Transfer"}}}}}},
  "patch": {"tags": ["tables"], "operationId": "updateTableRows",
    "requestBody": {"required": true, "content": {"application/json": {"schema": {"$ref": "#/components/schemas/UpdateTableRowsRequest"}}}},
    "responses": {"200": {"description": "ok"}}}},
  "/imports/{importId}/complete": {"post": {"tags": ["tables"], "operationId": "completeTableImportUpload",
    "parameters": [
      {"name": "importId", "in": "path", "required": true, "schema": {"type": "string"}},
      {"name": "workspaceId", "in": "query", "required": true, "schema": {"type": "string"}},
      {"name": "upload-token", "in": "header", "required": true, "schema": {"type": "string"}}],
    "responses": {"200": {"description": "ok"}}}},
  "/imports": {"post": {"tags": ["tables"], "operationId": "createTableImport",
    "requestBody": {"required": true, "content": {"application/json": {"schema": {"$ref": "#/components/schemas/CreateTableImportRequest"}}}},
    "responses": {"200": {"description": "ok"}}}}},
"components": {"schemas": {
  "DeleteTableRowsRequest": {"type": "object", "properties": {
      "workspaceId": {"type": "string"},
      "rowIds": {"type": "array", "items": {"type": "string"}}},
    "required": ["workspaceId"],
    "examples": [{"workspaceId": "a91c4b2e", "rowIds": ["row_1f3e"]}]},
  "UpdateTableRowsRequest": {"type": "object", "properties": {
      "workspaceId": {"type": "string"},
      "data": {"$ref": "#/components/schemas/V2TableRowData"}},
    "required": ["workspaceId", "data"]},
  "V2TableRowData": {"type": "object", "propertyNames": {"type": "string"},
    "additionalProperties": {"description": "cell"}, "title": "Table row data",
    "examples": [{"email": "jane@example.com"}]},
  "CreateTableImportRequest": {"type": "object", "properties": {
      "workspaceId": {"type": "string"},
      "mapping": {"type": "object", "additionalProperties": {"anyOf": [{"type": "string"}, {"type": "null"}]}}},
    "required": ["workspaceId"]},
  "Transfer": {"type": "object", "properties": {
      "transfer": {"oneOf": [{"$ref": "#/components/schemas/V2PutUploadTransfer"}, {"$ref": "#/components/schemas/V2MultipartUploadTransfer"}]}}},
  "V2PutUploadTransfer": {"type": "object", "properties": {
      "method": {"type": "string", "const": "put"}, "url": {"type": "string"}},
    "required": ["method", "url"]},
  "V2MultipartUploadTransfer": {"type": "object", "properties": {
      "method": {"type": "string", "const": "multipart"}, "partSize": {"type": "integer"}},
    "required": ["method", "partSize"]}}}}"##,
    );
    let put = &files["src/acme/types/v2put_upload_transfer.py"];
    assert!(!put.contains("method"), "{put}");
    let transfer = &files["src/acme/types/transfer_transfer.py"];
    assert!(
        transfer.contains("pydantic.Field(discriminator=\"method\")"),
        "{transfer}"
    );
    let tables = &files["src/acme/tables/client.py"];
    assert!(
        tables.contains("workspace_id=\"a91c4b2e\",\n            row_ids=[\"row_1f3e\"],"),
        "{tables}"
    );
    assert!(tables.contains("data={\"key\": \"value\"},"), "{tables}");
    assert!(
        tables.contains("mapping: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,"),
        "{tables}"
    );
    assert!(
        tables.contains(
            "import_id=\"importId\",\n            upload_token=\"upload-token\",\n            workspace_id=\"workspaceId\","
        ),
        "{tables}"
    );
    assert!(
        files["reference.md"]
            .contains("import_id=\"importId\",\n    workspace_id=\"workspaceId\",\n    upload_token=\"upload-token\","),
        "{}",
        files["reference.md"]
    );
}

/// Fragments of Otoroshi's own `otoroshi/conf/schemas/openapi.json` (corpus row
/// 222), each assertion a line of its fern-python-sdk 5.41.3 golden:
/// - `application/x-ndjson` is JSON to Fern's `MediaType.isJSON`, so the bulk
///   bodies are sent `json=` with that content type;
/// - a `$ref` to an undeclared component is Fern's unknown, with no field docs;
/// - a `$ref` body collapses to its bare type, with no `content-type`, whatever
///   the request body's own description says.
#[test]
fn otoroshi_ndjson_unresolved_refs_and_described_ref_bodies() {
    let files = render(
        r##"{"openapi": "3.0.3", "info": {"title": "Otoroshi Admin API", "version": "16.12.0-dev"},
"paths": {
  "/api/teams/_bulk": {"post": {"tags": ["teams"], "operationId": "otoroshi.controllers.adminapi.TeamsController.bulkCreateAction",
    "requestBody": {"description": "nd-json", "required": true, "content": {"application/x-ndjson": {"schema": {"type": "array", "items": {"$ref": "#/components/schemas/Team"}}}}},
    "responses": {"200": {"description": "ok", "content": {"application/x-ndjson": {"schema": {"$ref": "#/components/schemas/BulkResponseBody"}}}}}}},
  "/api/snowmonkey/_start": {"post": {"tags": ["snowmonkey"], "operationId": "otoroshi.controllers.adminapi.SnowMonkeyController.startSnowMonkey",
    "requestBody": {"description": "the request body", "required": true, "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Empty"}}}},
    "responses": {"200": {"description": "ok"}}}}},
"components": {"schemas": {
  "BulkResponseBody": {"type": "object", "description": "BulkResponseBody object"},
  "Empty": {"type": "object", "description": "an empty body"},
  "Team": {"type": "object", "properties": {
      "name": {"type": "string"},
      "tenant": {"$ref": "#/components/schemas/otoroshi.models.TenantId", "description": "Entity organization"}}}}}}"##,
    );
    let teams = &files["src/acme/teams/raw_client.py"];
    assert!(
        teams.contains("\"content-type\": \"application/x-ndjson\","),
        "{teams}"
    );
    assert!(
        teams.contains("-> HttpResponse[BulkResponseBody]:"),
        "{teams}"
    );
    let team = &files["src/acme/types/team.py"];
    assert!(
        team.contains("    tenant: typing.Optional[typing.Any] = None\n"),
        "{team}"
    );
    let snowmonkey = &files["src/acme/snowmonkey/raw_client.py"];
    assert!(!snowmonkey.contains("\"content-type\""), "{snowmonkey}");
}

/// Fragments of the hand-written `composition-index-pointer` fixture
/// (`docs/openapi-surface/handwritten/`), each assertion a line of the tree
/// fern-python-sdk 5.41.3 generated from it:
/// - a schema `$ref` into a component parameter's schema is that schema, copied
///   at the reference with its description;
/// - a binary download that declares no error response has no worked example,
///   where one declaring an error keeps it.
#[test]
fn parameter_schema_refs_and_errorless_downloads() {
    let files = render(
        r##"{"openapi": "3.0.3", "info": {"title": "Ledger API", "version": "1.0.0"},
"paths": {
  "/companies/{companyId}/reports/download": {
    "parameters": [{"$ref": "#/components/parameters/companyId"}],
    "get": {"tags": ["Reports"], "operationId": "get-report",
      "responses": {"200": {"description": "OK", "content": {"application/octet-stream": {"schema": {"type": "object"}}}}}},
    "post": {"tags": ["Reports"], "operationId": "download-report",
      "responses": {"200": {"description": "OK", "content": {"application/octet-stream": {"schema": {"type": "object"}}}},
        "404": {"description": "Not found"}}}},
  "/webhooks/accounts": {"get": {"tags": ["Webhooks"], "operationId": "accounts-updated",
    "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/AccountsWebhook"}}}}}}}},
"components": {
  "parameters": {"companyId": {"in": "path", "name": "companyId", "required": true,
    "schema": {"description": "Unique identifier for a company.", "format": "uuid", "type": "string"}}},
  "schemas": {"AccountsWebhook": {"type": "object", "properties": {
    "companyId": {"$ref": "#/components/parameters/companyId/schema"}}}}}}"##,
    );
    let webhook = &files["src/acme/types/accounts_webhook.py"];
    assert!(
        webhook.contains("typing.Optional[str],")
            && webhook.contains("description=\"Unique identifier for a company.\""),
        "{webhook}"
    );
    let reports = &files["src/acme/reports/client.py"];
    let get = &reports[reports.find("def get_report").unwrap()..];
    let get = &get[..get.find("def download_report").unwrap()];
    assert!(!get.contains("Examples"), "{reports}");
    let download = &reports[reports.find("def download_report").unwrap()..];
    let download = &download[..download.find("class ").unwrap()];
    assert!(download.contains("Examples"), "{reports}");
}

/// OneVoice (corpus row 227): a requirement naming only schemes Fern does not
/// support — a cookie `apiKey` beside `mutualTLS` — leaves the client with no
/// credential at all, as its fern-python-sdk 5.41.3 golden's client does. Its
/// path items name other files Fern never loads, so no operation requires that
/// auth; one that did would be refused as `service-auth-undefined`, as pinned
/// Fern does.
#[test]
fn onevoice_unsupported_schemes_define_no_auth() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: OneVoice API, version: 1.0.0 }
security:
  - cookieAuth: []
paths:
  /health:
    $ref: 'paths/health.yaml#/~1health'
components:
  securitySchemes:
    cookieAuth: { type: apiKey, in: cookie, name: access_token }
    mtls: { type: mutualTLS }
"##,
    );
    let client = &files["src/acme/client.py"];
    assert!(!client.contains("token"), "{client}");
}

/// The Eclipse XFSC OIDC identity resolver (corpus row 228): an `openIdConnect`
/// scheme is a bearer token to Fern, optional unless every operation requires
/// it, as its fern-python-sdk 5.41.3 golden's client takes an optional `token`.
#[test]
fn openid_connect_schemes_are_bearer_tokens() {
    let files = render(
        r##"openapi: 3.0.3
info: { title: oidc-identity-resolver API, version: 1.0.0-SNAPSHOT }
paths:
  /resolve:
    get:
      tags: [resolver]
      operationId: resolve
      security: [{ oidc: [] }]
      responses: { '200': { description: ok } }
  /health:
    get:
      tags: [resolver]
      operationId: health
      responses: { '200': { description: ok } }
components:
  securitySchemes:
    oidc: { type: openIdConnect, openIdConnectUrl: 'https://example.com/.well-known/openid-configuration' }
"##,
    );
    let client = &files["src/acme/client.py"];
    assert!(
        client.contains(
            "token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,"
        ),
        "{client}"
    );
}

/// Fragments of the People Data Labs API 5.0 (corpus row 230), each assertion a
/// line of its fern-python-sdk 5.41.3 golden: a tab in a description is four
/// spaces, as Fern's code writer writes every tab; a body whose `oneOf` holds
/// only `required` fragments is read for its own `properties` — an inlined
/// request of optional fields (`company_search`'s `query` and `sql`), not the
/// `Union[typing.Any]` alias fern-python-sdk 5.20.0 emitted; and the README's
/// example of it passes the one field a `oneOf` fragment requires, where the
/// golden passes none.
#[test]
fn peopledatalabs_tabs_optional_request_fields_and_a_readme_call_passing_one_fragment() {
    let files = render(
        "openapi: 3.0.3\ninfo: { title: api.peopledatalabs.com, version: '5.0' }\npaths:\n  /v5/company/search:\n    post:\n      tags: [Company Endpoints]\n      operationId: company_search\n      requestBody:\n        required: true\n        content:\n          application/json:\n            schema:\n              type: object\n              properties:\n                query: { type: string }\n                sql: { type: string }\n              oneOf: [{ required: [query] }, { required: [sql] }]\n      responses:\n        '200':\n          description: ok\n          content: { application/json: { schema: { $ref: '#/components/schemas/CompanyLocation' } } }\ncomponents:\n  schemas:\n    CompanyLocation:\n      type: object\n      properties:\n        country: { type: string, description: \"The company's current HQ country\\tunited states\" }\n",
    );
    let location = &files["src/acme/types/company_location.py"];
    assert!(
        location.contains("The company's current HQ country    united states"),
        "{location}"
    );
    // The golden's `company_endpoints/client.py` takes `query` and `sql` as
    // optional keyword fields — no `CompanySearchRequest` union alias.
    assert!(
        !files.contains_key("src/acme/company_endpoints/types/company_search_request.py"),
        "{:?}",
        files.keys()
    );
    let client = &files["src/acme/company_endpoints/client.py"];
    assert!(
        client.contains(concat!(
            "        query: typing.Optional[str] = OMIT,\n",
            "        sql: typing.Optional[str] = OMIT,\n",
            "        request_options: typing.Optional[RequestOptions] = None,\n",
        )),
        "{client}"
    );
    // Every field is optional, but `{}` satisfies neither `oneOf` fragment, so
    // where the golden's README passes nothing crozier passes the first
    // fragment's field (`unsatisfied-body-example-arguments`).
    let readme = &files["README.md"];
    assert!(
        readme.contains("client.company_endpoints.company_search(\n    query=\"query\",\n)\n")
            && !readme.contains("request={"),
        "{readme}"
    );
}

/// Fragments of the StandRig Modeling Tools core API (corpus row 231), each
/// assertion a line of its fern-python-sdk 5.41.3 golden: a typeless `const` of
/// any kind is `str`; an inline object's property whose alternatives are all
/// booleans is one `bool`; and a body closed with `additionalProperties: false`
/// but declaring no `properties` is a `Dict[str, Any]` request.
#[test]
fn standrig_typeless_consts_boolean_unions_and_closed_bodies() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: StandRig Modeling Tools - core API, version: 0.2.0 }
paths:
  /api/playback:
    get:
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema:
                type: object
                required: [ok, version]
                properties:
                  ok: { const: true }
                  version: { const: 1 }
  /api/playback/motion:
    post:
      requestBody:
        required: true
        content:
          application/json:
            schema:
              anyOf:
                - type: object
                  properties:
                    action: { type: string, const: configure }
                    loop:
                      anyOf: [{ type: boolean, const: false }, { type: boolean, const: true }]
                - type: object
                  properties:
                    action: { type: string, const: stop }
      responses: { '200': { description: ok } }
  /api/playback/reload:
    post:
      requestBody:
        required: true
        content:
          application/json:
            schema: { type: object, additionalProperties: false }
      responses: { '200': { description: ok } }
"##,
    );
    let playback = &files["src/acme/types/get_api_playback_response.py"];
    assert!(
        playback.contains("    ok: str\n") && playback.contains("    version: str\n"),
        "{playback}"
    );
    let motion = files
        .iter()
        .find(|(path, contents)| path.ends_with(".py") && contents.contains("loop:"))
        .map(|(_, contents)| contents)
        .expect("a variant declares loop");
    assert!(
        motion.contains("loop: typing.Optional[bool] = None"),
        "{motion}"
    );
    let client = &files["src/acme/client.py"];
    assert!(
        client.contains("def post_api_playback_reload(\n        self, *, request: typing.Dict[str, typing.Any],"),
        "{client}"
    );
}

/// A component that reaches itself through an annotated `$ref` — the
/// `allOf: [$ref, {description}]` form AWS Amplify UI Builder's `ComponentChild`
/// uses for its own `children` — is copied once at its use site and refers to
/// the component inside that copy, rather than copying itself without end.
#[test]
fn an_annotated_reference_cycle_terminates() {
    let files = render(
        r##"openapi: 3.0.0
info: { title: Amplify, version: '2021-08-11' }
paths: {}
components:
  schemas:
    ComponentChild:
      type: object
      properties:
        name: { type: string }
        children:
          allOf:
            - $ref: '#/components/schemas/ComponentChild'
            - description: The child's own children.
"##,
    );
    let child = &files["src/acme/types/component_child.py"];
    assert!(child.contains("class ComponentChild("), "{child}");
    assert!(
        files
            .keys()
            .any(|path| path.ends_with("component_child_children.py")),
        "{:?}",
        files.keys()
    );
}

/// Fragments of the Primula Tracker API V3 (corpus row 226), each assertion a
/// line of its fern-python-sdk 5.41.3 golden:
/// - an `anyOf` variant that is one member beside `null` is that member made
///   optional, not a union of its own;
/// - an array body and a `$ref` to a union body take the media type's example,
///   an enum variant takes only its own values, and an unknown body's example
///   drops its `null` members.
#[test]
fn primula_nullable_nested_variants_and_single_body_examples() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Primula Tracker API V3, version: 3.0.0 }
paths:
  /fallout:
    get:
      tags: [fallout]
      operationId: GetFallout
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema:
                anyOf:
                  - anyOf:
                      - $ref: '#/components/schemas/Report'
                      - type: 'null'
                  - type: array
                    items: { $ref: '#/components/schemas/Report' }
  /leads/start-date:
    patch:
      tags: [leads]
      operationId: PatchStartDates
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: array
              items: { $ref: '#/components/schemas/StartDateUpdate' }
            example:
              - lead_id: 44444444-4444-4444-8444-444444444444
                start: '2030-09-01'
      responses: { '204': { description: done } }
  /students/{id}:
    patch:
      tags: [students]
      operationId: PatchStudent
      parameters:
        - { name: id, in: path, required: true, schema: { type: string } }
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: '#/components/schemas/UpdateStudentRequest' }
            example:
              transition_date: '2030-09-01'
              room_id: null
      responses: { '204': { description: done } }
components:
  schemas:
    Report:
      type: object
      properties: { total: { type: integer } }
    StartDateUpdate:
      type: object
      required: [lead_id, start]
      properties:
        lead_id: { type: string, format: uuid }
        start:
          anyOf:
            - { type: string, enum: [TBD] }
            - { type: string, format: date }
    UpdateStudentRequest:
      type: object
      properties:
        transition_date: { type: [string, 'null'] }
        room_id: { type: [string, 'null'] }
      anyOf:
        - required: [transition_date]
        - required: [room_id]
"##,
    );
    let fallout = &files["src/acme/fallout/types/get_fallout_response.py"];
    assert!(
        fallout.contains("typing.Optional[Report], typing.List[Report]"),
        "{fallout}"
    );
    let leads = &files["src/acme/leads/client.py"];
    assert!(
        leads.contains("lead_id=\"44444444-4444-4444-8444-444444444444\"")
            && leads.contains("start=datetime.date.fromisoformat("),
        "{leads}"
    );
    let students = &files["src/acme/students/client.py"];
    assert!(
        students.contains("request={\"transition_date\": \"2030-09-01\"},"),
        "{students}"
    );
}

/// Fragments of the hand-written `ref-pointer-walk` fixture
/// (`docs/openapi-surface/handwritten/`), each assertion a line of the tree
/// fern-python-sdk 5.41.3 generated from it:
/// - Fern's importer converts any reference whose text names `properties` as a
///   copy at the reference — a plain `route_properties` component included —
///   and names a discriminated-union variant so copied after the reference
///   itself (`ComponentsSchemasRoutePropertiesFromOneOf0`);
/// - a `components.requestBodies` body writing its schema inline keeps its
///   `content-type`;
/// - an unquoted YAML timestamp is no example for an optional string query
///   parameter, which then goes unshown.
#[test]
fn properties_references_and_yaml_timestamps() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: ref-pointer-walk fixture, version: 1.0.0 }
paths:
  /routes:
    get:
      operationId: listRoutes
      parameters:
        - in: query
          name: since
          required: false
          schema: { example: 2018-01-01 10:00:00, format: dateTime, type: string }
      responses:
        "200": { description: OK, content: { application/json: { schema: { $ref: "#/components/schemas/Route" } } } }
    post:
      operationId: createRoute
      requestBody: { $ref: "#/components/requestBodies/RouteRequest" }
      responses: { "200": { description: OK } }
components:
  requestBodies:
    RouteRequest:
      description: Route request payload
      content:
        application/json:
          schema:
            type: object
            properties:
              name: { type: string }
              properties: { $ref: "#/components/schemas/route_properties" }
  schemas:
    route_properties:
      description: Route properties
      type: object
      properties: { ttl: { type: number } }
    Route:
      type: object
      properties:
        from:
          oneOf:
            - { description: An app endpoint, type: object, required: [type, user], properties: { type: { type: string, example: app }, user: { type: string } } }
            - { type: object, required: [type, number], properties: { type: { type: string, example: phone }, number: { type: string } } }
        to:
          oneOf:
            - $ref: "#/components/schemas/Route/properties/from/oneOf/0"
            - type: object
              required: [type, number]
              properties:
                type: { type: string, example: phone }
                number: { $ref: "#/components/schemas/Route/properties/from/oneOf/1/properties/number" }
"##,
    );
    let client = &files["src/acme/client.py"];
    assert!(
        client.contains("properties: typing.Optional[CreateRouteRequestProperties] = OMIT,"),
        "{client}"
    );
    assert!(!client.contains("since=\"2018"), "{client}");
    let raw = &files["src/acme/raw_client.py"];
    assert!(
        raw.contains("\"content-type\": \"application/json\","),
        "{raw}"
    );
    let variant = &files["src/acme/types/components_schemas_route_properties_from_one_of0.py"];
    assert!(
        variant.contains("class ComponentsSchemasRoutePropertiesFromOneOf0(UniversalBaseModel):"),
        "{variant}"
    );
    assert!(
        variant.contains("    type: str\n    user: str\n"),
        "{variant}"
    );
    let to = &files["src/acme/types/route_to.py"];
    assert!(
        to.contains("pydantic.Field(discriminator=\"type\")"),
        "{to}"
    );
    assert!(
        to.contains("class RouteTo_App(UniversalBaseModel):"),
        "{to}"
    );
    assert!(files.contains_key("src/acme/types/route_to_phone.py"));
}

/// A loopback server answering every request with `body`, so a remote `$ref`
/// resolves through the real `curl` fetch without leaving the machine.
fn serve_document(path: &str, body: &'static str) -> String {
    use std::io::{BufRead, BufReader, Write};
    let listener = std::net::TcpListener::bind("127.0.0.1:0").expect("bind a loopback port");
    let url = format!("http://{}{path}", listener.local_addr().expect("address"));
    std::thread::spawn(move || {
        for stream in listener.incoming() {
            let Ok(mut stream) = stream else {
                return;
            };
            let mut reader = BufReader::new(stream.try_clone().expect("clone the socket"));
            let mut line = String::new();
            while reader.read_line(&mut line).is_ok() {
                if line.trim().is_empty() {
                    break;
                }
                line.clear();
            }
            let response = format!(
                "HTTP/1.1 200 OK\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{body}",
                body.len()
            );
            let _ = stream.write_all(response.as_bytes());
        }
    });
    url
}

/// MockServer (corpus row 232) names the draft-04 meta-schema as a whole
/// document. Fern imports it as one component named after its file, `Schema`,
/// with `#` meaning that component and each `#/definitions/<name>` a component
/// of its own, so the map of `Schema`-or-`StringArray` is `SchemaDependenciesValue`
/// — not a class with an empty name hoisted under the referring property.
#[test]
fn a_whole_remote_document_is_one_component_named_after_its_file() {
    let url = serve_document(
        "/draft-04/schema",
        r##"{
  "id": "http://json-schema.org/draft-04/schema#",
  "description": "Core schema meta-schema",
  "definitions": {
    "schemaArray": { "type": "array", "minItems": 1, "items": { "$ref": "#" } },
    "stringArray": { "type": "array", "items": { "type": "string" }, "minItems": 1 }
  },
  "type": "object",
  "properties": {
    "title": { "type": "string" },
    "not": { "$ref": "#" },
    "allOf": { "$ref": "#/definitions/schemaArray" },
    "dependencies": {
      "type": "object",
      "additionalProperties": {
        "anyOf": [{ "$ref": "#" }, { "$ref": "#/definitions/stringArray" }]
      }
    }
  }
}"##,
    );
    let files = render(&format!(
        r"openapi: 3.0.0
info: {{ title: MockServer, version: 5.15.x }}
paths: {{}}
components:
  schemas:
    StringOrJsonSchemaNot:
      type: object
      properties:
        optional: {{ type: boolean }}
        schema: {{ $ref: '{url}' }}
"
    ));
    let dependencies = &files["src/acme/types/schema_dependencies_value.py"];
    assert!(
        dependencies.contains("SchemaDependenciesValue = typing.Union[\"Schema\", StringArray]"),
        "{dependencies}"
    );
    let array = &files["src/acme/types/schema_array.py"];
    assert!(array.contains("from .schema import Schema\n"), "{array}");
    assert!(
        array.contains("SchemaArray = typing.List[Schema]"),
        "{array}"
    );
    let schema = &files["src/acme/types/schema.py"];
    assert!(
        schema.contains("class Schema(UniversalBaseModel):"),
        "{schema}"
    );
    assert!(
        schema.contains("typing.Dict[str, \"SchemaDependenciesValue\"]"),
        "{schema}"
    );
    let referrer = &files["src/acme/types/string_or_json_schema_not.py"];
    assert!(
        referrer.contains("typing.Optional[\"Schema\"]"),
        "{referrer}"
    );
    assert!(
        !files
            .keys()
            .any(|path| path.contains("string_or_json_schema_not_schema")),
        "{:?}",
        files.keys()
    );
    for (path, contents) in &files {
        assert!(!contents.contains("from . import\n"), "{path}: {contents}");
    }
}

/// Fragments of YourBrand's Ticketing API (corpus row 308), each assertion a
/// line of its fern-python-sdk 5.41.3 golden or of the 3.0 probe measured
/// beside it at Fern 5.20.0 (`docs/fern-measurements/yourbrand-repairs/`, not
/// re-measured at the certified pair):
/// - a query parameter whose sole `oneOf` member is a nullable `oneOf` of one
///   `$ref` is that `$ref`, optional once;
/// - a `$ref` body field colliding with a query parameter keeps Fern's prefixed
///   signature and sends that body argument, including when the schema is also
///   a response (the body-query-parameter-value defect).
#[test]
fn yourbrand_sole_nested_one_of_parameter_and_prefixed_collision_shapes() {
    let files = render(
        r##"
openapi: 3.0.0
info: { title: Ticketing, version: v1 }
paths:
  /v1/Users:
    get:
      tags: [Users]
      operationId: Users_GetUsers
      parameters:
        - name: sortDirection
          in: query
          schema:
            oneOf:
              - nullable: true
                oneOf:
                  - $ref: '#/components/schemas/SortDirection'
      responses: { '200': { description: '' } }
  /v1/Projects:
    post:
      tags: [Projects]
      operationId: Projects_CreateProject
      parameters:
        - { name: organizationId, in: query, schema: { type: string } }
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: '#/components/schemas/CreateProject' }
      responses: { '200': { description: '' } }
  /v1/Tags:
    patch:
      tags: [Projects]
      operationId: Projects_PatchTags
      parameters:
        - { name: tags, in: query, schema: { type: string } }
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: '#/components/schemas/Tagged' }
      responses: { '200': { description: '' } }
    get:
      tags: [Projects]
      operationId: Projects_GetTags
      responses:
        '200':
          description: ''
          content: { application/json: { schema: { $ref: '#/components/schemas/Tagged' } } }
components:
  schemas:
    SortDirection: { type: string, enum: [Ascending, Descending] }
    CreateProject:
      type: object
      additionalProperties: false
      properties:
        name: { type: string }
        organizationId: { type: string, nullable: true }
    Tagged:
      type: object
      properties:
        name: { type: string }
        tags: { type: string }
"##,
    );
    let users = &files["src/acme/users/raw_client.py"];
    assert!(
        users.contains("        sort_direction: typing.Optional[SortDirection] = None,\n"),
        "{users}"
    );
    let projects = &files["src/acme/projects/raw_client.py"];
    assert!(
        projects.contains("        create_project_organization_id: typing.Optional[str] = OMIT,\n"),
        "{projects}"
    );
    assert!(
        projects.contains("                \"organizationId\": create_project_organization_id,\n"),
        "{projects}"
    );
    assert!(
        projects.contains("            json={\n                \"name\": name,\n                \"tags\": tagged_tags,\n"),
        "{projects}"
    );
}

/// The measured request-body collision probe retains its signature and nested
/// parameter types. Its query-value serialization defect is compared through
/// the same intended-departures engine as registered goldens.
#[test]
fn measured_yourbrand_repair_probe_matches_its_fern_output() {
    let dir =
        Path::new(env!("CARGO_MANIFEST_DIR")).join("docs/fern-measurements/yourbrand-repairs");
    let probe = std::fs::read_to_string(dir.join("probe.yaml")).expect("the committed probe");
    let fern = std::fs::read_to_string(dir.join("fern-raw_client.py.txt"))
        .expect("Fern's committed output");
    let files = render_project(&probe, "fern", "default_package_name");
    let rel = "src/fern/raw_client.py";
    let crozier = &files[rel];
    let context = crozier::departures::Context::from_sources(
        [(rel, fern.as_str())],
        [(rel, crozier.as_str())],
    );
    let compared = crozier::parity::compare_file(&context, rel, crozier, &fern).unwrap();
    assert!(compared.matches(), "{:?}", compared.diff());
    assert!(compared
        .departures
        .iter()
        .any(|departure| departure.id == "body-query-parameter-value"));
}

/// Fragments of MockServer (corpus row 232), each assertion a line of its
/// fern-python-sdk 5.41.3 golden:
/// - the lazy sub-client imports sort case-insensitively (`AsyncapiClient`
///   first), and a summary's one-letter words join as camel-casing joins them;
/// - a string example holding `"` is spelled single-quoted, and a binary
///   download's inline body drops its media example for Fern's placeholder;
/// - an inline body field renamed for a query-parameter collision is sent under
///   its renamed argument;
/// - a later error body leaves an earlier enum property behind as a type;
/// - `allOf` of a scalar reference plus a default is that scalar, `json` is a
///   reserved field name, and a model holding a type whose declared properties
///   reach a cycle repairs its forward references.
#[test]
fn mockserver_sort_quoting_collision_and_forward_reference_shapes() {
    let files = render(
        r##"
openapi: 3.0.0
info: { title: MockServer, version: 5.15.x }
servers:
  - url: 'http://localhost:1080/'
paths:
  /asyncapi:
    put:
      tags: [asyncapi]
      summary: load an AsyncAPI spec
      responses: { '201': { description: loaded } }
  /grpc/descriptors:
    put:
      tags: [grpc]
      summary: load a gRPC proto descriptor set
      responses: { '200': { description: loaded } }
  /files/store:
    put:
      tags: [files]
      summary: store a file in the file store
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: '#/components/schemas/FileStoreRequest' }
            example: { name: template.json, content: '{"status":"ok"}' }
      responses: { '201': { description: stored } }
  /files/retrieve:
    put:
      tags: [files]
      summary: retrieve a file from the file store
      description: returns the raw bytes of a previously stored file
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              additionalProperties: false
              properties: { name: { type: string } }
              required: [name]
            example: { name: template.json }
      responses:
        '200':
          description: file
          content: { application/octet-stream: { schema: { type: string, format: binary } } }
        '404': { description: file not found }
  /cassettes:
    delete:
      tags: [control]
      summary: remove a registered cassette
      parameters:
        - { in: query, name: path, schema: { type: string } }
      requestBody:
        content:
          application/json:
            schema:
              type: object
              additionalProperties: false
              properties: { path: { type: string } }
      responses: { '200': { description: removed } }
  /retrieve:
    put:
      tags: [control]
      summary: retrieve the last response
      responses:
        '200':
          description: the response
          content: { application/json: { schema: { $ref: '#/components/schemas/HttpResponse' } } }
        '503':
          description: not ready
          content:
            application/json:
              schema:
                type: object
                properties: { status: { type: string, enum: [NOT_READY] } }
  /stop:
    put:
      tags: [control]
      summary: stop the server
      responses:
        '200': { description: stopped }
        '503':
          description: stopping failed
          content:
            application/json:
              schema: { type: object, properties: { error: { type: string } } }
  /generateExpectation:
    put:
      tags: [expectation]
      summary: generate an expectation
      responses:
        '200':
          description: suggestions
          content:
            application/json:
              schema:
                type: object
                additionalProperties: false
                properties:
                  suggestions: { type: array, items: { $ref: '#/components/schemas/Expectation' } }
components:
  schemas:
    FileStoreRequest:
      type: object
      properties:
        name: { type: string }
        content: { type: string }
    PositiveInteger: { type: integer, minimum: 0 }
    PositiveIntegerDefault0:
      allOf:
        - $ref: '#/components/schemas/PositiveInteger'
        - default: 0
    Body:
      type: object
      properties:
        json: { type: string }
        minLength: { $ref: '#/components/schemas/PositiveIntegerDefault0' }
    HttpResponse:
      type: object
      properties:
        statusCode: { type: integer }
        next: { $ref: '#/components/schemas/HttpResponse' }
    Expectation:
      type: object
      properties:
        id: { type: string }
        httpResponse: { $ref: '#/components/schemas/HttpResponse' }
      oneOf:
        - required: [httpResponse]
        - required: [id]
"##,
    );
    let root = &files["src/acme/client.py"];
    assert!(
        root.contains("    from .asyncapi.client import AsyncapiClient, AsyncAsyncapiClient\n"),
        "{root}"
    );
    let grpc = &files["src/acme/grpc/client.py"];
    assert!(
        grpc.contains("def load_ag_rpc_proto_descriptor_set("),
        "{grpc}"
    );
    let file_store = &files["src/acme/files/client.py"];
    assert!(
        file_store.contains("            content='{\"status\":\"ok\"}',\n"),
        "{file_store}"
    );
    assert!(
        file_store.contains(
            "client.files.retrieve_a_file_from_the_file_store(\n            name=\"name\",\n"
        ),
        "{file_store}"
    );
    let control = &files["src/acme/control/raw_client.py"];
    assert!(
        control.contains("                \"path\": delete_cassettes_request_path,\n"),
        "{control}"
    );
    assert!(
        control.contains(
            "from ..core.http_response import AsyncHttpResponse\n\
             from ..core.http_response import HttpResponse as core_http_response_HttpResponse\n"
        ),
        "{control}"
    );
    let unavailable = &files["src/acme/types/service_unavailable_error_body.py"];
    assert!(
        unavailable.contains("    error: typing.Optional[str] = None\n"),
        "{unavailable}"
    );
    assert!(!unavailable.contains("status"), "{unavailable}");
    assert!(files.contains_key("src/acme/types/service_unavailable_error_body_status.py"));
    assert!(files["src/acme/types/positive_integer_default0.py"]
        .contains("PositiveIntegerDefault0 = int\n"));
    let body = &files["src/acme/types/body.py"];
    assert!(
        body.contains("    json_: typing_extensions.Annotated["),
        "{body}"
    );
    let suggestions = &files["src/acme/expectation/types/put_generate_expectation_response.py"];
    assert!(
        suggestions.contains("\nupdate_forward_refs(PutGenerateExpectationResponse)\n"),
        "{suggestions}"
    );
}

/// MockServer's worked examples (corpus row 232), each assertion a line of its
/// fern-python-sdk 5.41.3 golden:
/// - an undiscriminated union's example is built for the alternative Fern's
///   heuristic ranks highest, narrowed to what it declares, then rendered with
///   the first alternative that takes it — so `{path}` against
///   `Union[RequestDefinition, ExpectationId]` is `ExpectationId(id="id")`, and a
///   map against `List[…ZeroItem]` builds one empty item;
/// - an optional `$ref` to a composition is still a required argument;
/// - a free-form value drops its empty arrays, and `reference.md` writes it on
///   one line while wrapping a typed list;
/// - a map of models constructs each value, and a wrapped one-entry map takes
///   no trailing comma;
/// - `reference.md` documents the singular `example` beside named ones.
#[test]
fn mockserver_union_projection_and_free_form_examples() {
    let files = render(
        r##"
openapi: 3.0.0
info: { title: MockServer, version: 5.15.x }
servers:
  - url: 'http://localhost:1080/'
paths:
  /clear:
    put:
      tags: [control]
      summary: clear matching expectations
      description: clears expectations matching the request
      requestBody:
        content:
          application/json:
            schema:
              oneOf:
                - $ref: '#/components/schemas/RequestDefinition'
                - $ref: '#/components/schemas/ExpectationId'
            example: { path: /api/users }
      responses:
        '200': { description: cleared }
        '400': { description: invalid }
  /promote:
    put:
      tags: [control]
      summary: promote recorded traffic
      description: promotes recorded exchanges
      requestBody:
        required: false
        content:
          application/json:
            schema: { $ref: '#/components/schemas/RequestDefinition' }
            example: { method: GET, path: /api/unknown-endpoint }
      responses:
        '200': { description: promoted }
        '400': { description: invalid }
  /import:
    put:
      tags: [control]
      summary: import a HAR
      description: imports recorded traffic
      requestBody:
        required: true
        content:
          application/json:
            schema: { type: object, description: a HAR export }
            example:
              log:
                version: '1.2'
                entries:
                  - request: { method: GET, url: 'http://example.com/api/users', headers: [] }
                    response: { status: 200, content: { text: '{"users":[]}' } }
      responses:
        '200': { description: imported }
        '400': { description: invalid }
  /stages:
    put:
      tags: [chaos]
      summary: save a chaos stage
      description: saves a stage
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: '#/components/schemas/ChaosStage' }
            example:
              profiles: { payments.svc: { errorStatus: 503, errorProbability: 0.5 } }
              headers: { x-tenant: [acme] }
              matcher: { headers: { Host: [target.svc] } }
      responses:
        '200': { description: saved }
        '400': { description: invalid }
  /scenario:
    put:
      tags: [scenario]
      summary: set a scenario state
      description: sets the state
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [state]
              properties:
                state: { type: string }
                nextState: { type: string }
            examples:
              setState: { value: { state: Deploying } }
            example: { state: Pending, nextState: Completed }
      responses:
        '200': { description: set }
        '400': { description: invalid }
components:
  schemas:
    HttpRequest:
      type: object
      additionalProperties: false
      properties:
        method: { type: string }
        path: { type: string }
        headers: { $ref: '#/components/schemas/KeyToMultiValue' }
        body: { type: string }
        cookies: { type: object, additionalProperties: { type: string } }
        keepAlive: { type: boolean }
        secure: { type: boolean }
        socketAddress: { type: string }
        queryStringParameters: { $ref: '#/components/schemas/KeyToMultiValue' }
    OpenAPIDefinition:
      type: object
      additionalProperties: false
      properties:
        specUrlOrPayload: { type: string }
        operationId: { type: string }
    RequestDefinition:
      oneOf:
        - $ref: '#/components/schemas/HttpRequest'
        - $ref: '#/components/schemas/OpenAPIDefinition'
    ExpectationId:
      type: object
      additionalProperties: false
      properties: { id: { type: string } }
      required: [id]
    KeyToMultiValue:
      oneOf:
        - type: array
          items:
            type: object
            properties:
              name: { type: string }
              values: { type: array, items: { type: string } }
        - type: object
          properties:
            keyMatchStyle: { type: string, enum: [MATCHING_KEY, SUB_SET] }
    HttpChaosProfile:
      type: object
      properties:
        errorStatus: { type: integer }
        errorProbability: { type: number }
    ChaosStage:
      type: object
      properties:
        profiles:
          type: object
          additionalProperties: { $ref: '#/components/schemas/HttpChaosProfile' }
        headers:
          type: object
          additionalProperties: { type: array, items: { type: string } }
        matcher: { $ref: '#/components/schemas/HttpRequest' }
"##,
    );
    let control = &files["src/acme/control/client.py"];
    assert!(
        control.contains(
            "            request=ExpectationId(\n                id=\"id\",\n            ),\n"
        ),
        "{control}"
    );
    assert!(
        control.contains("            request=HttpRequest(),\n"),
        "{control}"
    );
    assert!(!control.contains("\"headers\": []"), "{control}");
    assert!(
        control.contains("                    ],\n                }\n            },\n        )\n"),
        "{control}"
    );
    assert!(
        control.contains(
            "                                \"content\": {\"text\": '{\"users\":[]}'},\n"
        ),
        "{control}"
    );
    let raw = &files["src/acme/control/raw_client.py"];
    assert!(
        raw.contains("self, *, request: RequestDefinition, request_options"),
        "{raw}"
    );
    let chaos = &files["src/acme/chaos/client.py"];
    assert!(
        chaos.contains(
            "            profiles={\n                \"payments.svc\": HttpChaosProfile(\n                    error_status=503,\n                    error_probability=0.5,\n                )\n            },\n"
        ),
        "{chaos}"
    );
    assert!(
        chaos.contains("            matcher=HttpRequest(\n                headers=[KeyToMultiValueZeroItem()],\n"),
        "{chaos}"
    );
    let reference = &files["reference.md"];
    assert!(
        reference.contains(
            "        \"log\": {\"version\": \"1.2\", \"entries\": [{\"request\": {\"method\": \"GET\", \"url\": \"http://example.com/api/users\"}, \"response\": {\"status\": 200, \"content\": {\"text\": \"{\\\"users\\\":[]}\"}}}]}\n"
        ),
        "{reference}"
    );
    assert!(
        reference.contains(
            "    headers={\n        \"x-tenant\": [\n            \"acme\"\n        ]\n    },\n"
        ),
        "{reference}"
    );
    assert!(
        reference.contains("client.scenario.set_a_scenario_state(\n    state=\"Pending\",\n"),
        "{reference}"
    );
}

/// AEMET's OpenData operationIds are Spanish and carry `ó`/`ñ`. A tag whose byte
/// length stops inside one of those characters — `Prediccio`'s nine bytes end in
/// the middle of `predicciónDeMontaña`'s `ó` — is no prefix of the id, so the
/// method keeps the whole id rather than generation panicking on a slice across
/// a character boundary.
#[test]
fn a_tag_ending_inside_a_multibyte_operation_id_character_generates() {
    let files = render(
        r"openapi: 3.0.0
info: { title: AEMET OpenData, version: 2.0.0 }
servers:
  - url: https://opendata.aemet.es/opendata
paths:
  /api/prediccion/especifica/montaña/pasada/area/{area}:
    get:
      tags: [Prediccio]
      operationId: predicciónDeMontaña
      parameters:
        - { in: path, name: area, required: true, schema: { type: string } }
      responses:
        '200': { description: OK, content: { application/json: { schema: { type: object } } } }
",
    );
    let client = files
        .iter()
        .find(|(path, _)| path.ends_with("prediccio/client.py"))
        .map(|(_, contents)| contents)
        .expect("the tag's client");
    // The whole id names the method: nothing of it was stripped as the tag.
    let method = client
        .lines()
        .find_map(|line| line.trim().strip_prefix("def predicci"))
        .expect("a method named from the whole operationId");
    assert!(method.contains("de_monta"), "{client}");
}

/// AWS Lex V2 Runtime's inline request bodies annotate a reference to a model
/// whose own field annotates a reference back to it. Copying that model at the
/// body's use site copies it once and names the component for the cycle, where
/// every level used to copy it again under a longer name until the stack gave
/// out.
#[test]
fn an_annotated_reference_cycle_in_an_inline_request_body_terminates() {
    let files = render(
        r##"openapi: 3.0.0
info: { title: Lex Runtime V2, version: '2020-08-07' }
paths:
  /sessions:
    post:
      operationId: PutSession
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                condition:
                  allOf:
                    - $ref: '#/components/schemas/Condition'
                    - description: The condition the session starts in.
      responses:
        '200': { description: stored }
components:
  schemas:
    Condition:
      type: object
      properties:
        name: { type: string }
        next:
          allOf:
            - $ref: '#/components/schemas/Condition'
            - description: The condition after this one.
"##,
    );
    let copy = files
        .iter()
        .find(|(path, _)| path.ends_with("put_session_request_condition.py"))
        .map(|(_, contents)| contents)
        .expect("the body's copy of the condition");
    assert!(copy.contains("class PutSessionRequestCondition("), "{copy}");
    assert!(
        copy.contains("    next: typing.Optional[\"Condition\"] = pydantic.Field(default=None)"),
        "{copy}"
    );
    assert!(
        !files
            .keys()
            .any(|path| path.contains("condition_next_next")),
        "{:?}",
        files.keys()
    );
}

/// A STAC-style search filter lists GeoJSON geometries inline, and its
/// `GeometryCollection` member's `geometries` point back at the property holding
/// the union (`#/components/schemas/intersectsFilter/properties/intersects`).
/// The pointer is copied where it is first met; met again inside that copy, it
/// is the unknown type, so the copy's own geometries are `List[Any]` instead of
/// a union copied without end. Pinned Fern exhausts its heap on this document,
/// so the CLI refuses it as `heap-exhausted`; the IR's guard is driven directly.
#[test]
fn a_pointer_back_into_its_own_expansion_is_the_unknown_type() {
    let files = render_ir(
        r##"openapi: 3.0.0
info: { title: STAC Search, version: 1.0.0 }
paths:
  /search:
    post:
      operationId: search
      requestBody:
        content:
          application/json:
            schema: { $ref: '#/components/schemas/intersectsFilter' }
      responses:
        '200': { description: found }
components:
  schemas:
    intersectsFilter:
      type: object
      properties:
        intersects:
          oneOf:
            - type: object
              required: [type, coordinates]
              properties:
                type: { type: string, enum: [Point] }
                coordinates: { type: array, items: { type: number } }
            - type: object
              required: [type, geometries]
              properties:
                type: { type: string, enum: [GeometryCollection] }
                geometries:
                  type: array
                  items:
                    $ref: '#/components/schemas/intersectsFilter/properties/intersects'
"##,
    );
    let member = &files["src/acme/types/intersects_filter_intersects_geometry_collection.py"];
    assert!(
        member.contains("    geometries: typing.List[IntersectsFilterIntersectsGeometryCollectionGeometriesItem]\n"),
        "{member}"
    );
    let copy = &files["src/acme/types/intersects_filter_intersects_geometry_collection_geometries_item_geometry_collection.py"];
    assert!(
        copy.contains("    geometries: typing.List[typing.Any]\n"),
        "{copy}"
    );
    assert!(
        !files
            .keys()
            .any(|path| path.contains("geometries_item_geometry_collection_geometries")),
        "{:?}",
        files.keys()
    );
}

/// GitHub's REST description declares unions that reach themselves through a
/// one-member alias. Exampling one used to follow the alias back into the union
/// without consuming any of the example — in the union's scoring, in the
/// member match and in the value itself — until the stack gave out; each now
/// stops at the alias it is already expanding, and the example is the union's
/// other member.
#[test]
fn a_union_that_reaches_itself_through_an_alias_examples_and_terminates() {
    let files = render(
        r##"openapi: 3.0.0
info: { title: Hooks, version: 1.0.0 }
servers:
  - url: https://api.example.test
paths:
  /hooks:
    post:
      operationId: createHook
      description: creates a hook
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [insecure_ssl]
              properties:
                insecure_ssl: { $ref: '#/components/schemas/insecure-ssl' }
            example: { insecure_ssl: 1 }
      responses:
        '201': { description: created }
        '422': { description: invalid }
components:
  schemas:
    insecure-ssl:
      oneOf:
        - $ref: '#/components/schemas/insecure-ssl-flag'
        - type: integer
    insecure-ssl-flag:
      oneOf:
        - $ref: '#/components/schemas/insecure-ssl'
"##,
    );
    let client = &files["src/acme/client.py"];
    assert!(
        client.contains("client.create_hook(\n            insecure_ssl=1,\n"),
        "{client}"
    );
}

/// Clarra's and Revel Digital's request models hold a field typed by an array
/// that names itself (`Nested = List["Nested"]`). Deciding whether that field
/// serializes through the annotation converter used to follow the alias back
/// into itself; the alias met again adds nothing to convert, so the field is
/// written as it is.
#[test]
fn a_request_field_typed_by_an_array_that_names_itself_generates() {
    let files = render(
        r##"openapi: 3.0.0
info: { title: Folders, version: 1.0.0 }
paths:
  /folders:
    post:
      operationId: createFolder
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: '#/components/schemas/Folder' }
      responses:
        '201': { description: created }
components:
  schemas:
    Folder:
      type: object
      properties:
        name: { type: string }
        children: { $ref: '#/components/schemas/Nested' }
    Nested:
      type: array
      items: { $ref: '#/components/schemas/Nested' }
"##,
    );
    let raw = &files["src/acme/raw_client.py"];
    assert!(
        raw.contains("                \"children\": children,\n"),
        "{raw}"
    );
}

/// eNanoMapper's `getInvestigationResults` requires an inline-enum `type`
/// exampled `bystudytype`, a later member: Fern's worked call passes the
/// enum's first member all the same. Its `getSubstanceByUUID` takes a
/// `property_uris[]` query parameter, which the Python signature and
/// `reference.md`'s parameter list both name `property_uris` (Fern's list spells
/// the bracket out as `property_uris_array`, `bracket-query-parameter-call-keyword`).
#[test]
fn a_required_enum_query_parameter_is_exampled_by_its_first_member_and_a_bracketed_name_is_documented_by_its_argument(
) {
    let files = render(
        r#"openapi: 3.0.0
info: { title: eNanoMapper database, version: 4.0.0 }
servers:
  - url: https://api.ideaconsult.net
paths:
  /investigation:
    get:
      operationId: getInvestigationResults
      tags: [Studies]
      parameters:
        - in: query
          name: type
          required: true
          example: bystudytype
          schema: { type: string, enum: [byinvestigation, byassay, bystudytype] }
      responses:
        '200': { description: OK, content: { application/json: { schema: { type: object } } } }
  /substance/{uuid}:
    get:
      operationId: getSubstanceByUUID
      tags: [Substances]
      parameters:
        - { in: path, name: uuid, required: true, schema: { type: string } }
        - { in: query, name: 'property_uris[]', description: Property URIs, schema: { type: string } }
      responses:
        '200': { description: OK, content: { application/json: { schema: { type: object } } } }
"#,
    );
    let studies = files
        .iter()
        .find(|(path, _)| path.ends_with("studies/client.py"))
        .map(|(_, contents)| contents)
        .expect("the studies client");
    assert!(
        studies.contains("type=GetInvestigationResultsRequestType.BYINVESTIGATION,"),
        "{studies}"
    );
    assert!(!studies.contains("BYSTUDYTYPE,\n"), "{studies}");
    let substances = files
        .iter()
        .find(|(path, _)| path.ends_with("substances/client.py"))
        .map(|(_, contents)| contents)
        .expect("the substances client");
    assert!(
        substances.contains("property_uris: typing.Optional[str] = None,"),
        "{substances}"
    );
    let reference = files
        .iter()
        .find(|(path, _)| path.ends_with("reference.md"))
        .map(|(_, contents)| contents)
        .expect("reference.md");
    assert!(
        reference.contains("**property_uris:** `typing.Optional[str]` — Property URIs"),
        "{reference}"
    );
}

/// OpenAIRE's Graph API, as springdoc numbers duplicate operationIds:
/// `search_1` and `getById_1` name `search1` and `get_by_id1`, the suffix
/// joined to the name it numbers. Its optional `size` is `type: string` but
/// exampled `10`, a number Fern discards, and the call then passes nothing
/// for it rather than the `"10"` its default would synthesize.
#[test]
fn a_numbered_operation_id_joins_its_suffix_and_a_discarded_optional_example_leaves_the_call() {
    let files = render(
        r#"openapi: 3.0.1
info: { title: OpenAIRE Graph API, version: '2.0' }
servers:
  - url: https://api.openaire.eu/graph
paths:
  /v1/researchProducts:
    get:
      tags: [Research products]
      operationId: search_1
      parameters:
        - in: query
          name: size
          required: false
          example: 10
          schema: { type: string, default: '10', example: 10 }
      responses:
        '200': { description: OK, content: { application/json: { schema: { type: object } } } }
  /v1/researchProducts/{id}:
    get:
      tags: [Research products]
      operationId: getById_1
      parameters:
        - { in: path, name: id, required: true, schema: { type: string } }
      responses:
        '200': { description: OK, content: { application/json: { schema: { type: object } } } }
"#,
    );
    let client = files
        .iter()
        .find(|(path, _)| path.ends_with("research_products/client.py"))
        .map(|(_, contents)| contents)
        .expect("the research products client");
    assert!(client.contains("    def search1(\n"), "{client}");
    assert!(client.contains("    def get_by_id1("), "{client}");
    assert!(!client.contains("search_1"), "{client}");
    assert!(
        client.contains("client.research_products.search1()\n"),
        "{client}"
    );
    assert!(!client.contains("size=\"10\""), "{client}");
}

/// fleet-rlm (OpenAPI 3.1): a multipart part declaring `contentMediaType:
/// application/octet-stream` is a file, as `format: binary` is, and a component
/// union member that composes an `anyOf` of its own is that union, the
/// properties declared beside it unread.
#[test]
fn an_octet_stream_part_is_a_file_and_a_composing_union_member_is_its_union() {
    let files = render(
        r#"openapi: 3.1.0
info: { title: fleet-rlm, version: 0.7.10 }
paths:
  /api/attachments:
    post:
      tags: [attachments]
      operationId: create_attachment
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema: { $ref: '#/components/schemas/Body_create_attachment' }
      responses:
        '200': { description: OK, content: { application/json: { schema: { type: object } } } }
  /api/settings:
    patch:
      tags: [settings]
      operationId: patch_settings
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: '#/components/schemas/SettingsPolicyPatchRequest' }
      responses:
        '200': { description: OK, content: { application/json: { schema: { type: object } } } }
components:
  schemas:
    Body_create_attachment:
      type: object
      required: [attachment]
      properties:
        attachment: { type: string, contentMediaType: application/octet-stream }
    SettingsPolicyPatchRequest:
      oneOf:
        - required: [revision, path]
          properties:
            path: { type: string }
        - required: [revision]
          anyOf:
            - required: [updates]
              properties:
                updates: { minItems: 1 }
            - required: [default_profile]
          properties:
            default_profile: { not: { type: 'null' } }
      properties:
        revision: { type: string }
"#,
    );
    let raw = files
        .iter()
        .find(|(path, _)| path.ends_with("attachments/raw_client.py"))
        .map(|(_, contents)| contents)
        .expect("the attachments raw client");
    assert!(raw.contains("attachment: core.File,"), "{raw}");
    assert!(
        raw.contains("files={\n                \"attachment\": attachment,"),
        "{raw}"
    );
    let member = files
        .iter()
        .find(|(path, _)| path.ends_with("types/settings_policy_patch_request_default_profile.py"))
        .map(|(_, contents)| contents)
        .expect("the composing member's own union");
    assert!(
        member.contains(
            "SettingsPolicyPatchRequestDefaultProfile = typing.Union[SettingsPolicyPatchRequestDefaultProfileUpdates, typing.Any]"
        ),
        "{member}"
    );
    assert!(
        files
            .keys()
            .any(|path| path
                .ends_with("types/settings_policy_patch_request_default_profile_updates.py")),
        "{:?}",
        files.keys()
    );
}

/// LiveBuildings' data model API: alternatives that all convert to one type are
/// that type — an array item offering two string shapes, or a URI beside an
/// `anyOf` of the same two, is `str` — and a required property so collapsed is
/// documented by its first alternative, while an optional one keeps its own
/// description on the wrapper. A `+json` success body declaring examples and no
/// schema is unknown JSON.
#[test]
fn string_alternatives_collapse_and_a_schemaless_json_ld_body_is_unknown() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: LiveBuildings data model, version: 0.0.1 }
paths:
  /ngsi-ld/v1/entities:
    get:
      tags: [ngsi-ld]
      operationId: getEntities
      parameters:
        - { in: query, name: type, required: true, schema: { type: string, enum: [Building] } }
      responses:
        '200':
          description: OK
          content:
            application/ld+json:
              examples:
                keyvalues: { summary: Key-values, value: [{ id: urn:ngsi-ld:Building:1 }] }
components:
  schemas:
    Building:
      type: object
      required: [id]
      properties:
        id:
          description: Unique identifier of the entity
          anyOf:
            - { type: string, minLength: 1, description: Identifier format of any NGSI entity }
            - { type: string, format: uri, description: Identifier format of any NGSI entity }
        refMap:
          description: Reference to the map containing the building
          anyOf:
            - { type: string, minLength: 1, description: Identifier format of any NGSI entity }
            - { type: string, format: uri, description: Identifier format of any NGSI entity }
        owner:
          type: array
          items:
            anyOf:
              - { type: string, minLength: 1 }
              - { type: string, format: uri }
        occupier:
          type: array
          items:
            oneOf:
              - { type: string, format: uri }
              - anyOf:
                  - { type: string, minLength: 1 }
                  - { type: string, format: uri }
"#,
    );
    let building = files
        .iter()
        .find(|(path, _)| path.ends_with("types/building.py"))
        .map(|(_, contents)| contents)
        .expect("the building model");
    assert!(building.contains("    id: str = pydantic.Field()\n    \"\"\"\n    Identifier format of any NGSI entity\n"), "{building}");
    assert!(
        building.contains("description=\"Reference to the map containing the building\""),
        "{building}"
    );
    assert!(
        building.contains("    owner: typing.Optional[typing.List[str]] = None"),
        "{building}"
    );
    assert!(
        building.contains("    occupier: typing.Optional[typing.List[str]] = None"),
        "{building}"
    );
    assert!(
        !files
            .keys()
            .any(|path| path.contains("building_owner_item")
                || path.contains("building_occupier_item")),
        "{:?}",
        files.keys()
    );
    let raw = files
        .iter()
        .find(|(path, _)| path.ends_with("ngsi_ld/raw_client.py"))
        .map(|(_, contents)| contents)
        .expect("the raw client");
    assert!(raw.contains("-> HttpResponse[typing.Any]:"), "{raw}");
}

/// Hasura's metadata schema: `additionalProperties` beside alternatives is the
/// map Fern reads, a `type: null` among them unread; a map value that is only
/// `additionalProperties: true` is unknown; a `type: "null"` element is an
/// optional unknown; a discriminator mapping to bare names leaves the union
/// unknown and its members their tags; a union of references each tagged by a
/// one-member enum drops the tag from the member models; a component named
/// `Config` is imported under its package path beside a model's own `class
/// Config`; and a float literal past `f64::MAX` still loads.
#[test]
fn hasura_shaped_maps_unions_and_names_generate_like_fern() {
    let files = render_json(
        r##"{
  "openapi": "3.0.0",
  "info": { "title": "", "version": "" },
  "paths": {},
  "components": { "schemas": {
    "Holder": { "type": "object", "required": ["table", "value"], "properties": {
      "table": { "additionalProperties": true, "anyOf": [ { "$ref": "#/components/schemas/TableName" }, { "type": "string" } ] },
      "set": { "type": "object", "additionalProperties": { "additionalProperties": true } },
      "postgres": { "type": "array", "items": { "type": "null" } },
      "fields": { "type": "array", "items": { "additionalProperties": true, "anyOf": [ { "$ref": "#/components/schemas/TableName" }, { "$ref": "#/components/schemas/TableName" } ] } },
      "limit": { "type": "number", "maximum": 1.7976931348623159077293051907890247336179769789423065727343008115773267580550096313270847732240753602112011387987139335765878976881441662249284743063947412437776789342486548527630221960124609411945308295208500576883815068234246288147391311054082723716335051068458629823994724593847971630483535632962422413721e308 },
      "value": { "$ref": "#/components/schemas/Config" },
      "body": { "oneOf": [ { "$ref": "#/components/schemas/Remove" }, { "$ref": "#/components/schemas/Transform" } ] }
    } },
    "TableName": { "type": "object", "properties": { "name": { "type": "string" } } },
    "Config": { "type": "object", "properties": { "uri": { "type": "string" } } },
    "Value": { "additionalProperties": true, "anyOf": [ { "type": "string" }, { "type": "null" }, { "type": "number" } ] },
    "Arguments": { "type": "object", "additionalProperties": { "$ref": "#/components/schemas/Value" } },
    "Remove": { "type": "object", "required": ["action"], "properties": { "action": { "type": "string", "enum": ["remove"] } } },
    "Transform": { "type": "object", "required": ["action", "template"], "properties": { "action": { "type": "string", "enum": ["transform"] }, "template": { "type": "string" } } },
    "ReturnType": { "discriminator": { "propertyName": "type", "mapping": { "table": "TableResponse" } }, "oneOf": [ { "$ref": "#/components/schemas/TableResponse" } ] },
    "TableResponse": { "type": "object", "required": ["type"], "properties": { "type": { "type": "string", "enum": ["table"] } } }
  } }
}"##,
    );
    let file = |suffix: &str| {
        files
            .iter()
            .find(|(path, _)| path.ends_with(suffix))
            .map(|(_, contents)| contents.as_str())
            .unwrap_or_else(|| panic!("no {suffix}: {:?}", files.keys()))
    };
    let holder = file("types/holder.py");
    assert!(
        holder.contains("    table: typing.Dict[str, typing.Any]\n"),
        "{holder}"
    );
    assert!(holder.contains("    set_: typing_extensions.Annotated[\n        typing.Optional[typing.Dict[str, typing.Any]],"), "{holder}");
    assert!(
        holder.contains(
            "    postgres: typing.Optional[typing.List[typing.Optional[typing.Any]]] = None"
        ),
        "{holder}"
    );
    assert!(
        holder.contains(
            "    fields: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None"
        ),
        "{holder}"
    );
    assert!(
        holder.contains("from .config import Config as types_config_Config"),
        "{holder}"
    );
    assert!(
        holder.contains("    value: types_config_Config\n"),
        "{holder}"
    );
    assert!(file("types/value.py").contains("Value = typing.Dict[str, typing.Any]\n"));
    // A map whose value references a nullable alternative is a map of
    // optionals at Fern 5.163.1: the `hasura-metadata` fern-python-sdk 5.41.3
    // golden's `RemoteArguments = typing.Dict[str, typing.Optional[GraphQlValueName]]`.
    assert!(file("types/arguments.py")
        .contains("Arguments = typing.Dict[str, typing.Optional[Value]]\n"));
    assert!(file("types/return_type.py").contains("ReturnType = typing.Any\n"));
    assert!(file("types/table_response.py").contains("    type: TableResponseType\n"));
    assert!(
        !file("types/remove.py").contains("action"),
        "{}",
        file("types/remove.py")
    );
    assert!(
        !file("types/transform.py").contains("action"),
        "{}",
        file("types/transform.py")
    );
}

/// Zoonk's shapes, as its fern-python-sdk 5.41.3 golden generates them: a map
/// whose value is a `oneOf` of objects each tagging itself `kind` is a
/// discriminated union; an `allOf` member that is such a `oneOf` lends the model
/// no properties; a request body component that is only `allOf` one `$ref` stays
/// in the type layer as an alias and is what `reference.md` documents; and a
/// `nullable` beside a response's lone `allOf` `$ref` makes the method return it
/// optionally.
#[test]
fn zoonk_shaped_tagged_unions_aliases_and_nullable_responses_generate_like_fern() {
    let files = render_json(
        r##"{
  "openapi": "3.0.3",
  "info": { "title": "", "version": "" },
  "paths": {
    "/answers": { "post": { "operationId": "postAnswers",
      "requestBody": { "required": true, "content": { "application/json": { "schema": { "$ref": "#/components/schemas/Answers" } } } },
      "responses": { "200": { "description": "ok", "content": { "application/json": { "schema": { "$ref": "#/components/schemas/Steps" } } } } } } },
    "/visibility": { "patch": { "operationId": "updateVisibility",
      "requestBody": { "required": true, "content": { "application/json": { "schema": { "$ref": "#/components/schemas/VisibilityUpdate" } } } },
      "responses": { "200": { "description": "ok" } } } },
    "/thread": { "get": { "operationId": "getThread",
      "responses": { "200": { "description": "or null", "content": { "application/json": { "schema": { "nullable": true, "allOf": [ { "$ref": "#/components/schemas/Thread" } ] } } } } } } }
  },
  "components": { "schemas": {
    "Answers": { "type": "object", "required": ["answers"], "properties": {
      "answers": { "type": "object", "additionalProperties": { "type": "object", "oneOf": [
        { "type": "object", "required": ["kind", "userAnswers"], "properties": { "kind": { "type": "string", "enum": ["fillBlank"] }, "userAnswers": { "type": "array", "items": { "type": "string" } } } },
        { "type": "object", "required": ["kind", "userPairs"], "properties": { "kind": { "type": "string", "enum": ["matchColumns"] }, "userPairs": { "type": "array", "items": { "type": "object", "required": ["left"], "properties": { "left": { "type": "string" } } } } } }
      ] } }
    } },
    "Steps": { "type": "object", "required": ["steps"], "properties": {
      "steps": { "type": "array", "items": { "allOf": [
        { "type": "object", "required": ["id"], "properties": { "id": { "type": "string" } }, "additionalProperties": false },
        { "oneOf": [
          { "type": "object", "required": ["kind", "content"], "properties": { "kind": { "type": "string", "enum": ["alphabet"] }, "content": { "type": "object", "properties": { "symbol": { "type": "string" } } } } },
          { "type": "object", "required": ["kind", "content"], "properties": { "kind": { "type": "string", "enum": ["reading"] }, "content": { "type": "object", "properties": { "text": { "type": "string" } } } } }
        ] }
      ] } }
    } },
    "Visibility": { "type": "object", "required": ["hidden"], "properties": { "hidden": { "type": "array", "items": { "type": "string" } } } },
    "VisibilityUpdate": { "allOf": [ { "$ref": "#/components/schemas/Visibility" } ] },
    "Thread": { "type": "object", "properties": { "id": { "type": "string" } } }
  } }
}"##,
    );
    let file = |suffix: &str| {
        files
            .iter()
            .find(|(path, _)| path.ends_with(suffix))
            .map(|(_, contents)| contents.as_str())
            .unwrap_or_else(|| panic!("no {suffix}: {:?}", files.keys()))
    };
    let answers = file("types/answers_answers_value.py");
    assert!(
        answers.contains("class AnswersAnswersValue_FillBlank(UniversalBaseModel):"),
        "{answers}"
    );
    assert!(
        answers.contains("    kind: typing.Literal[\"matchColumns\"] = \"matchColumns\"\n"),
        "{answers}"
    );
    assert!(
        answers.contains("pydantic.Field(discriminator=\"kind\")"),
        "{answers}"
    );
    assert!(file("acme/client.py").contains("answers: typing.Dict[str, AnswersAnswersValue],"));
    let step = file("types/steps_steps_item.py");
    assert!(step.contains("    id: str\n"), "{step}");
    assert!(
        !step.contains("kind") && !step.contains("content"),
        "{step}"
    );
    assert_eq!(
        "from .visibility import Visibility\n\nVisibilityUpdate = Visibility\n",
        file("types/visibility_update.py")
            .lines()
            .filter(|line| !line.starts_with('#'))
            .skip_while(|line| line.is_empty())
            .map(|line| format!("{line}\n"))
            .collect::<String>()
    );
    assert!(file("reference.md").contains("**request:** `VisibilityUpdate`"));
    let client = file("acme/client.py");
    assert!(
        client.contains(
            "def get_thread(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Optional[Thread]:"
        ),
        "{client}"
    );
}

/// Render [`RICH_SPEC`] with explicit names and layout.
fn render_layout(
    package: &str,
    project: &str,
    layout: crozier::settings::Layout,
) -> HashMap<String, String> {
    let dir = tempfile::tempdir().expect("tempdir");
    let path = dir.path().join("api.yml");
    std::fs::write(&path, RICH_SPEC).unwrap();
    render_files(GenerateArgs {
        spec: path,
        output: PathBuf::from("unused"),
        package_name: Some(package.to_string()),
        project_name: Some(project.to_string()),
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout,
    })
    .expect("render succeeds")
    .into_iter()
    .map(|f| (f.path.to_string_lossy().into_owned(), f.contents))
    .collect()
}

#[test]
fn flat_layout_is_the_packaged_tree_moved_to_the_root_minus_packaging() {
    use crozier::settings::Layout;
    let packaged = render_layout("acme", "acme-dist", Layout::Packaged);
    let flat = render_layout("acme", "acme-dist", Layout::Flat);

    // Packaging exists only in the packaged form.
    for path in [
        "pyproject.toml",
        "requirements.txt",
        "src/acme/py.typed",
        "src/acme/version.py",
    ] {
        assert!(packaged.contains_key(path), "packaged lacks {path}");
    }
    for path in [
        "pyproject.toml",
        "requirements.txt",
        "py.typed",
        "version.py",
    ] {
        assert!(!flat.contains_key(path), "flat wrote {path}");
    }
    assert!(!flat.keys().any(|path| path.starts_with("src/")));

    // This document declares no operation, so there is no call to demonstrate:
    // the packaged tree carries an empty `README.md` and the flat tree none, as
    // Fern's do (`googleapis-youtubeanalytics-v1`).
    assert_eq!(packaged["README.md"], "");
    assert!(
        !flat.contains_key("README.md"),
        "flat wrote an empty README.md"
    );

    // Every other packaged file has a flat counterpart — modules moved from
    // `src/acme/` to the root, root files where they were — and nothing else.
    let mut expected_flat: Vec<String> = packaged
        .keys()
        .filter(|path| {
            ![
                "pyproject.toml",
                "requirements.txt",
                "src/acme/py.typed",
                "src/acme/version.py",
                "README.md",
            ]
            .contains(&path.as_str())
        })
        .map(|path| path.strip_prefix("src/acme/").unwrap_or(path).to_string())
        .collect();
    expected_flat.sort();
    let mut flat_paths: Vec<String> = flat.keys().cloned().collect();
    flat_paths.sort();
    assert_eq!(flat_paths, expected_flat);
    for root_file in [
        "CONTRIBUTING.md",
        "reference.md",
        ".fern/metadata.json",
        "tests/conftest.py",
        "tests/test_aiohttp_autodetect.py",
    ] {
        assert!(flat.contains_key(root_file), "flat lacks {root_file}");
    }

    // (a) no `__version__` export from the flat root `__init__.py`.
    assert!(packaged["src/acme/__init__.py"].contains("from .version import __version__"));
    assert!(packaged["src/acme/__init__.py"].contains("\"__version__\""));
    assert!(!flat["__init__.py"].contains("__version__"));

    // (b) the aiohttp hint and its test name the package, not the distribution.
    assert!(packaged["src/acme/_default_clients.py"].contains("pip install acme-dist[aiohttp]"));
    assert!(flat["_default_clients.py"].contains("pip install acme[aiohttp]"));
    assert!(
        packaged["tests/test_aiohttp_autodetect.py"].contains("\"pip install acme-dist[aiohttp]\"")
    );
    assert!(flat["tests/test_aiohttp_autodetect.py"].contains("\"pip install acme[aiohttp]\""));

    // (c) no SDK-identity headers in the flat client wrapper.
    let packaged_wrapper = &packaged["src/acme/core/client_wrapper.py"];
    assert!(packaged_wrapper.contains("\"X-Crozier-SDK-Name\": \"acme-dist\""));
    assert!(packaged_wrapper.contains("\"X-Crozier-SDK-Version\""));
    let flat_wrapper = &flat["core/client_wrapper.py"];
    assert!(!flat_wrapper.contains("SDK-Name") && !flat_wrapper.contains("SDK-Version"));
    assert!(flat_wrapper.contains("\"X-Crozier-Language\": \"Python\""));

    // Every file those three differences do not touch is byte-identical.
    let differing = [
        "__init__.py",
        "_default_clients.py",
        "core/client_wrapper.py",
        "tests/test_aiohttp_autodetect.py",
    ];
    for (path, contents) in &flat {
        if differing.contains(&path.as_str()) {
            continue;
        }
        let packaged_path = if packaged.contains_key(path) {
            path.clone()
        } else {
            format!("src/acme/{path}")
        };
        assert_eq!(contents, &packaged[&packaged_path], "{path} differs");
    }
}

#[test]
fn aiohttp_hint_follows_ruffs_layout_for_the_name_length() {
    use crozier::settings::Layout;
    let hint = |files: &HashMap<String, String>, path: &str| files[path].clone();
    let three_lines = |name: &str| {
        format!(
            "            raise RuntimeError(\n                \"To use the aiohttp client, install the aiohttp extra: pip install {name}[aiohttp]\"\n            )\n"
        )
    };

    // Flat: a short name fits on one line, as Fern's ruff pass leaves it.
    let short = hint(
        &render_layout("acme", "acme", Layout::Flat),
        "_default_clients.py",
    );
    assert!(short.contains(
        "            raise RuntimeError(\"To use the aiohttp client, install the aiohttp extra: pip install acme[aiohttp]\")\n"
    ));
    // Packaged keeps the three-line call it has always written, for any name
    // that fits it, so the layout setting changes no packaged output. Its
    // distribution is the project name hyphenated, as Fern 5.41.25 writes it.
    let packaged = |project: &str| {
        hint(
            &render_layout("acme", project, Layout::Packaged),
            "src/acme/_default_clients.py",
        )
    };
    assert!(packaged("acme").contains(&three_lines("acme")));
    assert!(packaged("default_package_name").contains(&three_lines("default-package-name")));

    // A name too long even for the split call splits the string too.
    let long = packaged("navigation_instrument_archive");
    assert!(long.contains(
        "                \"To use the aiohttp client, install the aiohttp extra: \"\n                \"pip install navigation-instrument-archive[aiohttp]\"\n"
    ));
    assert!(long.lines().all(|line| line.len() <= 120));
}

/// Generate [`RICH_SPEC`] into `out` on disk, in the flat layout.
fn generate_flat(out: &Path) -> Vec<crozier::GeneratedFile> {
    let spec = out.with_extension("yml");
    std::fs::write(&spec, RICH_SPEC).unwrap();
    generate(GenerateArgs {
        spec,
        output: out.to_path_buf(),
        package_name: Some("acme".to_string()),
        project_name: None,
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Flat,
    })
    .expect("flat generate succeeds")
}

#[test]
fn flat_regeneration_clears_a_previous_generation_but_keeps_dot_entries() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = dir.path().join("sdk");
    generate_flat(&out);
    assert!(out.join("types/widget.py").is_file());
    assert!(out.join(".fern/metadata.json").is_file());
    assert!(!out.join("src").exists() && !out.join("pyproject.toml").exists());

    // A module the spec no longer produces, and entries crozier never writes.
    std::fs::create_dir_all(out.join("dropped_tag")).unwrap();
    std::fs::write(out.join("dropped_tag/client.py"), "x = 1\n").unwrap();
    std::fs::write(out.join("stale.py"), "y = 2\n").unwrap();
    std::fs::create_dir_all(out.join(".git")).unwrap();
    std::fs::write(out.join(".git/HEAD"), "ref: main\n").unwrap();
    std::fs::write(out.join(".fernignore"), "custom.py\n").unwrap();

    generate_flat(&out);
    assert!(!out.join("dropped_tag").exists(), "stale module survived");
    assert!(!out.join("stale.py").exists(), "stale file survived");
    assert!(out.join(".git/HEAD").is_file(), "a dot-entry was removed");
    assert!(out.join(".fernignore").is_file(), "a dot-entry was removed");
    assert!(out.join("types/widget.py").is_file());
}

#[test]
fn flat_generation_into_a_foreign_directory_deletes_nothing() {
    // No `.fern/metadata.json`: not a previous generation, so nothing is cleared.
    let dir = tempfile::tempdir().expect("tempdir");
    let out = dir.path().join("sdk");
    std::fs::create_dir_all(out.join("notes")).unwrap();
    std::fs::write(out.join("notes/keep.txt"), "mine\n").unwrap();
    std::fs::write(out.join("keep.py"), "z = 3\n").unwrap();
    generate_flat(&out);
    assert!(out.join("notes/keep.txt").is_file());
    assert!(out.join("keep.py").is_file());
    assert!(out.join("client.py").is_file());
}

#[cfg(unix)]
#[test]
fn flat_regeneration_surfaces_a_tree_it_cannot_clear() {
    use std::os::unix::fs::PermissionsExt;
    let dir = tempfile::tempdir().expect("tempdir");
    let out = dir.path().join("sdk");
    generate_flat(&out);
    // A read-only directory inside the previous generation cannot be emptied.
    let locked = out.join("locked");
    std::fs::create_dir_all(&locked).unwrap();
    std::fs::write(locked.join("f.py"), "").unwrap();
    std::fs::set_permissions(&locked, std::fs::Permissions::from_mode(0o555)).unwrap();

    let spec = out.with_extension("yml");
    let err = generate(GenerateArgs {
        spec,
        output: out.clone(),
        package_name: Some("acme".to_string()),
        project_name: None,
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Flat,
    })
    .expect_err("an unclearable previous generation fails the run");
    std::fs::set_permissions(&locked, std::fs::Permissions::from_mode(0o755)).unwrap();
    assert!(err.to_string().contains("could not write"), "{err}");
    assert!(err.to_string().contains("locked"), "{err}");
}

#[test]
fn flat_package_import_spacing_follows_where_ruff_finds_the_package() {
    use crozier::settings::Layout;
    let test_file = "tests/test_aiohttp_autodetect.py";
    // Packaged: `src/<pkg>/` makes the package first-party, a section of its own.
    let packaged = render_layout("acme", "acme", Layout::Packaged);
    assert!(
        packaged[test_file].contains("        import httpx_aiohttp  # type: ignore[import-not-found]\n\n        from acme.client")
    );
    // Flat: any package but `fern` is third-party to Fern's ruff, so no blank line.
    let flat = render_layout("acme", "acme", Layout::Flat);
    assert!(flat[test_file].contains(
        "        import httpx_aiohttp  # type: ignore[import-not-found]\n        from acme.client"
    ));
    assert!(!flat[test_file]
        .contains("        import httpx_aiohttp  # type: ignore[import-not-found]\n\n"));
    // Flat `fern` is the exception Fern's `/fern` container makes resolvable.
    let flat_fern = render_layout("fern", "fern", Layout::Flat);
    assert!(
        flat_fern[test_file].contains("        import httpx_aiohttp  # type: ignore[import-not-found]\n\n        from fern.client")
    );
}

#[test]
fn flat_readme_shield_names_the_organization_crozier_derives_from_the_package() {
    use crozier::settings::Layout;
    let spec = "openapi: 3.0.0\ninfo:\n  title: T\npaths:\n  /thing:\n    get:\n      operationId: getThing\n      responses:\n        '200':\n          description: OK\n";
    let readme = |layout: Layout| {
        let dir = tempfile::tempdir().expect("tempdir");
        let path = dir.path().join("api.yml");
        std::fs::write(&path, spec).unwrap();
        render_files(GenerateArgs {
            spec: path,
            output: PathBuf::from("unused"),
            package_name: Some("acme".to_string()),
            project_name: None,
            client_class_name: None,
            audiences: Vec::new(),
            audience_strict: false,
            fern_strict: false,
            extra_fields: crozier::settings::ExtraFields::Allow,
            enum_type: crozier::settings::EnumType::PythonEnums,
            default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
            layout,
        })
        .expect("render succeeds")
        .into_iter()
        .find(|file| file.path == Path::new("README.md"))
        .expect("a README")
        .contents
    };
    // Flat follows the organization, as Fern's flat `acme` tree does.
    let flat = readme(Layout::Flat);
    assert!(flat.starts_with("# Acme Python Library\n"), "{flat}");
    assert!(flat.contains("utm_source=Acme%2FPython)"), "{flat}");
    // Packaged keeps the shield it has always carried.
    let packaged = readme(Layout::Packaged);
    assert!(
        packaged.starts_with("# Acme Python Library\n"),
        "{packaged}"
    );
    assert!(packaged.contains("utm_source=Fern%2FPython)"), "{packaged}");
}

#[test]
fn flat_output_carries_no_project_name() {
    // A flat tree has no distribution: nothing in it may name the project, so two
    // runs that differ only by project name write identical trees.
    use crozier::settings::Layout;
    let one = render_layout("acme", "acme-dist", Layout::Flat);
    let other = render_layout("acme", "other-dist", Layout::Flat);
    assert_eq!(one, other);
    assert!(one.values().all(|contents| !contents.contains("acme-dist")));
}

#[cfg(unix)]
#[test]
fn flat_regeneration_removes_a_symlink_but_not_what_it_points_at() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = dir.path().join("sdk");
    let elsewhere = dir.path().join("elsewhere");
    std::fs::create_dir_all(&elsewhere).unwrap();
    std::fs::write(elsewhere.join("keep.txt"), "not crozier's\n").unwrap();
    generate_flat(&out);
    std::os::unix::fs::symlink(&elsewhere, out.join("linked")).unwrap();

    generate_flat(&out);
    assert!(
        !out.join("linked").exists(),
        "the link inside the old tree is cleared"
    );
    assert!(
        elsewhere.join("keep.txt").is_file(),
        "its target is never followed"
    );
}

#[cfg(unix)]
#[test]
fn flat_regeneration_surfaces_an_unreadable_previous_generation() {
    use std::os::unix::fs::PermissionsExt;
    let dir = tempfile::tempdir().expect("tempdir");
    let out = dir.path().join("sdk");
    generate_flat(&out);
    // Searchable but not listable: the marker is found, the entries are not.
    std::fs::set_permissions(&out, std::fs::Permissions::from_mode(0o311)).unwrap();
    let result = generate(GenerateArgs {
        spec: out.with_extension("yml"),
        output: out.clone(),
        package_name: Some("acme".to_string()),
        project_name: None,
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Flat,
    });
    std::fs::set_permissions(&out, std::fs::Permissions::from_mode(0o755)).unwrap();
    let err = result.expect_err("an unlistable previous generation fails the run");
    assert!(err.to_string().contains("could not write"), "{err}");
    assert!(err.to_string().contains("sdk"), "{err}");
}

#[test]
fn render_files_refuses_names_and_recovers_with_nameable_enum_values() {
    let dir = tempfile::tempdir().unwrap();
    let spec = dir.path().join("api.yml");
    let output = dir.path().join("unused");
    let probe = std::fs::read_to_string(
        Path::new(env!("CARGO_MANIFEST_DIR"))
            .join("docs/fern-refusals/enum-value-unnameable/probe.yml"),
    )
    .unwrap();
    for strict in [false, true] {
        let args = || GenerateArgs {
            spec: spec.clone(),
            output: output.clone(),
            package_name: Some("probe".to_string()),
            project_name: None,
            client_class_name: None,
            audiences: Vec::new(),
            audience_strict: false,
            fern_strict: strict,
            extra_fields: crozier::settings::ExtraFields::Allow,
            enum_type: crozier::settings::EnumType::PythonEnums,
            default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
            layout: crozier::settings::Layout::Packaged,
        };
        std::fs::write(&spec, &probe).unwrap();
        let error = render_files(args()).unwrap_err().to_string();
        assert!(error.contains("enum-value-unnameable"), "{error}");
        assert!(error.contains("10080"), "{error}");
        assert_eq!(error.contains("fern-strict"), strict, "{error}");
        assert!(!output.exists());
        std::fs::write(
            &spec,
            probe.replace("10080", "9999").replace("20160", "9000"),
        )
        .unwrap();
        let files = render_files(args()).unwrap();
        assert!(files.iter().any(|file| file.contents.contains("9999")));
        assert!(!output.exists());
    }
}

/// Render `spec` in-process under one package, project and layout.
fn render_spec_layout(
    spec: &Path,
    package: &str,
    project: &str,
    layout: crozier::settings::Layout,
) -> HashMap<String, String> {
    render_files(GenerateArgs {
        spec: spec.to_path_buf(),
        output: PathBuf::from("unused"),
        package_name: Some(package.to_string()),
        project_name: Some(project.to_string()),
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout,
    })
    .expect("render succeeds")
    .into_iter()
    .map(|f| (f.path.to_string_lossy().into_owned(), f.contents))
    .collect()
}

/// The worked-example goldens, compared whole and in-process: every file of
/// each Fern tree — the README, `reference.md` and every module — against what
/// crozier renders through the library, under the comparison engine, so the
/// Markdown and docstring example writers' branches they reach are measured by
/// llvm-cov. The trees hold a request example's `null` members, an optional and
/// a required deprecated property, `date-time` examples Fern reads and rejects,
/// an `allOf` request body that is itself an `allOf` parent, required query
/// arrays on each side of the rule that drops them, and a docstring importing a
/// tag package's type from a flat package not named `fern`.
#[test]
fn worked_example_goldens_match_in_process() {
    use crozier::settings::Layout;
    let repo = Path::new(env!("CARGO_MANIFEST_DIR"));
    let cases = [
        (
            "docs/fern-measurements/superseded-fixtures/request-example-nulls",
            "openapi.yml",
            "fern-expected",
            "fern",
            "default_package_name",
            Layout::Packaged,
        ),
        (
            "docs/fern-measurements/superseded-fixtures/request-example-deprecated",
            "openapi.yml",
            "fern-expected",
            "fern",
            "default_package_name",
            Layout::Packaged,
        ),
        (
            "docs/fern-measurements/examples-docs/unread-date-time-examples",
            "openapi.yml",
            "fern-expected",
            "fern",
            "default_package_name",
            Layout::Packaged,
        ),
        (
            "docs/openapi-surface/handwritten/allof-parent-body-order",
            "openapi.yml",
            "fern-expected",
            "fern",
            "default_package_name",
            Layout::Packaged,
        ),
        (
            "docs/openapi-surface/authored-probes/parity-required-query-array-examples",
            "openapi.yml",
            "fern-expected",
            "fern",
            "default_package_name",
            Layout::Packaged,
        ),
        (
            "tests/fixtures",
            "corpus-sources/swagger-petstore/openapi.yaml",
            "swagger-petstore-organization/expected-flat",
            "PetStore",
            "PetStore",
            Layout::Flat,
        ),
    ];
    for (dir, spec, golden, package, project, layout) in cases {
        let golden_root = repo.join(dir).join(golden);
        let files = render_spec_layout(&repo.join(dir).join(spec), package, project, layout);
        let reference: Vec<(String, String)> = crozier::parity::walk_files(&golden_root)
            .unwrap()
            .into_iter()
            .filter(|rel| rel != crozier::parity::PROVENANCE_FILE)
            .map(|rel| {
                let text = std::fs::read_to_string(golden_root.join(&rel)).unwrap();
                (rel, text)
            })
            .collect();
        let context = crozier::departures::Context::from_sources(
            reference
                .iter()
                .map(|(rel, text)| (rel.as_str(), text.as_str())),
            files
                .iter()
                .map(|(rel, text)| (rel.as_str(), text.as_str())),
        )
        // The worked-argument departures read the operation's schema, as
        // `crozier compare` hands it to them.
        .with_source_document(
            crozier::openapi::load(&repo.join(dir).join(spec)).expect("the case's document loads"),
        );
        assert_eq!(
            reference.len(),
            files.len(),
            "{dir}/{golden}: crozier renders {} files where Fern wrote {}",
            files.len(),
            reference.len()
        );
        for (rel, fern) in &reference {
            let actual = files
                .get(rel)
                .unwrap_or_else(|| panic!("{dir}/{golden}: crozier renders no {rel}"));
            let compared = crozier::parity::compare_file(&context, rel, actual, fern)
                .unwrap_or_else(|error| panic!("{dir}/{golden}/{rel}: {error}"));
            assert!(
                compared.matches(),
                "{dir}/{golden}/{rel} differs from Fern:\n{}",
                compared.diff().unwrap_or_default()
            );
        }
    }
}

/// A request example's `null`, as Fern's example writers read it (measured on
/// Fern CLI 5.67.1 with `fernapi/fern-python-sdk` 5.20.0; not re-measured at
/// the certified pair): a required nullable member's `null` is `None` in
/// `reference.md` and the README, at the top level and nested; Fern leaves it
/// out of the docstring, whose call then lacks a property the schema
/// requires, and crozier passes it as `None` there too
/// (`docstring-required-nullable-none`); a required member that is not
/// nullable takes its synthesized value, as if the example had not named it,
/// at either depth.
#[test]
fn request_example_nulls_follow_fern_per_writer() {
    let files = render(
        r#"
openapi: 3.0.3
info: {title: Swarms, version: "1"}
paths:
  /swarms:
    post:
      operationId: reportSwarm
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/Swarm'}
            example: {size: null, caught: null, spot: {row: 2, note: null, depth: null}}
      responses:
        "204": {description: none}
components:
  schemas:
    Swarm:
      type: object
      required: [size, caught]
      properties:
        size: {type: integer}
        caught: {type: string, nullable: true}
        spot: {$ref: '#/components/schemas/Spot'}
    Spot:
      type: object
      required: [note, depth]
      properties:
        row: {type: integer}
        note: {type: string, nullable: true}
        depth: {type: integer}
"#,
    );
    let reference = &files["reference.md"];
    let call = reference.split("client.report_swarm(").nth(1).unwrap();
    let call = &call[..call.find("\n)").unwrap()];
    assert_eq!(
        call,
        "\n    size=1,\n    caught=None,\n    spot=Spot(\n        row=2,\n        note=None,\n        depth=1,\n    ),",
        "{reference}"
    );
    let client = &files["src/acme/client.py"];
    let docstring = client.split("client.report_swarm(").nth(1).unwrap();
    let docstring = &docstring[..docstring.find("\n        )").unwrap()];
    assert!(
        docstring.contains("size=1,")
            && docstring.contains("row=2,")
            && docstring.contains("depth=1,"),
        "{docstring}"
    );
    assert!(
        docstring.contains("caught=None,") && docstring.contains("note=None,"),
        "{docstring}"
    );
    assert!(!client.contains("=null") && !reference.contains("=null"));
}

/// A composed body two `allOf` levels deep, ordered as Fern orders it (TAMS'
/// `WebhookPut`, measured): the docstring lists every base's fields first all
/// the way down; `reference.md` lists each base's own fields before that base's
/// bases, the body's own last.
#[test]
fn nested_composed_body_examples_follow_fern_per_writer() {
    let files = render(
        r#"
openapi: 3.0.3
info: {title: Hooks, version: "1"}
paths:
  /hooks:
    put:
      operationId: putHook
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/HookPut'}
      responses:
        "204": {description: none}
components:
  schemas:
    Hook:
      type: object
      required: [url]
      properties: {url: {type: string}}
    HookWithId:
      allOf:
        - $ref: '#/components/schemas/Hook'
        - type: object
          required: [id]
          properties: {id: {type: string}}
    HookPut:
      allOf:
        - $ref: '#/components/schemas/HookWithId'
        - type: object
          required: [state]
          properties: {state: {type: string}}
"#,
    );
    let order = |text: &str, call: &str, indent: &str| -> Vec<String> {
        let body = text.split(call).nth(1).unwrap();
        body.lines()
            .skip(1)
            .take_while(|line| line.starts_with(indent))
            .map(|line| line.trim().split('=').next().unwrap().to_string())
            .collect()
    };
    let client = &files["src/acme/client.py"];
    assert_eq!(
        order(client, "client.put_hook(", "            "),
        ["url", "id", "state"],
        "{client}"
    );
    let reference = &files["reference.md"];
    assert_eq!(
        order(reference, "client.put_hook(", "    "),
        ["id", "url", "state"],
        "{reference}"
    );
}

/// The hand-written union fixtures crozier is byte-gated against: one per
/// literals overlay directory under `docs/fern-measurements/union-literals/`,
/// each holding its overlay in `fern-expected/`. The e2e suite's
/// `union_literals_overlays_are_exactly_the_fixtures` holds that directory to
/// its own fixture list, so the two suites read one inventory.
fn union_shape_fixtures(repo: &Path) -> Vec<String> {
    let mut names: Vec<String> =
        std::fs::read_dir(repo.join("docs/fern-measurements/union-literals"))
            .expect("the literals overlays are committed")
            .map(|entry| entry.expect("entry"))
            .filter(|entry| entry.path().is_dir())
            .map(|entry| entry.file_name().to_string_lossy().into_owned())
            .collect();
    names.sort();
    assert!(!names.is_empty(), "no union fixture overlay is committed");
    names
}

/// A union fixture's document and its python-enums Fern tree. A fixture kept
/// as a `measured` probe (its arm left the site table) lives with the probes,
/// a retired fallback lives with the combination diagnostics, and every other
/// one is a hand-written fixture.
fn union_fixture(repo: &Path, name: &str) -> (PathBuf, PathBuf) {
    let probe = repo
        .join("docs/openapi-surface/probes")
        .join(format!("{name}.yml"));
    if probe.is_file() {
        return (
            probe,
            repo.join("docs/openapi-surface/probe-expected").join(name),
        );
    }
    let retained = repo
        .join("docs/fern-measurements/combination-diagnostics")
        .join(name);
    let fixture = if retained.is_dir() {
        retained
    } else {
        repo.join("docs/openapi-surface/handwritten").join(name)
    };
    (fixture.join("openapi.yml"), fixture.join("fern-expected"))
}

/// Every file of a stripped Fern tree but its provenance record, by relative
/// path.
fn fern_tree(root: &Path) -> Vec<(String, String)> {
    crozier::parity::walk_files(root)
        .unwrap()
        .into_iter()
        .filter(|rel| rel != crozier::parity::PROVENANCE_FILE)
        .map(|rel| {
            let text = std::fs::read_to_string(root.join(&rel)).unwrap();
            (rel, text)
        })
        .collect()
}

/// A fixture's literals tree: its committed `fern-expected/` less the files the
/// overlay manifest removes, with the overlay's files laid over it. The
/// manifest's `digest`, the complete tree's Contract A digest, is held by the
/// binary gate (`union_shapes_match_complete_goldens_in_both_enum_modes`).
fn union_literals_tree(python_enums: &Path, overlay: &Path) -> Vec<(String, String)> {
    let manifest: serde_json::Value = serde_json::from_str(
        &std::fs::read_to_string(overlay.join(".crozier-overlay.json")).unwrap(),
    )
    .unwrap();
    assert_eq!(manifest["enum_type"], "literals", "{}", overlay.display());
    let pair = crozier::emit::certified_fern_pair();
    assert_eq!(manifest["fern_cli_version"], pair.cli);
    assert_eq!(manifest["fern_python_sdk_version"], pair.python_sdk);
    let removed: Vec<&str> = manifest["removed"]
        .as_array()
        .unwrap()
        .iter()
        .map(|rel| rel.as_str().unwrap())
        .collect();
    let mut tree: std::collections::BTreeMap<String, String> = fern_tree(python_enums)
        .into_iter()
        .filter(|(rel, _)| !removed.contains(&rel.as_str()))
        .collect();
    tree.extend(
        fern_tree(overlay)
            .into_iter()
            .filter(|(rel, _)| rel != ".crozier-overlay.json"),
    );
    tree.into_iter().collect()
}

/// The thirteen hand-written union shapes, compared whole and in-process in both enum
/// modes: every file of the certified Fern tree (the committed python-enums
/// `fern-expected/`, and the literals tree its overlay rebuilds) against what
/// crozier renders through the library under the same setting, under the
/// comparison engine and its catalogued departures alone.
#[test]
fn union_shape_goldens_match_in_process_in_both_enum_modes() {
    use crozier::settings::EnumType;
    let repo = Path::new(env!("CARGO_MANIFEST_DIR"));
    for name in &union_shape_fixtures(repo) {
        let (spec, python_enums) = union_fixture(repo, name);
        let overlay = repo
            .join("docs/fern-measurements/union-literals")
            .join(name)
            .join("fern-expected");
        for (mode, reference) in [
            (EnumType::PythonEnums, fern_tree(&python_enums)),
            (
                EnumType::Literals,
                union_literals_tree(&python_enums, &overlay),
            ),
        ] {
            let files: HashMap<String, String> = render_files(GenerateArgs {
                spec: spec.clone(),
                output: PathBuf::from("unused"),
                package_name: Some("fern".to_string()),
                project_name: Some("default_package_name".to_string()),
                client_class_name: None,
                audiences: Vec::new(),
                audience_strict: false,
                fern_strict: false,
                extra_fields: crozier::settings::ExtraFields::Allow,
                enum_type: mode,
                default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
                layout: crozier::settings::Layout::Packaged,
            })
            .expect("render succeeds")
            .into_iter()
            .map(|f| (f.path.to_string_lossy().into_owned(), f.contents))
            .collect();
            // The parsed source document, as `crozier compare` reads it: the
            // departures that read its schemas need it
            // (`exclusive-union-example-member` on telescope's `Target`).
            let context = crozier::departures::Context::from_sources(
                reference
                    .iter()
                    .map(|(rel, text)| (rel.as_str(), text.as_str())),
                files
                    .iter()
                    .map(|(rel, text)| (rel.as_str(), text.as_str())),
            )
            .with_source_document(crozier::openapi::load(&spec).expect("the fixture parses"));
            let mut generated: Vec<&String> = files.keys().collect();
            generated.sort();
            let expected: Vec<&String> = reference.iter().map(|(rel, _)| rel).collect();
            assert_eq!(generated, expected, "{name} {mode:?}: file sets differ");
            for (rel, fern) in &reference {
                let compared = crozier::parity::compare_file(&context, rel, &files[rel], fern)
                    .unwrap_or_else(|error| panic!("{name} {mode:?} {rel}: {error}"));
                assert!(
                    compared.matches(),
                    "{name} {mode:?}: {rel} differs from Fern:\n{}",
                    compared.diff().unwrap_or_default()
                );
            }
        }
    }
}

/// `render_files`, the library's in-memory entry point, refuses an extension
/// value crozier cannot emit exactly as `generate` does, naming the conflict,
/// and renders the document once the value is corrected: a server named `1st`
/// would make the digit-led environment member `1ST`, while `first` makes
/// `FIRST`.
#[test]
fn render_files_refuses_an_unemittable_extension_and_renders_its_correction() {
    let dir = tempfile::tempdir().expect("tempdir");
    let render_named = |server_name: &str| {
        let path = dir.path().join(format!("{server_name}.yml"));
        std::fs::write(
            &path,
            format!(
                "openapi: 3.0.3\ninfo: {{title: Names, version: '1'}}\nservers:\n  - url: https://one.test\n    x-crozier-server-name: {server_name}\npaths:\n  /ping:\n    get:\n      operationId: ping\n      responses: {{'204': {{description: ok}}}}\n"
            ),
        )
        .unwrap();
        render_files(GenerateArgs {
            spec: path,
            output: PathBuf::from("unused"),
            package_name: Some("acme".to_string()),
            project_name: Some("acme".to_string()),
            client_class_name: None,
            audiences: Vec::new(),
            audience_strict: false,
            fern_strict: false,
            extra_fields: crozier::settings::ExtraFields::Allow,
            enum_type: crozier::settings::EnumType::PythonEnums,
            default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
            layout: crozier::settings::Layout::Packaged,
        })
    };
    let refused = render_named("1st")
        .expect_err("a digit-led environment member is refused")
        .to_string();
    assert!(
        refused.contains("makes the environment member `1ST`, which starts with a digit"),
        "{refused}"
    );
    let files = render_named("first").expect("the corrected name renders");
    let environment = files
        .iter()
        .find(|file| file.path.ends_with("environment.py"))
        .expect("an environment module");
    assert!(
        environment
            .contents
            .contains("FIRST = \"https://one.test\""),
        "{}",
        environment.contents
    );
}

/// One GET whose 200 declares `media` (a YAML flow mapping of media types) and
/// whose operation carries `extensions` (operation-level YAML lines).
fn streaming_operation(extensions: &str, media: &str) -> String {
    format!(
        r##"openapi: 3.0.3
info: {{ title: Feed, version: "1" }}
paths:
  /items/feed:
    get:
      operationId: feedItems
{extensions}
      responses:
        "200":
          description: Items.
          content: {media}
components:
  schemas:
    Item:
      type: object
      properties:
        label: {{ type: string }}
    Chunk:
      type: object
      properties:
        piece: {{ type: string }}
"##
    )
}

const JSON_MEDIA: &str =
    r##"{ application/json: { schema: { $ref: "#/components/schemas/Item" } } }"##;
const SSE_MEDIA: &str =
    r##"{ text/event-stream: { schema: { $ref: "#/components/schemas/Chunk" } } }"##;

/// How the generated raw client frames one operation's stream, or `None` when it
/// buffers the response.
fn stream_framing(raw: &str) -> Option<&'static str> {
    if raw.contains("_response.iter_lines()") && raw.contains("_response.aiter_lines()") {
        Some("json-lines")
    } else if raw.contains("_event_source.iter_sse()") && raw.contains("_event_source.aiter_sse()")
    {
        Some("sse")
    } else if raw.contains("self._client_wrapper.httpx_client.request(") {
        None
    } else {
        panic!("neither a stream nor a buffered call: {raw}")
    }
}

/// Every form of the streaming extension frames the stream as Fern 5.20.0 did,
/// in both spellings: the boolean `true` and `format: json` stream JSON lines
/// over any media, `format: sse` decodes events over any media, and `false` or a
/// mapping naming no format leaves the response's media to decide. Only the
/// boolean and `format: sse` forms are re-verified at the certified pair, by the
/// hand-written `streaming-extension-*` fixtures.
#[test]
fn streaming_extension_forms_frame_the_stream_as_declared() {
    for spelling in ["x-fern-streaming", "x-crozier-streaming"] {
        for (value, media, expected) in [
            ("true", JSON_MEDIA, Some("json-lines")),
            ("true", SSE_MEDIA, Some("json-lines")),
            ("false", JSON_MEDIA, None),
            ("{ format: json }", SSE_MEDIA, Some("json-lines")),
            ("{ format: sse }", JSON_MEDIA, Some("sse")),
            ("{}", SSE_MEDIA, Some("sse")),
            ("{}", JSON_MEDIA, None),
            // `false` declares no stream, so an SSE-only response still streams
            // events on its media type, as Fern 5.20.0 did (not re-measured at
            // the certified pair).
            ("false", SSE_MEDIA, Some("sse")),
        ] {
            let files = render(&streaming_operation(
                &format!("      {spelling}: {value}"),
                media,
            ));
            let raw = &files["src/acme/raw_client.py"];
            assert_eq!(
                stream_framing(raw),
                expected,
                "{spelling}: {value} over {media}\n{raw}"
            );
        }
    }
    // A JSON-lines stream parses each non-empty line as the chunk type, skipping
    // a line that does not parse.
    let files = render(&streaming_operation(
        "      x-fern-streaming: true",
        JSON_MEDIA,
    ));
    let raw = &files["src/acme/raw_client.py"];
    assert!(raw.contains("if len(_text) == 0:"), "{raw}");
    assert!(raw.contains("object_=json.loads(_text),"), "{raw}");
    assert!(raw.contains("type_=Item,"), "{raw}");
    assert!(!raw.contains("EventSource"), "{raw}");
}

/// The SSE `terminator` ends the stream at that `data`, in both spellings;
/// without one, an event carrying no data ends it.
#[test]
fn a_declared_terminator_ends_the_event_stream() {
    for spelling in ["x-fern-streaming", "x-crozier-streaming"] {
        let files = render(&streaming_operation(
            &format!("      {spelling}: {{ format: sse, terminator: \"[DONE]\" }}"),
            SSE_MEDIA,
        ));
        let raw = &files["src/acme/raw_client.py"];
        assert_eq!(
            raw.matches(r#"if _sse.data == "[DONE]":"#).count(),
            2,
            "{raw}"
        );
        assert!(!raw.contains("if _sse.data == None:"), "{raw}");
    }
    let files = render(&streaming_operation("", SSE_MEDIA));
    let raw = &files["src/acme/raw_client.py"];
    assert_eq!(raw.matches("if _sse.data == None:").count(), 2, "{raw}");
}

/// `x-crozier-streaming` wins over `x-fern-streaming` on the same operation,
/// whichever form either takes.
#[test]
fn the_crozier_streaming_spelling_wins_a_conflict() {
    let both = |crozier: &str, fern: &str, media: &str| {
        let files = render(&streaming_operation(
            &format!("      x-crozier-streaming: {crozier}\n      x-fern-streaming: {fern}"),
            media,
        ));
        files["src/acme/raw_client.py"].clone()
    };
    assert_eq!(stream_framing(&both("false", "true", JSON_MEDIA)), None);
    assert_eq!(
        stream_framing(&both("true", "false", JSON_MEDIA)),
        Some("json-lines")
    );
    let raw = both(
        r#"{ format: sse, terminator: "[A]" }"#,
        r#"{ format: json, terminator: "[B]" }"#,
        JSON_MEDIA,
    );
    assert_eq!(stream_framing(&raw), Some("sse"), "{raw}");
    assert!(raw.contains(r#"if _sse.data == "[A]":"#), "{raw}");
    assert!(!raw.contains("[B]"), "{raw}");
}

/// A format other than `sse` or `json` is a parse error naming the extension.
#[test]
fn an_unknown_streaming_format_is_refused() {
    let dir = tempfile::tempdir().unwrap();
    let path = dir.path().join("api.yml");
    std::fs::write(
        &path,
        streaming_operation("      x-fern-streaming: { format: websocket }", JSON_MEDIA),
    )
    .unwrap();
    let error = crozier::openapi::load(&path).unwrap_err().to_string();
    assert!(error.contains("x-fern-streaming"), "{error}");
    assert!(error.contains("websocket"), "{error}");
}

/// Neither a boolean nor a mapping is a parse error naming the extension.
#[test]
fn a_streaming_extension_of_another_type_is_refused() {
    let dir = tempfile::tempdir().unwrap();
    let path = dir.path().join("api.yml");
    std::fs::write(
        &path,
        streaming_operation("      x-fern-streaming: sse", JSON_MEDIA),
    )
    .unwrap();
    let error = crozier::openapi::load(&path).unwrap_err().to_string();
    assert!(error.contains("x-fern-streaming"), "{error}");
    assert!(
        error.contains("a boolean or a streaming mapping"),
        "{error}"
    );
}

/// A binary event-stream schema is a download, not events; `itemSchema` types
/// each event; and `reference.md` heads a stream with the iterator its method
/// returns while a download keeps `typing.Iterator[bytes]`.
#[test]
fn event_stream_schemas_decide_download_item_type_and_heading() {
    let binary = render(&streaming_operation(
        "",
        "{ text/event-stream: { schema: { type: string, format: binary } } }",
    ));
    let raw = &binary["src/acme/raw_client.py"];
    assert!(
        raw.contains("_response.iter_bytes(chunk_size=_chunk_size)"),
        "{raw}"
    );
    assert!(!raw.contains("EventSource"), "{raw}");
    assert!(
        binary["reference.md"].contains("feed_items</a>() -> typing.Iterator[bytes]</code>"),
        "{}",
        binary["reference.md"]
    );
    let item = render(&streaming_operation(
        "",
        r##"{ text/event-stream: { itemSchema: { $ref: "#/components/schemas/Chunk" } } }"##,
    ));
    assert!(
        item["src/acme/client.py"].contains("-> typing.Iterator[Chunk]:"),
        "{}",
        item["src/acme/client.py"]
    );
    assert!(
        item["reference.md"].contains("feed_items</a>() -> typing.Iterator[Chunk]</code>"),
        "{}",
        item["reference.md"]
    );
    // A shared `components.responses` entry's `itemSchema` types the stream an
    // operation referencing it returns.
    let shared = render(
        &streaming_operation("", "{}")
            .replace(
                "        \"200\":\n          description: Items.\n          content: {}\n",
                "        \"200\": { $ref: \"#/components/responses/Feed\" }\n",
            )
            .replace(
                "components:\n",
                "components:\n  responses:\n    Feed:\n      description: Items.\n      content:\n        text/event-stream:\n          itemSchema: { $ref: \"#/components/schemas/Chunk\" }\n",
            ),
    );
    assert!(
        shared["src/acme/client.py"].contains("-> typing.Iterator[Chunk]:"),
        "{}",
        shared["src/acme/client.py"]
    );
    // `itemSchema` on a buffered JSON body is not read: Fern 5.20.0 typed it
    // `typing.Any`, as a media type declaring no schema (not re-measured at the
    // certified pair).
    let json_item = render(&streaming_operation(
        "",
        r##"{ application/json: { itemSchema: { $ref: "#/components/schemas/Item" } } }"##,
    ));
    assert!(
        json_item["src/acme/client.py"].contains(") -> typing.Any:"),
        "{}",
        json_item["src/acme/client.py"]
    );
    // A `schema` declared beside `itemSchema` types the events, as at Fern 5.20.0
    // (not re-measured at the certified pair).
    let both = render(&streaming_operation(
        "",
        r##"{ text/event-stream: { schema: { $ref: "#/components/schemas/Chunk" }, itemSchema: { $ref: "#/components/schemas/Item" } } }"##,
    ));
    assert!(
        both["src/acme/client.py"].contains("-> typing.Iterator[Chunk]:"),
        "{}",
        both["src/acme/client.py"]
    );
}

const DISPATCH_SPEC: &str = r##"openapi: 3.0.3
info: { title: Ferry, version: "1" }
paths:
  /movements:
    get:
      operationId: watchMovements
      responses:
        "200":
          description: Movements.
          content:
            text/event-stream:
              schema: { $ref: "#/components/schemas/Movement" }
components:
  schemas:
    Movement:
      oneOf:
        - $ref: "#/components/schemas/Departure"
        - $ref: "#/components/schemas/Arrival"
      discriminator:
        propertyName: event
        MAPPING
    Departure:
      type: object
      required: [event, data]
      properties:
        event: { type: string, enum: [departed] }
        data: { $ref: "#/components/schemas/Berth" }
    Arrival:
      type: object
      required: [event, data]
      properties:
        event: { type: string, enum: [arrived] }
        data: { $ref: "#/components/schemas/Berth" }EXTRA
    Berth:
      type: object
      properties:
        terminal: { type: string }
"##;

/// An SSE union discriminated on `event` over `event`/`data`-only variants
/// dispatches on the SSE `event` field: in mapping order with a mapping, in
/// `oneOf` order by each variant's `const` or enum value without one. A variant
/// with any other property keeps the ordinary parse.
#[test]
fn an_event_discriminated_stream_dispatches_on_the_sse_event() {
    let mapped = render(&DISPATCH_SPEC.replace(
        "MAPPING",
        "mapping: { arrived: \"#/components/schemas/Arrival\", departed: \"#/components/schemas/Departure\" }",
    ).replace("EXTRA", ""));
    let raw = &mapped["src/acme/raw_client.py"];
    let arrived = raw.find(r#"if _sse.event == "arrived":"#).expect(raw);
    let departed = raw.find(r#"elif _sse.event == "departed":"#).expect(raw);
    assert!(arrived < departed, "{raw}");
    assert!(
        raw.contains("type_=Departure,")
            && raw.contains(r#"object_={"data": json.loads(_sse.data)},"#),
        "{raw}"
    );
    assert!(raw.contains("Failed to parse SSE event 'arrived'"), "{raw}");
    assert!(!raw.contains("parse_sse_obj"), "{raw}");
    let unmapped = render(&DISPATCH_SPEC.replace("MAPPING", "").replace("EXTRA", ""));
    let raw = &unmapped["src/acme/raw_client.py"];
    let departed = raw.find(r#"if _sse.event == "departed":"#).expect(raw);
    let arrived = raw.find(r#"elif _sse.event == "arrived":"#).expect(raw);
    assert!(departed < arrived, "{raw}");
    let constant = render(
        &DISPATCH_SPEC
            .replace("openapi: 3.0.3", "openapi: 3.1.0")
            .replace("enum: [departed]", "const: departed")
            .replace("enum: [arrived]", "const: arrived")
            .replace("MAPPING", "")
            .replace("EXTRA", ""),
    );
    let raw = &constant["src/acme/raw_client.py"];
    let departed = raw.find(r#"if _sse.event == "departed":"#).expect(raw);
    let arrived = raw.find(r#"elif _sse.event == "arrived":"#).expect(raw);
    assert!(departed < arrived, "{raw}");
    assert!(!raw.contains("parse_sse_obj"), "{raw}");
    let extra = render(
        &DISPATCH_SPEC
            .replace("MAPPING", "")
            .replace("EXTRA", "\n        sequence: { type: integer }"),
    );
    let raw = &extra["src/acme/raw_client.py"];
    assert!(raw.contains("parse_sse_obj("), "{raw}");
    assert!(!raw.contains("_sse.event =="), "{raw}");
}

/// One `stream-condition` operation over `body`, beside `extra` paths and
/// `components`.
fn condition_spec(operation: &str, body: &str, extra: &str, components: &str) -> String {
    format!(
        r##"openapi: 3.0.3
info: {{ title: Planner, version: "1" }}
paths:
  /plans:
    post:
{operation}
      x-fern-streaming:
        format: sse
        stream-condition: $request.live
        response: {{ $ref: "#/components/schemas/Plan" }}
        response-stream: {{ $ref: "#/components/schemas/Plan" }}
      requestBody:
        content:
          application/json:
            schema: {body}
      responses:
        "200":
          description: The plan.
          content:
            application/json: {{ schema: {{ $ref: "#/components/schemas/Plan" }} }}
            text/event-stream: {{ schema: {{ $ref: "#/components/schemas/Plan" }} }}
{extra}
components:
  schemas:
    Plan:
      type: object
      properties:
        legs: {{ type: integer }}
{components}
"##
    )
}

const PLAN_BODY: &str = "    PlanBody:\n      type: object\n      properties:\n        origin: { type: string }\n        live: { type: boolean }\n";

/// A `stream-condition` split with no `format`, or `format: json`, over a
/// success that declares only `application/json`: the streaming half reads that
/// media as JSON lines and the buffered half returns the model, as measured at
/// Fern 5.20.0 (not re-measured at the certified pair).
#[test]
fn a_json_stream_condition_streams_its_json_media_as_lines() {
    for format in ["", "\n        format: json"] {
        let files = render(&format!(
            r##"openapi: 3.0.3
info: {{ title: Glossary, version: "1" }}
paths:
  /define:
    post:
      operationId: define
      x-fern-streaming:{format}
        stream-condition: $request.live
        response: {{ $ref: "#/components/schemas/Definition" }}
        response-stream: {{ $ref: "#/components/schemas/Definition" }}
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [term]
              properties:
                term: {{ type: string }}
                live: {{ type: boolean }}
      responses:
        "200":
          description: The definition.
          content:
            application/json: {{ schema: {{ $ref: "#/components/schemas/Definition" }} }}
components:
  schemas:
    Definition:
      type: object
      properties:
        text: {{ type: string }}
"##
        ));
        let raw = &files["src/acme/raw_client.py"];
        let stream = raw.find("def define_stream(").expect(raw);
        let buffered = raw.find("def define(").expect(raw);
        let streamed = &raw[stream..buffered];
        assert!(
            streamed.contains("for _text in _response.iter_lines():")
                && streamed.contains("object_=json.loads(_text),")
                && streamed.contains(r#""live": True,"#),
            "{format:?}: {streamed}"
        );
        assert!(!raw.contains("EventSource"), "{format:?}: {raw}");
        let client = &files["src/acme/client.py"];
        assert!(
            client.contains("-> typing.Iterator[Definition]:") && client.contains("-> Definition:"),
            "{format:?}: {client}"
        );
    }
}

/// A `stream-condition` split's halves: the streaming half is named from the
/// whole `operationId` and the buffered half by the operation's own name; a
/// referenced body keeps its model and sends the JSON content-type; a body a
/// buffered operation also posts loses its model; and a union body gets one
/// alias per half.
#[test]
fn stream_condition_halves_name_type_and_send_as_fern_does() {
    let named = render(&condition_spec(
        "      operationId: plan_route_plans_post\n      tags: [planning]",
        r##"{ $ref: "#/components/schemas/PlanBody" }"##,
        "",
        PLAN_BODY,
    ));
    let client = &named["src/acme/planning/client.py"];
    assert!(
        client.contains("def plan_route_plans_post_stream("),
        "{client}"
    );
    assert!(client.contains("def plan_route("), "{client}");
    let raw = &named["src/acme/planning/raw_client.py"];
    assert_eq!(
        raw.matches(r#""content-type": "application/json","#)
            .count(),
        4,
        "{raw}"
    );
    assert!(named.contains_key("src/acme/types/plan_body.py"));
    // A worked example never passes the condition field.
    assert!(!client.contains("live="), "{client}");

    let shared = render(&condition_spec(
        "      operationId: plan",
        r##"{ $ref: "#/components/schemas/PlanBody" }"##,
        "  /plans/estimate:\n    post:\n      operationId: estimate\n      requestBody:\n        content:\n          application/json:\n            schema: { $ref: \"#/components/schemas/PlanBody\" }\n      responses:\n        \"200\":\n          description: A rough plan.\n          content:\n            application/json: { schema: { $ref: \"#/components/schemas/Plan\" } }",
        PLAN_BODY,
    ));
    assert!(!shared.contains_key("src/acme/types/plan_body.py"));
    assert_eq!(
        shared["src/acme/raw_client.py"]
            .matches(r#""content-type": "application/json","#)
            .count(),
        6,
        "{}",
        shared["src/acme/raw_client.py"]
    );

    let union = render(&condition_spec(
        "      operationId: plan\n      x-fern-sdk-method-name: quote",
        r##"{ $ref: "#/components/schemas/PlanInput" }"##,
        "",
        "    PlanInput:\n      x-fern-undiscriminated: true\n      oneOf:\n        - { $ref: \"#/components/schemas/ByRail\" }\n        - { $ref: \"#/components/schemas/ByRoad\" }\n    ByRail:\n      type: object\n      required: [gauge]\n      properties:\n        gauge: { type: string }\n    ByRoad:\n      type: object\n      required: [axles]\n      properties:\n        axles: { type: integer }\n",
    ));
    for (half, alias) in [
        ("quote_stream", "QuoteStreamRequest"),
        ("quote", "QuoteRequest"),
    ] {
        let module = format!("src/acme/types/{}.py", alias_module(alias));
        assert!(
            union[&module].contains(&format!("{alias} = typing.Union[ByRail, ByRoad]")),
            "{}",
            union[&module]
        );
        let client = &union["src/acme/client.py"];
        let signature = &client[client.find(&format!("    def {half}(")).expect(client)..];
        let signature = &signature[..signature.find(":\n").expect(signature)];
        assert!(
            signature.contains(&format!("request: {alias},")),
            "{signature}"
        );
    }
}

fn alias_module(alias: &str) -> String {
    let mut out = String::new();
    for (index, c) in alias.chars().enumerate() {
        if c.is_ascii_uppercase() && index > 0 {
            out.push('_');
        }
        out.push(c.to_ascii_lowercase());
    }
    out
}

/// `reference.md` documents the condition field as a bare `typing.Literal` in its
/// declared place among the required fields and ahead of the optional ones, as
/// the certified pair lists `harbour-tide-desk`'s `stream` ahead of `port`.
#[test]
fn the_reference_documents_the_condition_in_its_declared_place_among_required_fields() {
    let files = render(&condition_spec(
        "      operationId: plan",
        "{ type: object, required: [origin], properties: { notes: { type: string }, live: { type: boolean }, origin: { type: string } } }",
        "",
        "",
    ));
    let reference = &files["reference.md"];
    let section = &reference[..reference.find("</details>").expect(reference)];
    let origin = section.find("**origin:** `str`").expect(section);
    let live = section.find("**live:** `typing.Literal`").expect(section);
    let notes = section.find("**notes:**").expect(section);
    assert!(live < origin && origin < notes, "{section}");
}

#[test]
fn literal_boolean_request_and_path_examples_preserve_the_declared_value() {
    let mut source = serde_json::json!({
        "openapi":"3.0.3", "info":{"title":"Marker Controls","version":"1.0.0"},
        "paths":{
            "/markers":{"post":{"operationId":"store_marker", "requestBody":{"required":true,"content":{"application/json":{"schema":{"type":"object","required":["enabled","disabled","choice"],"properties":{
                "enabled":{"type":"boolean","x-fern-type":"literal<true>"},
                "disabled":{"type":"boolean","x-crozier-type":"literal<false>"},
                "choice":{"anyOf":[{"type":"boolean","x-crozier-type":"literal<false>"},{"type":"string"}]}
            }}}}}, "responses":{"204":{"description":"Stored"}}}},
            "/markers/{marker}":{"get":{"operationId":"read_marker","parameters":[{"name":"marker","in":"path","required":true,"schema":{"$ref":"#/components/schemas/Marker"}}],"responses":{"204":{"description":"Read"}}}}
        },
        "components":{"schemas":{"Marker":{"type":"object","required":["enabled","disabled"],"properties":{
            "enabled":{"type":"boolean","x-crozier-type":"literal<true>"},
            "disabled":{"type":"boolean","x-fern-type":"literal<false>"}
        }}}}
    });
    let files = render(&source.to_string());
    assert!(files["src/acme/client.py"].contains("enabled: typing.Literal[True]"));
    assert!(files["src/acme/client.py"].contains("disabled: typing.Literal[False]"));
    assert!(
        files["README.md"].contains("enabled=True,"),
        "{}",
        files["README.md"]
    );
    assert!(files["README.md"].contains("disabled=False,"));
    assert!(files["reference.md"].contains("marker=Marker("));
    let media =
        &mut source["paths"]["/markers"]["post"]["requestBody"]["content"]["application/json"];
    media["example"] = serde_json::json!({"enabled":true,"disabled":false,"choice":false});
    let matching = render(&source.to_string());
    assert!(matching["README.md"].contains("choice=False,"));
    for value in [serde_json::json!(true), serde_json::json!(17)] {
        source["paths"]["/markers"]["post"]["requestBody"]["content"]["application/json"]
            ["example"]["choice"] = value;
        let files = render(&source.to_string());
        assert!(
            files["README.md"].contains("choice=False,"),
            "{}",
            files["README.md"]
        );
        assert!(!files["README.md"].contains("choice=True,"));
        assert!(!files["README.md"].contains("choice=17,"));
    }
    source["paths"]["/markers"]["post"]["requestBody"]["content"]["application/json"]["schema"]
        ["properties"]["enabled"]["x-crozier-type"] = serde_json::json!("literal<unsupported>");
    let unsupported = render(&source.to_string());
    assert!(unsupported["src/acme/client.py"].contains("enabled: bool"));
}

#[test]
fn inline_named_media_examples_keep_json_headers_beside_surviving_ref_control() {
    let files = render_registered_request_source("portfoliooptimizer.io");
    let raw = &files["src/acme/assets_analysis/raw_client.py"];
    for method in ["absorption_ratio", "turbulence_index"] {
        let body = generated_python_method(raw, method);
        assert!(
            body.contains("\"content-type\": \"application/json\""),
            "{body}"
        );
    }
    let source = Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("docs/openapi-surface/handwritten/json-request-shapes/openapi.yml");
    let files = render(&std::fs::read_to_string(source).unwrap());
    let body = generated_python_method(&files["src/acme/raw_client.py"], "summarize_field");
    assert!(!body.contains("\"content-type\""), "{body}");
}

/// A required query parameter whose JSON `content` schema is an object or an
/// array is passed that JSON's text, never its own name
/// (`content-parameter-json-example`); a scalar one keeps Fern's name and an
/// optional one stays out of the call.
#[test]
fn json_content_query_parameters_pass_json_text_their_schema_accepts() {
    let files = render(
        r##"openapi: 3.0.3
info: {title: Greeter, version: "1"}
paths:
  /greeting:
    get:
      operationId: greet
      tags: [greetings]
      parameters:
        - {name: input, in: query, required: true, content: {application/json: {schema: {type: object, properties: {name: {type: string}}, required: [name]}}}}
        - {name: ids, in: query, required: true, content: {application/json: {schema: {type: array, items: {type: integer}}, example: [31, 32]}}}
        - {name: tags, in: query, required: true, content: {application/json: {schema: {type: array, items: {type: string}}, example: not-a-list}}}
        - {name: tree, in: query, required: true, content: {application/json: {schema: {$ref: '#/components/schemas/Node'}}}}
        - {name: untyped, in: query, required: true, content: {application/json: {schema: {properties: {size: {type: string}}, required: [size]}}}}
        - {name: maybe, in: query, required: true, content: {application/json: {schema: {oneOf: [{$ref: '#/components/schemas/Filter'}, {type: 'null'}]}}}}
        - {name: loose, in: query, required: true, content: {application/json: {schema: {type: object}}}}
        - {name: chain, in: query, required: true, content: {application/json: {schema: {$ref: '#/components/schemas/Link'}}}}
        - {name: word, in: query, required: true, content: {application/json: {schema: {type: string}}}}
        - {name: extra, in: query, content: {application/json: {schema: {type: object}}}}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: object, properties: {message: {type: string}}}}}}
components:
  schemas:
    Node:
      type: object
      properties: {name: {type: string}, children: {type: array, items: {$ref: '#/components/schemas/Node'}}}
      required: [name, children]
    Link:
      type: object
      properties: {next: {$ref: '#/components/schemas/Link'}}
      required: [next]
    Filter:
      type: object
      properties: {field: {type: string}}
      required: [field]
"##,
    );
    let reference = &files["reference.md"];
    for line in [
        r#"input="{\"name\":\"string\"}","#,
        r#"ids="[31,32]","#,
        r#"tags="[\"string\"]","#,
        r#"tree="{\"name\":\"string\",\"children\":[]}","#,
        r#"untyped="{\"size\":\"string\"}","#,
        r#"maybe="{\"field\":\"string\"}","#,
        r#"loose="{}","#,
        // No finite value satisfies `Link`; the call still passes JSON.
        r#"chain="{}","#,
        r#"word="word","#,
    ] {
        assert!(
            reference.contains(&format!("\n    {line}\n")),
            "{line} is not passed:\n{reference}"
        );
    }
    assert!(!reference.contains("\n    extra="));
    assert!(files["src/acme/greetings/client.py"].contains(r#"input='{"name":"string"}',"#));
}

#[test]
fn global_header_constructor_names_are_checked_before_python_emission() {
    let source = include_str!(
        "../docs/fern-measurements/parameter-lowering/warehouse-header-token/openapi.yml"
    );
    for spelling in ["x-fern-global-headers", "x-crozier-global-headers"] {
        for name in ["", "/", "ledger"] {
            let mut document: serde_json::Value = serde_json::from_str(source).unwrap();
            let mut headers = document
                .as_object_mut()
                .unwrap()
                .remove("x-fern-global-headers")
                .unwrap();
            headers[0]["name"] = name.into();
            document[spelling] = headers;
            if spelling == "x-crozier-global-headers" {
                document["x-fern-global-headers"] =
                    serde_json::json!([{"header": "X-Other", "name": "other"}]);
            }
            let dir = tempfile::tempdir().unwrap();
            let path = dir.path().join("api.json");
            std::fs::write(&path, serde_json::to_vec(&document).unwrap()).unwrap();
            for strict in [false, true] {
                let result = render_files(GenerateArgs {
                    spec: path.clone(),
                    output: dir.path().join("sdk"),
                    package_name: Some("fern".into()),
                    project_name: None,
                    client_class_name: None,
                    audiences: Vec::new(),
                    audience_strict: false,
                    fern_strict: strict,
                    extra_fields: crozier::settings::ExtraFields::Allow,
                    enum_type: crozier::settings::EnumType::PythonEnums,
                    default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
                    layout: crozier::settings::Layout::Packaged,
                });
                if name == "ledger" {
                    assert!(!result.unwrap().is_empty());
                } else {
                    let message = result.unwrap_err().to_string();
                    assert!(message.contains("generator-lint-failure"), "{message}");
                    assert!(
                        message.contains(&format!("constructor name {name:?}")),
                        "{message}"
                    );
                    assert!(!dir.path().join("sdk").exists());
                }
            }
        }
    }
}

#[path = "support/parameter_controls.rs"]
mod parameter_controls;

#[test]
fn parameter_lifting_controls_render_through_the_public_boundary() {
    for case in parameter_controls::CASES {
        let files = render(&serde_json::to_string(&parameter_controls::document(case)).unwrap());
        let client = &files["src/acme/client.py"];
        match *case {
            "promoted-header" | "security-header" => {
                assert!(client.contains("station: str"), "{case}: {client}")
            }
            "missing-variable" => assert!(client.contains("self, station_code: str"), "{client}"),
            "renamed-path" => assert!(client.contains("self, area_code: str"), "{client}"),
            "repeated-variable" => assert!(client.contains("def list_readings("), "{client}"),
            "base-collision" => assert!(
                client.contains("cycle: typing.Optional[str] = \"night\""),
                "{client}"
            ),
            _ => unreachable!(),
        }
    }
}

/// Every `marina-*` examples-docs case, rendered in-process and compared whole
/// with its certified Fern tree through the departure engine, the source
/// document given: the component, empty-array, union-item and map examples, the
/// flattened and nullable-member parameter docs and the omitted query arrays
/// match byte for byte, and each catalogued departure applies only where its
/// case declares it. One unexplained byte beside each still fails.
#[test]
fn examples_docs_cases_render_to_their_certified_trees() {
    let root = Path::new(env!("CARGO_MANIFEST_DIR")).join("docs/fern-measurements/examples-docs");
    let mut cases: Vec<String> = std::fs::read_dir(&root)
        .unwrap()
        .filter_map(Result::ok)
        .map(|entry| entry.file_name().to_string_lossy().into_owned())
        .filter(|name| name.starts_with("marina-"))
        .collect();
    cases.sort();
    assert_eq!(cases.len(), 12, "{cases:?}");
    let mut departures: Vec<String> = Vec::new();
    for case in &cases {
        let (document, enum_type) = match case.strip_suffix("-literals") {
            Some(base) => (base, crozier::settings::EnumType::Literals),
            None => (case.as_str(), crozier::settings::EnumType::PythonEnums),
        };
        let spec = root.join(document).join("openapi.yml");
        let rendered: HashMap<String, String> = render_files(GenerateArgs {
            spec: spec.clone(),
            output: PathBuf::from("unused"),
            package_name: Some("fern".to_string()),
            project_name: Some("default_package_name".to_string()),
            client_class_name: None,
            audiences: Vec::new(),
            audience_strict: false,
            fern_strict: false,
            extra_fields: crozier::settings::ExtraFields::Allow,
            enum_type,
            default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
            layout: crozier::settings::Layout::Packaged,
        })
        .expect("render succeeds")
        .into_iter()
        .map(|f| (f.path.to_string_lossy().replace('\\', "/"), f.contents))
        .collect();
        let golden = root.join(case).join("fern-expected");
        let out = tempfile::tempdir().expect("rendered tree");
        for (rel, text) in &rendered {
            let path = out.path().join(rel);
            std::fs::create_dir_all(path.parent().unwrap()).unwrap();
            std::fs::write(path, text).unwrap();
        }
        let context = crozier::departures::Context::from_trees(&golden, out.path())
            .with_source_document(crozier::openapi::load(&spec).unwrap());
        let expected: std::collections::BTreeSet<String> = crozier::parity::walk_files(&golden)
            .unwrap()
            .into_iter()
            .collect();
        let generated: std::collections::BTreeSet<String> = rendered.keys().cloned().collect();
        assert_eq!(expected, generated, "{case}: the file sets differ");
        for rel in &expected {
            let reference = std::fs::read_to_string(golden.join(rel)).unwrap();
            let compared =
                crozier::parity::compare_file(&context, rel, &rendered[rel], &reference).unwrap();
            assert!(compared.matches(), "{case} {rel}: {:?}", compared.diff());
            departures.extend(compared.departures.iter().map(|d| d.id.to_string()));
            // One unexplained byte on Fern's side of a line that differs, or
            // of the first example line where none does, still fails.
            if let Some(line) = reference
                .lines()
                .find(|line| line.contains("=\"") && line.trim_end().ends_with(','))
            {
                let perturbed = reference.replacen(line, &line.replacen("=\"", "=\"x", 1), 1);
                assert!(
                    !crozier::parity::compare_file(&context, rel, &rendered[rel], &perturbed)
                        .unwrap()
                        .matches(),
                    "{case} {rel}: a perturbed `{line}` still matched"
                );
            }
        }
    }
    departures.sort();
    departures.dedup();
    for id in [
        "anyof-path-param-schema-example",
        "collapsed-anyof-property-description",
        "emoji-tag-reference-identifiers",
        "optional-lowered-required-query-array-example",
        "text-response-optional-query-examples",
    ] {
        assert!(
            departures.iter().any(|applied| applied == id),
            "{id}: {departures:?}"
        );
    }
}

#[test]
fn nested_discriminator_departure_keeps_every_other_byte() {
    let fixture = Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("docs/fern-measurements/examples/nested-discriminator-wire");
    let reference = fern_tree(&fixture.join("fern-expected"));
    let files: HashMap<String, String> = render_files(GenerateArgs {
        spec: fixture.join("openapi.yml"),
        output: PathBuf::from("unused"),
        package_name: Some("fern".into()),
        project_name: Some("default_package_name".into()),
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crozier::settings::ExtraFields::Allow,
        enum_type: crozier::settings::EnumType::PythonEnums,
        default_max_retries: crozier::settings::DEFAULT_MAX_RETRIES,
        layout: crozier::settings::Layout::Packaged,
    })
    .unwrap()
    .into_iter()
    .map(|file| (file.path.to_string_lossy().into_owned(), file.contents))
    .collect();
    let context = crozier::departures::Context::from_sources(
        reference
            .iter()
            .map(|(rel, text)| (rel.as_str(), text.as_str())),
        files
            .iter()
            .map(|(rel, text)| (rel.as_str(), text.as_str())),
    )
    .with_source_document(crozier::openapi::load(&fixture.join("openapi.yml")).unwrap());
    let mut generated: Vec<_> = files.keys().collect();
    generated.sort();
    assert_eq!(
        generated,
        reference.iter().map(|(rel, _)| rel).collect::<Vec<_>>()
    );
    for (rel, fern) in &reference {
        let compared = crozier::parity::compare_file(&context, rel, &files[rel], fern).unwrap();
        assert!(
            compared.matches(),
            "{rel}: {}",
            compared.diff().unwrap_or_default()
        );
    }
    // Comparing malformed source text is a residual, never an indexing panic.
    let rel = "src/fern/types/pastry.py";
    let decorator = files[rel].find("@pydantic.model_validator").unwrap();
    let malformed = format!(
        "class Pastry_Tart(UniversalBaseModel):\n{}",
        &files[rel][decorator..]
    );
    let fern = reference.iter().find(|(name, _)| name == rel).unwrap();
    assert!(
        !crozier::parity::compare_file(&context, rel, &malformed, &fern.1)
            .unwrap()
            .matches()
    );
    let without_yields = files[rel]
        .lines()
        .filter(|line| !line.trim_start().starts_with("yield"))
        .collect::<Vec<_>>()
        .join("\n");
    assert!(
        !crozier::parity::compare_file(&context, rel, &without_yields, &fern.1)
            .unwrap()
            .matches(),
        "nested departure hid a truncated adapter without yield statements",
    );
    for (rel, from, to) in [
        (
            "src/fern/types/pastry.py",
            "data.pop(\"value\", {})",
            "data.pop(\"wrong\", {})",
        ),
        (
            "src/fern/types/pastry.py",
            "value: TartOrder",
            "payload: TartOrder",
        ),
        ("README.md", "fruit=\"fruit\"", "filling=\"fruit\""),
        ("reference.md", "fruit=\"fruit\"", "fruit=\"wrong\""),
        ("README.md", "from fern import ", "from wrong_fern import "),
    ] {
        let changed = files[rel].replace(from, to);
        assert_ne!(changed, files[rel]);
        let fern = reference.iter().find(|(name, _)| name == rel).unwrap();
        assert!(
            !crozier::parity::compare_file(&context, rel, &changed, &fern.1)
                .unwrap()
                .matches(),
            "departure hid {from} -> {to}"
        );
    }
    // A recognizer needs the document's exact nested mapping. Comparing the
    // same generated/reference trees without that evidence must leave residuals.
    let without_source = || {
        crozier::departures::Context::from_sources(
            reference
                .iter()
                .map(|(rel, text)| (rel.as_str(), text.as_str())),
            files
                .iter()
                .map(|(rel, text)| (rel.as_str(), text.as_str())),
        )
    };
    let source = crozier::openapi::load(&fixture.join("openapi.yml")).unwrap();
    let mut unnested = crozier::openapi::load(&fixture.join("openapi.yml")).unwrap();
    unnested
        .components
        .schemas
        .get_mut("TartOrder")
        .unwrap()
        .discriminator = None;
    let mut different_mapping = crozier::openapi::load(&fixture.join("openapi.yml")).unwrap();
    different_mapping
        .components
        .schemas
        .get_mut("Pastry")
        .unwrap()
        .discriminator
        .as_mut()
        .unwrap()
        .mapping
        .insert("tart".into(), "#/components/schemas/Croissant".into());
    for inapplicable in [
        without_source(),
        without_source().with_source_document(unnested),
        without_source().with_source_document(different_mapping),
    ] {
        for rel in ["src/fern/types/pastry.py", "README.md", "reference.md"] {
            let fern = reference.iter().find(|(name, _)| name == rel).unwrap();
            assert!(
                !crozier::parity::compare_file(&inapplicable, rel, &files[rel], &fern.1)
                    .unwrap()
                    .matches(),
                "nested departure applied without its source mapping: {rel}",
            );
        }
    }
    let mut unsupported_field = source;
    unsupported_field
        .components
        .schemas
        .get_mut("FruitTart")
        .unwrap()
        .properties
        .get_mut("fruit")
        .unwrap()
        .ty = Some(crozier::openapi::TypeField::Single("integer".into()));
    let mut explicit_example = crozier::openapi::load(&fixture.join("openapi.yml")).unwrap();
    explicit_example
        .components
        .schemas
        .get_mut("FruitTart")
        .unwrap()
        .properties
        .get_mut("fruit")
        .unwrap()
        .example = Some(serde_json::json!("pear"));
    for unsupported in [unsupported_field, explicit_example] {
        let unsupported = without_source().with_source_document(unsupported);
        for rel in ["README.md", "reference.md"] {
            let fern = reference.iter().find(|(name, _)| name == rel).unwrap();
            assert!(
                !crozier::parity::compare_file(&unsupported, rel, &files[rel], &fern.1)
                    .unwrap()
                    .matches(),
                "nested departure hid an unsupported example field: {rel}",
            );
        }
    }
}

// The spec-pool `multipart-misc` group's shapes, rendered in-process so the
// crate's coverage measures the generator paths they reach. The binary journeys
// over the same shapes, with the generated SDK driven in its own venv, are
// `crates/crozier-e2e/tests/e2e/spec_pool_multipart_misc.rs`.

/// The body of method `name` in a generated client: from its `def` to the next.
fn multipart_misc_method<'a>(source: &'a str, name: &str) -> &'a str {
    let start = source
        .find(&format!("    def {name}("))
        .unwrap_or_else(|| panic!("no method {name}:\n{source}"));
    let rest = &source[start..];
    let end = rest[4..].find("    def ").map_or(rest.len(), |at| at + 4);
    &rest[..end]
}

/// A required property written as a sequence, an undeclared-`required`
/// urlencoded union body beside an optional one, pointers to bare scalar and
/// object `$ref`s, and multipart parts naming a `type`-less model, an annotated
/// scalar `allOf` and an object `allOf`.
#[test]
fn spec_pool_bodies_pointers_and_multipart_parts_render_as_the_pair_does() {
    let files = render(
        r##"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /fees:
    get:
      operationId: getFee
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                type: object
                required: [feeAssetId]
                properties:
                  feeAssetId:
                    - $ref: "#/components/schemas/AssetId"
                  fee: {type: integer}
  /token:
    post:
      operationId: getToken
      requestBody:
        content:
          application/x-www-form-urlencoded:
            schema:
              oneOf:
                - $ref: "#/components/schemas/PasswordGrant"
                - $ref: "#/components/schemas/RefreshGrant"
              discriminator: {propertyName: grant_type}
      responses:
        "200": {description: ok}
  /optional-token:
    post:
      operationId: getOptionalToken
      requestBody:
        required: false
        content:
          application/x-www-form-urlencoded:
            schema:
              oneOf:
                - $ref: "#/components/schemas/PasswordGrant"
                - $ref: "#/components/schemas/RefreshGrant"
              discriminator: {propertyName: grant_type}
      responses:
        "200": {description: ok}
  /abuses/{abuseId}:
    get:
      operationId: getAbuse
      parameters:
        - name: abuseId
          in: path
          required: true
          schema: {$ref: "#/components/schemas/Abuse/properties/id"}
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Login"}
  /schedules/{id}:
    put:
      operationId: putSchedule
      parameters:
        - {name: id, in: path, required: true, schema: {type: string}}
      requestBody:
        content:
          multipart/form-data:
            schema:
              type: object
              properties:
                schedule: {$ref: "#/components/schemas/Schedule"}
                channelId:
                  description: The owning channel
                  allOf: [{$ref: "#/components/schemas/id"}]
                labels:
                  allOf: [{$ref: "#/components/schemas/Labels"}]
      responses:
        "204": {description: ok}
components:
  schemas:
    AssetId: {type: string}
    id: {type: integer, example: 42}
    username: {type: string, description: Immutable name of the user}
    Labels:
      type: object
      properties:
        color: {type: string}
    Abuse:
      type: object
      properties:
        id: {$ref: "#/components/schemas/id"}
        reporter: {$ref: "#/components/schemas/User"}
    User:
      type: object
      properties:
        username: {$ref: "#/components/schemas/username"}
    Login:
      type: object
      required: [username]
      properties:
        username: {$ref: "#/components/schemas/User/properties/username"}
        reporter: {$ref: "#/components/schemas/Abuse/properties/reporter"}
    PasswordGrant:
      type: object
      required: [grant_type, password]
      properties:
        grant_type: {type: string, enum: [password]}
        password: {type: string}
    RefreshGrant:
      type: object
      required: [grant_type, refresh_token]
      properties:
        grant_type: {type: string, enum: [refresh_token]}
        refresh_token: {type: string}
    Schedule:
      required: [updateAt]
      properties:
        updateAt: {type: string, format: date-time}
"##,
    );
    let fee = &files["src/acme/types/get_fee_response.py"];
    assert!(
        fee.contains("    fee_asset_id: typing_extensions.Annotated[\n        typing.Any, FieldMetadata(alias=\"feeAssetId\")"),
        "a sequence property is the unconstrained schema: {fee}"
    );
    assert!(
        fee.contains("    fee: typing.Optional[int] = None\n"),
        "{fee}"
    );
    let client = &files["src/acme/client.py"];
    assert!(
        multipart_misc_method(client, "get_token")
            .contains("self, *, request: GetTokenRequest, request_options"),
        "an undeclared `required` urlencoded union is required: {client}"
    );
    assert!(
        multipart_misc_method(client, "get_optional_token")
            .contains("request: typing.Optional[GetOptionalTokenRequest] = None"),
        "{client}"
    );
    assert!(
        multipart_misc_method(client, "get_abuse")
            .contains("self, abuse_id: int, *, request_options"),
        "a pointer to a bare scalar `$ref` is the scalar: {client}"
    );
    let login = &files["src/acme/types/login.py"];
    assert!(
        login.contains(
            "    username: str = pydantic.Field()\n    \"\"\"\n    Immutable name of the user\n"
        ),
        "{login}"
    );
    assert!(
        login.contains("    reporter: typing.Optional[User] = None\n"),
        "{login}"
    );
    let put = multipart_misc_method(&files["src/acme/raw_client.py"], "put_schedule");
    assert!(
        put.contains("\"schedule\": json.dumps(jsonable_encoder(schedule)) if schedule is not OMIT else OMIT,"),
        "a `type`-less model part is JSON-encoded: {put}"
    );
    assert!(
        put.contains("\"channelId\": channel_id,"),
        "an annotated scalar `allOf` part is sent as is: {put}"
    );
    assert!(
        put.contains(
            "\"labels\": json.dumps(jsonable_encoder(labels)) if labels is not OMIT else OMIT,"
        ),
        "{put}"
    );
}

/// A multipart `allOf` of a `$ref` parent and an inline member sends only the
/// inline member's part, optional.
#[test]
fn spec_pool_multipart_allof_beside_a_parent_sends_only_the_inline_part() {
    let files = render(
        r##"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /uploads:
    post:
      operationId: upload
      requestBody:
        content:
          multipart/form-data:
            schema: {$ref: "#/components/schemas/UploadRequest"}
      responses:
        "204": {description: ok}
components:
  schemas:
    UploadCommon:
      type: object
      required: [name]
      properties:
        name: {type: string}
    UploadRequest:
      allOf:
        - $ref: "#/components/schemas/UploadCommon"
        - type: object
          required: [file]
          properties:
            file: {type: string, format: binary}
"##,
    );
    let upload = multipart_misc_method(&files["src/acme/raw_client.py"], "upload");
    assert!(
        upload.contains("self, *, file: typing.Optional[core.File] = OMIT, request_options"),
        "{upload}"
    );
    assert!(upload.contains("            data={},\n"), "{upload}");
    assert!(
        !upload.contains("name"),
        "the parent's parts are not sent: {upload}"
    );
}

/// Query typing (a `$ref`-only `allOf` model, a map of arrays, a sole `allOf`
/// over an array or a scalar component, array items naming a Parameter Object),
/// an `errors` group's imports, and a mostly-`readOnly` body echoed back.
#[test]
fn spec_pool_queries_errors_and_echoed_bodies_render_as_the_pair_does() {
    let files = render(
        r##"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /runs:
    get:
      operationId: listRuns
      tags: [runs]
      parameters:
        - name: filter
          in: query
          style: deepObject
          explode: true
          schema:
            allOf:
              - $ref: "#/components/schemas/CommonFilter"
              - $ref: "#/components/schemas/EnvFilter"
        - name: keyVersion
          in: query
          style: deepObject
          schema:
            type: object
            additionalProperties: {type: array, items: {type: integer}}
        - name: section_ids[]
          in: query
          style: form
          explode: true
          schema:
            allOf: [{$ref: "#/components/schemas/SectionIds"}]
        - name: section_id
          in: query
          schema:
            allOf: [{$ref: "#/components/schemas/SectionId"}]
      responses:
        "200": {description: ok}
  /txs:
    get:
      operationId: getTxs
      tags: [runs]
      parameters:
        - name: id
          in: query
          required: true
          style: form
          explode: true
          schema:
            type: array
            items: {$ref: "#/components/parameters/txId"}
        - name: tag
          in: query
          schema: {type: array, items: {}}
      responses:
        "200": {description: ok}
  /errors:
    get:
      operationId: listErrors
      tags: [errors]
      responses:
        "200": {description: ok}
        "404":
          description: missing
          content:
            application/json:
              schema: {type: object, properties: {error: {type: string}}}
  /tokens:
    post:
      operationId: createToken
      tags: [portal]
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: "#/components/schemas/Token"}
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Token"}
  /scoped-tokens:
    post:
      operationId: createScopedToken
      tags: [portal]
      parameters:
        - {name: scope, in: query, schema: {type: string}}
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: "#/components/schemas/Token"}
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Token"}
components:
  parameters:
    txId:
      name: txId
      in: path
      required: true
      schema: {type: string}
  schemas:
    CommonFilter:
      type: object
      properties:
        status: {type: string}
    EnvFilter:
      type: object
      properties:
        env: {type: string}
    SectionIds:
      type: array
      items: {type: integer, example: 67890}
    SectionId: {type: integer}
    Token:
      type: object
      description: A portal token.
      required: [subject]
      properties:
        id: {type: string, readOnly: true}
        subject: {type: string}
        expired: {type: boolean, readOnly: true}
        createdAt: {type: string, format: date-time, readOnly: true}
"##,
    );
    let client = &files["src/acme/runs/client.py"];
    let list = multipart_misc_method(client, "list_runs");
    for argument in [
        "filter: typing.Optional[ListRunsRequestFilter] = None,",
        "key_version: typing.Optional[typing.Dict[str, typing.Sequence[int]]] = None,",
        "section_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,",
        "section_id: typing.Optional[SectionId] = None,",
    ] {
        assert!(list.contains(argument), "{argument}\n{list}");
    }
    assert!(list.contains("section_ids=[67890],"), "{list}");
    assert!(
        files["src/acme/types/list_runs_request_filter.py"]
            .contains("class ListRunsRequestFilter(CommonFilter, EnvFilter):"),
        "a `$ref`-only `allOf` is a model inheriting each"
    );
    let txs = multipart_misc_method(client, "get_txs");
    assert!(
        txs.contains("id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,"),
        "items naming a Parameter Object are text: {txs}"
    );
    assert!(txs.contains("            id=[],\n"), "{txs}");
    assert!(
        txs.contains(
            "tag: typing.Optional[typing.Union[typing.Any, typing.Sequence[typing.Any]]] = None,"
        ),
        "{txs}"
    );
    let errors = &files["src/acme/errors/raw_client.py"];
    assert!(
        errors.contains("from .not_found_error import NotFoundError\n")
            && !errors.contains("..errors."),
        "an `errors` group imports its exceptions as siblings: {errors}"
    );
    let portal = &files["src/acme/portal/raw_client.py"];
    assert!(
        !multipart_misc_method(portal, "create_token").contains("content-type"),
        "a mostly-`readOnly` body echoed back drops its content type: {portal}"
    );
    assert!(
        multipart_misc_method(portal, "create_scoped_token")
            .contains("\"content-type\": \"application/json\","),
        "{portal}"
    );
}

/// An XML child named with a prefix no namespace declares is not sampled; an
/// unprefixed one is.
#[test]
fn spec_pool_xml_children_with_an_undeclared_prefix_are_not_sampled() {
    let files = render(
        r##"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /feed:
    get:
      operationId: getFeed
      responses:
        "200":
          description: ok
          content:
            application/xml:
              schema: {$ref: "#/components/schemas/Feed"}
  /playlist:
    get:
      operationId: getPlaylist
      responses:
        "200":
          description: ok
          content:
            application/xml:
              schema: {$ref: "#/components/schemas/Playlist"}
components:
  schemas:
    PeerLink:
      type: object
      xml: {name: "media:peerLink"}
      properties:
        href: {type: string, xml: {attribute: true}}
    Track:
      type: object
      xml: {name: track}
      properties:
        href: {type: string, xml: {attribute: true}}
    Clip:
      type: object
      xml: {name: clip}
      properties:
        url: {type: string, xml: {attribute: true}}
    Feed:
      type: array
      xml: {wrapped: true, name: channel}
      items:
        type: object
        xml: {name: item}
        properties:
          link: {type: string}
          "media:group":
            type: array
            items:
              anyOf: [{$ref: "#/components/schemas/PeerLink"}]
    Playlist:
      type: object
      xml: {name: playlist}
      properties:
        entries:
          type: array
          items:
            anyOf:
              - $ref: "#/components/schemas/Track"
              - $ref: "#/components/schemas/Clip"
"##,
    );
    let item = &files["tests/xml/test_xml_feed_item.py"];
    assert!(
        item.contains("    parsed = FeedItem.from_xml(\"<item />\")\n"),
        "{item}"
    );
    assert!(!item.contains("media:"), "{item}");
    assert!(files["tests/xml/test_xml_playlist.py"].contains("<track />"));
}

/// Every Python module of the measurement `docs/fern-measurements/{case}`'s
/// committed Fern tree, matched by crozier's in-process rendering of its
/// document, the catalogued departures aside.
fn measured_tree_matches(case: &str) {
    let root = Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("docs/fern-measurements")
        .join(case);
    let source = root.join("openapi.yml");
    let files = render_project(
        &std::fs::read_to_string(&source).unwrap(),
        "fern",
        "default-package-name",
    );
    let tree = root.join("fern-expected");
    let mut paths = Vec::new();
    python_files_below(&tree.join("src/fern"), &mut paths);
    assert!(!paths.is_empty(), "{case} holds no Fern module");
    let expected: Vec<(String, String)> = paths
        .iter()
        .map(|path| {
            let rel = path.strip_prefix(&tree).unwrap().to_string_lossy();
            (
                rel.replace('\\', "/"),
                std::fs::read_to_string(path).unwrap(),
            )
        })
        .collect();
    let context = crozier::departures::Context::from_sources(
        expected
            .iter()
            .map(|(rel, text)| (rel.as_str(), text.as_str())),
        files
            .iter()
            .map(|(rel, text)| (rel.as_str(), text.as_str())),
    )
    .with_source_document(crozier::openapi::load(&source).unwrap());
    for (rel, fern) in &expected {
        let actual = files
            .get(rel)
            .unwrap_or_else(|| panic!("{case}: crozier does not render {rel}"));
        let compared = crozier::parity::compare_file(&context, rel, actual, fern)
            .unwrap_or_else(|error| panic!("{case}: {rel}: {error}"));
        assert!(
            compared.matches(),
            "{case}: {rel}\n{}",
            compared.diff().unwrap_or_default()
        );
    }
}

/// The request bodies a method takes and sends: open, typed and untyped forms,
/// binary media, converted arrays, bounded scalars, `multipart/mixed` and
/// discriminated bases.
#[test]
fn request_bodies_sent_match_the_measured_tree() {
    measured_tree_matches("bodies-responses/request-bodies-sent");
}

/// The type, arguments and worked example of a method's request body, one shape per
/// cause of the `request-bodies-typed` group, and a component spelling "or null" twice.
#[test]
fn typed_request_bodies_match_the_measured_tree() {
    measured_tree_matches("bodies-responses/request-bodies-typed");
    measured_tree_matches("bodies-responses/nullable-null-member-body");
}

/// Unions under a property's maps, arrays and bare `const`s, each hoisted under
/// its container's path.
#[test]
fn nested_union_members_match_the_measured_tree() {
    measured_tree_matches("type-lowering/union-member-lowering");
}

/// Operation and path-item servers, which make the environment a class of
/// several URLs and have each request name its own.
#[test]
fn multi_url_environments_match_the_measured_tree() {
    measured_tree_matches("handed-off/client-structure/environment-shape");
}

/// `multipart-allof-ref-required-only-member`, `schemaless-multipart-body-ignored`
/// and `items-without-type-body-is-unknown`: the shapes of REvoCompute's
/// `submitTask`, shortlinker's `import_links` and dproofreaders' `PUT
/// …/holdstates`, whose lines are their goldens' (`revocompute`,
/// `apts-shortlinker`, `dproofreaders-api`).
#[test]
fn multipart_and_untyped_bodies_take_what_their_schemas_declare() {
    let spec = r##"openapi: 3.0.3
info: {title: Compute, version: "1"}
paths:
  /tasks:
    post:
      operationId: submitTask
      tags: [tasks]
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              allOf:
                - $ref: "#/components/schemas/TaskForm"
                - required: [task_type]
      responses: {"204": {description: ok}}
  /tasks/{kind}:
    post:
      operationId: submitKind
      tags: [tasks]
      parameters:
        - {name: kind, in: path, required: true, schema: {type: string}}
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema: {$ref: "#/components/schemas/TaskForm"}
      responses: {"204": {description: ok}}
  /tasks/noted:
    post:
      operationId: submitNoted
      tags: [tasks]
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              allOf:
                - $ref: "#/components/schemas/TaskForm"
                - required: [note]
                  properties: {note: {type: string}}
      responses: {"204": {description: ok}}
  /links/import:
    post:
      operationId: importLinks
      tags: [links]
      requestBody: {content: {multipart/form-data: {}}}
      responses: {"204": {description: ok}}
  /holdstates:
    put:
      operationId: setHoldstates
      tags: [holds]
      requestBody:
        required: true
        content:
          application/json:
            schema: {items: {type: string}}
      responses: {"204": {description: ok}}
components:
  schemas:
    TaskForm:
      type: object
      properties:
        files: {type: array, items: {type: string, format: binary}}
        task_type: {type: string}
        workspace: {type: string}
"##;
    let files = render(spec);
    let tasks = &files["src/acme/tasks/raw_client.py"];
    let submit = multipart_misc_method(tasks, "submit_task");
    // The member's name is required of the component's parts, the rest optional.
    for line in [
        "        task_type: str,\n",
        "        files: typing.Optional[typing.List[core.File]] = OMIT,\n",
        "        workspace: typing.Optional[str] = OMIT,\n",
        "                \"task_type\": task_type,\n",
        "                **({\"files\": files} if files is not None else {}),\n",
    ] {
        assert!(submit.contains(line), "{line:?} in\n{submit}");
    }
    // The body that posts the component whole requires nothing of it.
    let kind = multipart_misc_method(tasks, "submit_kind");
    assert!(
        kind.contains("        task_type: typing.Optional[str] = OMIT,\n"),
        "{kind}"
    );
    // A member declaring a property of its own drops the component's parts.
    let noted = multipart_misc_method(tasks, "submit_noted");
    assert!(
        noted.contains("\"note\": note,") && !noted.contains("task_type"),
        "{noted}"
    );
    // The component stays a public type though both methods lay it out.
    assert!(files["src/acme/types/task_form.py"].contains("class TaskForm("));

    let import = multipart_misc_method(&files["src/acme/links/raw_client.py"], "import_links");
    assert!(
        import.contains(
            "def import_links(self, *, request_options: typing.Optional[RequestOptions] = None)"
        ),
        "a schemaless multipart body takes no argument: {import}"
    );
    assert!(
        !import.contains("            data={") && !import.contains("            files={"),
        "{import}"
    );

    let holds = multipart_misc_method(&files["src/acme/holds/raw_client.py"], "set_holdstates");
    assert!(
        holds.contains("self, *, request: typing.Any, request_options: "),
        "`items` without `type: array` says nothing: {holds}"
    );
    assert!(
        holds.contains("            json=request,\n") && !holds.contains("content-type"),
        "{holds}"
    );
}

/// `core-tag-collides-with-core-package` (Rebecca): a group named `core` shares
/// the runtime's package, whose lazy loader exports both.
#[test]
fn a_core_group_merges_its_exports_into_the_runtime_package() {
    let files = render(
        r##"openapi: 3.0.3
info: {title: Access, version: "1"}
paths:
  /core/operators:
    get:
      operationId: resolveOperators
      tags: [core]
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                type: object
                properties: {name: {type: string}}
"##,
    );
    let init = &files["src/acme/core/__init__.py"];
    assert!(
        init.contains(
            "if typing.TYPE_CHECKING:\n    from .types import ResolveOperatorsResponse\n    from .api_error import ApiError\n"
        ),
        "{init}"
    );
    for entry in [
        "    \"ApiError\": \".api_error\",\n",
        "    \"ResolveOperatorsResponse\": \".types\",\n",
        "    \"UniversalBaseModel\",\n",
        "    \"ResolveOperatorsResponse\",\n",
    ] {
        assert!(init.contains(entry), "{entry:?} in\n{init}");
    }
}

/// `nullable-map-oneof-value` (uptimerobot's `MonitorDto.customHttpHeaders`): a
/// nullable map names its value union and makes each value optional, one that
/// tags its members a discriminated union. A `paths` key that is a list
/// declares no operation (`didhub-api`'s misplaced `security`).
#[test]
fn nullable_map_unions_are_named_and_a_list_under_paths_is_no_route() {
    let spec = r##"openapi: 3.0.3
info: {title: Monitors, version: "1"}
paths:
  /monitors:
    get:
      operationId: getMonitor
      tags: [monitors]
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Monitor"}
  security:
    - bearerAuth: []
components:
  schemas:
    Monitor:
      type: object
      properties:
        customHeaders:
          type: object
          nullable: true
          additionalProperties:
            oneOf: [{type: string}, {type: number}]
        checks:
          type: object
          nullable: true
          additionalProperties:
            oneOf:
              - $ref: "#/components/schemas/Ping"
              - $ref: "#/components/schemas/Probe"
            discriminator:
              propertyName: kind
              mapping:
                ping: "#/components/schemas/Ping"
                probe: "#/components/schemas/Probe"
    Ping:
      type: object
      required: [kind]
      properties: {kind: {type: string}, host: {type: string}}
    Probe:
      type: object
      required: [kind]
      properties: {kind: {type: string}, port: {type: integer}}
"##;
    let files = render(spec);
    let monitor = &files["src/acme/types/monitor.py"];
    for value in ["MonitorCustomHeadersValue", "MonitorChecksValue"] {
        assert!(
            monitor.contains(&format!(
                "typing.Optional[typing.Dict[str, typing.Optional[{value}]]]"
            )),
            "{value} in\n{monitor}"
        );
    }
    assert!(files["src/acme/types/monitor_custom_headers_value.py"]
        .contains("MonitorCustomHeadersValue = typing.Union[str, float]"));
    assert!(files["src/acme/types/monitor_checks_value.py"]
        .contains("class MonitorChecksValue_Ping(UniversalBaseModel):"));
    assert!(files["src/acme/monitors/client.py"].contains("def get_monitor("));
    // Only the list is no route: the same document without it is the same SDK.
    let routed = render(&spec.replace("  security:\n    - bearerAuth: []\n", ""));
    assert_eq!(files, routed);
}

/// A mapped base's wrapper is worked with its `Base` fields too: after the
/// member's own in the docstring, before them in `reference.md`, as xata's
/// `BranchCreationDetails_Inherit(Base)` is in the certified pair's tree. A
/// declared example is the value, else the type's; an optional field without one
/// is left out.
#[test]
fn a_mapped_base_wrapper_is_worked_with_its_base_fields() {
    let files = render(
        r##"openapi: 3.0.3
info: {title: Beacons, version: "1"}
paths:
  /beacons:
    post:
      operationId: raiseBeacon
      tags: [beacons]
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: "#/components/schemas/Beacon"}
      responses: {"204": {description: Raised}}
components:
  schemas:
    Beacon:
      type: object
      required: [name, place, kind]
      properties:
        name: {type: string, example: harbour}
        place: {type: string}
        note: {type: string}
        kind: {type: string}
      discriminator:
        propertyName: kind
        mapping:
          steady: "#/components/schemas/SteadyBeacon"
          flashing: "#/components/schemas/FlashingBeacon"
    SteadyBeacon:
      allOf:
        - {$ref: "#/components/schemas/Beacon"}
        - {type: object, required: [lens], properties: {lens: {type: string}}}
    FlashingBeacon:
      allOf:
        - {$ref: "#/components/schemas/Beacon"}
        - {type: object, required: [interval], properties: {interval: {type: number}}}
"##,
    );
    let worked = |file: &str| -> Vec<String> {
        let text = &files[file];
        text.split_once("request=Beacon_Steady(")
            .unwrap_or_else(|| panic!("{file} works no wrapper: {text}"))
            .1
            .lines()
            .skip(1)
            .map(|line| line.trim().to_string())
            .take_while(|line| !line.starts_with(')'))
            .collect()
    };
    assert_eq!(
        worked("src/acme/beacons/client.py"),
        ["lens=\"lens\",", "name=\"harbour\",", "place=\"string\","]
    );
    assert_eq!(
        worked("reference.md"),
        ["name=\"harbour\",", "place=\"string\",", "lens=\"lens\","]
    );
}

/// Annotated components in query parameters: an enum and an object are copied
/// under the parameter's name, a scalar keeps its type, and an annotated member
/// of a union is the component itself.
#[test]
fn annotated_query_parameters_copy_enums_and_objects_and_name_union_members() {
    let files = render(
        r#"openapi: 3.0.3
info: { title: Ferry API, version: 1.0.0 }
paths:
  /crossings:
    get:
      operationId: listCrossings
      tags: [crossings]
      parameters:
        - name: Decks
          in: query
          schema:
            type: array
            items: { allOf: [{ $ref: '#/components/schemas/Deck' }, { xml: { name: Deck } }] }
        - name: DeckKeys
          in: query
          schema:
            type: array
            items: { allOf: [{ $ref: '#/components/schemas/DeckKey' }, { xml: { name: DeckKey } }] }
        - name: tide
          in: query
          schema: { allOf: [{ $ref: '#/components/schemas/Tide' }, { default: high }] }
        - name: berth
          in: query
          schema:
            anyOf:
              - { title: Berth, allOf: [{ $ref: '#/components/schemas/Deck' }] }
              - { type: array, items: { $ref: '#/components/schemas/Deck' } }
      responses:
        '200': { description: OK, content: { application/json: { schema: { type: string } } } }
components:
  schemas:
    Deck: { type: object, properties: { level: { type: integer } } }
    DeckKey: { type: string }
    Tide: { type: string, enum: [high, low] }
"#,
    );
    let raw = &files["src/acme/crossings/raw_client.py"];
    for parameter in [
        "typing.Union[ListCrossingsRequestDecksItem, typing.Sequence[ListCrossingsRequestDecksItem]]",
        "deck_keys: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,",
        "tide: typing.Optional[ListCrossingsRequestTide] = None,",
        "berth: typing.Optional[ListCrossingsRequestBerth] = None,",
    ] {
        assert!(raw.contains(parameter), "{parameter}\n{raw}");
    }
    assert!(
        files["src/acme/types/list_crossings_request_berth.py"]
            .contains("ListCrossingsRequestBerth = typing.Union[Deck, typing.List[Deck]]"),
        "{}",
        files["src/acme/types/list_crossings_request_berth.py"]
    );
}

/// Response shapes: an event's member is its model only while `event` and `data`
/// are all it has, an array of arrays names the union at its bottom, and an
/// error's binary string is text.
#[test]
fn event_members_nested_items_and_binary_errors_take_their_response_types() {
    let stream = |extra: &str| {
        render(
            &r#"openapi: 3.1.0
info: { title: Ferry API, version: 1.0.0 }
paths:
  /signals:
    get:
      operationId: watchSignals
      tags: [signals]
      responses:
        '200':
          description: Events
          content:
            text/event-stream:
              schema:
                oneOf:
                  - { type: object, properties: { event: { type: string, enum: [docked] }, data: { $ref: '#/components/schemas/Deck' }EXTRA } }
                  - { type: object, properties: { event: { type: string, enum: [sailed] }, data: { $ref: '#/components/schemas/Buoy' } } }
        '502': { description: Bad, content: { application/octet-stream: { schema: { type: string, format: binary } } } }
  /soundings:
    get:
      operationId: listSoundings
      tags: [signals]
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema:
                type: array
                items: { type: [array, 'null'], items: { type: array, items: { oneOf: [{ type: string }, { type: integer }] } } }
components:
  schemas:
    Deck: { type: object, properties: { level: { type: integer } } }
    Buoy: { type: object, properties: { lamp: { type: string } } }
"#
            .replace("EXTRA", extra),
        )
    };
    let files = stream("");
    let raw = &files["src/acme/signals/raw_client.py"];
    for (event, model) in [
        ("docked", "WatchSignalsResponseDocked"),
        ("sailed", "WatchSignalsResponseSailed"),
    ] {
        assert!(
            raw.contains(&format!("if _sse.event == \"{event}\":")),
            "{raw}"
        );
        assert!(raw.contains(&format!("type_={model},")), "{raw}");
    }
    assert!(
        raw.contains(
            "typing.List[typing.Optional[typing.List[typing.List[ListSoundingsResponseItemItemItem]]]]"
        ),
        "{raw}"
    );
    assert!(files["src/acme/errors/bad_gateway_error.py"].contains("body: str, headers:"));

    let files = stream(", shard: { type: integer }");
    let raw = &files["src/acme/signals/raw_client.py"];
    assert!(!raw.contains("_sse.event =="), "{raw}");
    assert!(raw.contains("type_=WatchSignalsResponse,"), "{raw}");
}

/// Schemas the pair reads as unknown or as text: an item holding a `null`
/// property, a union of nothing but one empty schema or of references the
/// document lacks, an untyped numeric enum beside alternatives, and a list whose
/// alternatives are all strings, binary or not.
#[test]
fn nulls_empty_members_and_binary_items_lower_to_unknown_or_text() {
    let files = render(
        r##"openapi: 3.1.0
info: { title: Ferry API, version: 1.0.0 }
paths:
  /manifests:
    get:
      operationId: getManifest
      responses:
        '200': { description: OK, content: { application/json: { schema: { $ref: '#/components/schemas/Manifest' } } } }
components:
  schemas:
    Changes:
      type: array
      items: { type: object, properties: { op: { type: string }, value: null } }
    Manifest:
      type: object
      properties:
        changes: { $ref: '#/components/schemas/Changes' }
        outcome: { anyOf: [{}] }
        evidence: { anyOf: [{ $ref: '#/$defs/Photo' }, { $ref: '#/$defs/Scan' }] }
        level: { oneOf: [{ type: string }, { type: number }], enum: [0, 1] }
        pages:
          anyOf:
            - type: array
              items: { anyOf: [{ type: string, format: binary }, { type: string, contentMediaType: application/octet-stream }] }
            - { type: integer }
"##,
    );
    assert!(
        files["src/acme/types/changes.py"].contains("Changes = typing.List[typing.Any]"),
        "{}",
        files["src/acme/types/changes.py"]
    );
    assert!(!files.contains_key("src/acme/types/changes_item.py"));
    let manifest = &files["src/acme/types/manifest.py"];
    for field in [
        "outcome: typing.Optional[typing.Any] = None",
        "evidence: typing.Optional[typing.Any] = None",
        "level: typing.Optional[str] = None",
        "pages: typing.Optional[ManifestPages] = None",
    ] {
        assert!(manifest.contains(field), "{field}\n{manifest}");
    }
    assert!(
        files["src/acme/types/manifest_pages.py"]
            .contains("ManifestPages = typing.Union[typing.List[str], int]"),
        "{}",
        files["src/acme/types/manifest_pages.py"]
    );
}

/// Render `spec` and assert that each file holds each fragment, both with their
/// whitespace collapsed, since the generator's own output is not wrapped.
#[track_caller]
fn rendered_with(
    spec: &str,
    expected: &[(&str, &str)],
) -> std::collections::BTreeMap<String, String> {
    let files = render_project(spec, "fern", "default-package-name");
    let flat = |text: &str| text.split_whitespace().collect::<String>();
    for (rel, fragment) in expected {
        let text = files.get(*rel).unwrap_or_else(|| panic!("no {rel}"));
        assert!(
            flat(text)
                .replace(",)", ")")
                .replace(",}", "}")
                .contains(&flat(fragment)),
            "{rel}: no `{fragment}` in\n{text}"
        );
    }
    files.into_iter().collect()
}

/// What surrounds a request body — its content type, its form parts, its names and
/// its worked values — over the document `spec_pool_request_details.rs` drives
/// through the binary, whose tests name each cause.
#[test]
fn request_call_details_follow_the_certified_pair() {
    let raw = "src/fern/raw_client.py";
    let client = "src/fern/client.py";
    let files = rendered_with(
        include_str!("../crates/crozier-e2e/tests/e2e/spec_pool_request_details.yml"),
        &[
            (client, "group_ids=[\"admins\", \"editors\"]"),
            (raw, "\"content-type\": \"application/json\", \"Accept-Language\": \"en-GB\""),
            (raw, "\"content-type\": \"application/json\", \"X-Label-Format\": \"pdf\""),
            (raw, "\"uploads\": (None, json.dumps(jsonable_encoder(uploads)), \"application/octet-stream\")"),
            (raw, "\"offsets\": (None, jsonable_encoder(offsets), \"application/octet-stream\")"),
            (raw, "approved: typing.Optional[bool] = OMIT"),
            (raw, "resources/{encode_path_param(node_)}"),
            (client, "node_=\"node\""),
            ("src/fern/types/get_promotion_response.py", "class GetPromotionResponse(UniversalBaseModel)"),
            (client, "emails=Emails(primary=\"ada@example.com\")"),
            (client, "workspace_id=\"workspace_id\""),
            (raw, "\"files\": jsonable_encoder(files) if files is not OMIT else OMIT"),
            (client, "resource_type=\"resource_type\", issue=\"issue\""),
            (raw, "data={\"logo\": logo"),
            ("src/fern/themes/types/post_theme_changed_payload.py", "class PostThemeChangedPayload"),
            ("src/fern/types/post_theme_untagged_payload.py", "class PostThemeUntaggedPayload"),
            (raw, "\"email\": report_error_request_email"),
            (client, "request=[[48.5, 9.25], [1.5, 2.5]]"),
            (raw, "file: typing.List[core.File]"),
        ],
    );
    let json_header = |method: &str| {
        let text = &files[raw];
        let start = text.find(&format!("def {method}(")).unwrap();
        let body = &text[start..];
        body[..body.find("try:").unwrap()].contains("\"content-type\": \"application/json\"")
    };
    for (method, states) in [
        ("calculate_rates", true),
        ("find_points", false),
        ("create_database", true),
        ("put_database", false),
        ("delete_subscribers", false),
        ("block_subscribers", false),
    ] {
        assert_eq!(json_header(method), states, "{method}");
    }
}

/// The causes the `request-call-details` goldens hold (`sinch_contacts`,
/// `froglet`, `claudius_sdk`, `mojaloop_connection_manager`,
/// `ballerina_paypal_payments`, `latere_apps`, `mem0_search`, `speakeasy_blah`),
/// each reduced to the shape that decides it.
#[test]
fn request_bodies_read_their_components_as_the_certified_pair_does() {
    let raw = "src/fern/raw_client.py";
    let client = "src/fern/client.py";
    let spec = r##"openapi: 3.0.3
info: {title: Harbor, version: "1"}
paths:
  /berths/{id}:
    patch:
      operationId: updateBerth
      parameters: [{name: id, in: path, required: true, schema: {type: string}}]
      requestBody:
        required: true
        content: {application/json: {schema: {$ref: "#/components/schemas/UpdateBerth"}}}
      responses: {"204": {description: ok}}
  /manifests:
    post:
      operationId: publishManifest
      requestBody:
        required: true
        content: {application/json: {schema: {$ref: "#/components/schemas/Manifest"}}}
      responses: {"204": {description: ok}}
  /signals:
    get:
      operationId: listSignals
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                type: object
                additionalProperties:
                  type: array
                  items: {type: object, required: [label], properties: {label: {type: string}}}
  /ingress:
    post:
      operationId: createIngress
      requestBody:
        required: true
        content: {application/json: {schema: {$ref: "#/components/schemas/CreateIngress"}}}
      responses: {"204": {description: ok}}
  /captures/{capture_id}:
    post:
      operationId: capture
      parameters: [{name: capture_id, in: path, required: true, schema: {type: string}}]
      requestBody:
        required: true
        content: {application/json: {schema: {$ref: "#/components/schemas/Capture"}}}
      responses: {"204": {description: ok}}
  /apps:
    post:
      operationId: createApp
      requestBody:
        required: false
        content: {application/json: {schema: {$ref: "#/components/schemas/AppCreate"}}}
      responses: {"204": {description: ok}}
  /search:
    post:
      operationId: search
      x-codegen-request-body-name: data
      requestBody:
        required: true
        content: {application/json: {schema: {$ref: "#/components/schemas/Search"}}}
      responses: {"204": {description: ok}}
  /forms:
    post:
      operationId: sendForm
      requestBody:
        required: true
        content:
          application/x-www-form-urlencoded:
            schema: {type: object, properties: {strings: {type: string, description: ""}}}
      responses: {"204": {description: ok}}
components:
  schemas:
    Berth: {type: object, required: [id], properties: {id: {type: string}}}
    UpdateBerth: {allOf: [{$ref: "#/components/schemas/Berth"}]}
    Manifest:
      type: object
      required: [name, holds]
      properties:
        name: {type: string}
        holds: {type: array, items: {type: string}}
      example: {name: Tern, holds: []}
    CreateIngress: {$ref: "#/components/schemas/Ingress"}
    Ingress:
      description: An ingress
      allOf: [{$ref: "#/components/schemas/UrlEntry"}]
    UrlEntry: {type: object, required: [url], properties: {url: {type: string}}}
    Purchase:
      type: object
      properties: {invoice_id: {type: string}, note: {type: string}}
    Instruction:
      type: object
      properties: {fee: {type: string}, invoice_id: {type: string}}
    Capture:
      allOf:
        - {$ref: "#/components/schemas/Purchase"}
        - {$ref: "#/components/schemas/Instruction"}
      example: {invoice_id: INV-1, note: Thanks, fee: "2"}
    AppCreate:
      type: object
      description: An app
      required: [name]
      properties: {name: {type: string}}
      example: {name: tern}
    Search:
      type: object
      description: A search
      required: [query]
      properties: {query: {type: string}}
"##;
    let files = rendered_with(
        spec,
        &[
            (raw, "id_: str, *, id: str"),
            (client, "name=\"Tern\", holds=[\"holds\"]"),
            (
                raw,
                "typing.Dict[str, typing.List[ListSignalsResponseValueItem]]",
            ),
            (raw, "def create_ingress(self, *, url: str"),
            (client, "note=\"Thanks\", fee=\"2\", invoice_id=\"INV-1\""),
            (
                raw,
                "json={\"name\": name}, headers={\"content-type\": \"application/json\"}",
            ),
            (
                raw,
                "json={\"query\": query}, headers={\"content-type\": \"application/json\"}",
            ),
        ],
    );
    assert!(files.contains_key("src/fern/types/list_signals_response_value_item.py"));
    // An empty description is a line of its own under the parameter.
    assert!(
        files[client].contains("strings : typing.Optional[str]\n\n"),
        "{}",
        files[client]
    );
}
