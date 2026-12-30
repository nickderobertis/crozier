//! The refusal shapes behind the downloaded specs crozier answered otherwise
//! than the certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0): each is
//! refused by its registered class in default and `--fern-strict` generation,
//! writing nothing, beside a near miss both tools generate from. The documents
//! crozier refused and the pair generates from are held by
//! `naming_acceptance.rs`'s `tolerated-document-faults` and by corpus rows
//! 7430 to 7432.

use std::path::{Path, PathBuf};

use super::{crozier, refusal_run, refused_failures, repo_root, FERN_REFUSALS_DIR};

/// `(class, probe, the element crozier's refusal names, near-miss controls)`.
/// Every shape is measured at the pair in `shapes.tsv`, a class's own
/// `probe.yml` in its `fern-refusal.txt`.
const REFUSED: &[(&str, &str, &str, &[&str])] = &[
    // `request-body-without-content`: assetpanda's `requestBody: {}`.
    (
        "request-body-without-content",
        "probe.yml",
        "paths//kilns/{kiln_id}/vent/put/requestBody has no content",
        &["get-control.yml", "empty-content-control.yml"],
    ),
    (
        "request-body-without-content",
        "component-request-body-probe.yml",
        "paths//kilns/{kiln_id}/vent/put/requestBody has no content",
        &[],
    ),
    (
        "request-body-without-content",
        "null-content-probe.yml",
        "paths//kilns/{kiln_id}/vent/post/requestBody has no content",
        &[],
    ),
    (
        "request-body-without-content",
        "delete-probe.yml",
        "paths//kilns/{kiln_id}/vent/delete/requestBody has no content",
        &[],
    ),
    // `grouped-component-schema-reference`.
    (
        "unresolved-schema-reference",
        "grouped-schema-required-probe.yml",
        "#/components/schemas/Payments/Payment",
        &["grouped-schema-optional-control.yml"],
    ),
    // `string-discriminator`: tewhatuora's FHIR searches, whose `source` and
    // `_source` parameters are one name once the discriminator is read.
    (
        "request-property-camelcase-collision",
        "string-discriminator-probe.yml",
        "GET /Linkage parameters \"source\" and \"_source\"",
        &["string-discriminator-control.yml"],
    ),
    // The specs that stopped on crozier's own invalid Python.
    (
        "request-property-camelcase-collision",
        "referenced-body-probe.yml",
        "POST /guests body properties \"groupId\" and \"group_id\" are both the argument group_id",
        &["referenced-body-control.yml"],
    ),
    (
        "request-property-camelcase-collision",
        "json-ld-identifier-probe.yml",
        "POST /guests body properties \"@id\" and \"id\" are both the argument id",
        &[],
    ),
    (
        "generator-lint-failure",
        "body-property-empty-name-probe.yml",
        "POST /guests body property \"\" names no Python argument",
        &[],
    ),
    (
        "generator-lint-failure",
        "query-parameter-empty-name-probe.yml",
        "GET /items query parameter \"\\\"\\\"\" names no Python argument",
        &["query-parameter-punctuated-name-control.yml"],
    ),
    (
        "generator-lint-failure",
        "query-parameter-quoted-name-probe.yml",
        "GET /items query parameter \"\\\"filter\\\"\" is no Python string as Fern writes it",
        &[],
    ),
    (
        "request-property-name-collision",
        "header-x-prefix-probe.yml",
        "POST /rpc/login parameters \"x-authorization\" and \"authorization\" in the headers",
        &["header-x-prefix-control.yml"],
    ),
    // `untyped: non-string key`: chatwoot's integer mapping keys read as text,
    // and its `bad_request_error` beside a 400 is what Fern refuses.
    (
        "type-name-collision",
        "cased-error-component-probe.yml",
        "component schema \"bad_request_error\" and the error an operation answers are both BadRequestError",
        &["exact-error-component-control.yml"],
    ),
    // The documents neither tool can read, which crozier refused by no class.
    (
        "null-component-schema",
        "probe.yml",
        "components/schemas/Settings is null",
        &["empty-schema-control.yml"],
    ),
    (
        "security-scopes-not-list",
        "probe.yml",
        "GET /hours security/bearer is true, not a list of scopes",
        &["null-scopes-control.yml", "document-scopes-control.yml"],
    ),
    (
        "security-scopes-not-list",
        "object-scopes-probe.yml",
        "GET /hours security/bearer is {}, not a list of scopes",
        &[],
    ),
    (
        "length-bound-not-number",
        "probe.yml",
        "components/schemas/Invoice/properties/reference/minLength is the string \"1\"",
        &["number-bound-control.yml"],
    ),
    (
        "unparseable-document",
        "probe.yml",
        "mapping values are not allowed",
        &["quoted-colon-control.yml"],
    ),
    (
        "unparseable-document",
        "duplicate-key-probe.yml",
        "duplicate mapping key: /glazes",
        &[],
    ),
    (
        "unresolved-reference",
        "missing-sibling-parameter-probe.yml",
        "components/parameters/UuidReference",
        &[],
    ),
];

fn shape(class: &str, name: &str) -> PathBuf {
    repo_root().join(FERN_REFUSALS_DIR).join(class).join(name)
}

/// The certified pair's own verdict on a shape: `shapes.tsv`'s, or for a class's
/// `probe.yml` its refusal record.
fn fern_verdict(class: &str, name: &str) -> String {
    let read = |path: &Path| {
        std::fs::read_to_string(path).unwrap_or_else(|error| panic!("{}: {error}", path.display()))
    };
    if name == "probe.yml" {
        let record = read(&shape(class, "fern-refusal.txt"));
        assert!(record.contains("\ndiagnostic: "), "{class}: {record}");
        return "refused".to_owned();
    }
    read(&repo_root().join("docs/openapi-surface/fern-refusals/shapes.tsv"))
        .lines()
        .map(|line| line.split('\t').collect::<Vec<_>>())
        .find(|cells| cells[0] == class && cells[1] == name)
        .unwrap_or_else(|| panic!("{class}/{name} has no shapes.tsv row"))[8]
        .to_owned()
}

/// Each shape is refused in both modes by the class Fern's own diagnostic is
/// registered under, and each near miss generates in both.
#[test]
fn shapes_behind_the_downloaded_refusals_name_their_registered_class() {
    let mut failures = Vec::new();
    for (class, probe, element, controls) in REFUSED {
        assert_eq!(fern_verdict(class, probe), "refused", "{class}/{probe}");
        for strict in [false, true] {
            let run = refusal_run(&crozier, &shape(class, probe), strict).expect("run crozier");
            failures.extend(
                refused_failures(class, &run, element, false)
                    .into_iter()
                    .map(|failure| format!("{probe}: {failure}")),
            );
        }
        for control in *controls {
            assert_eq!(
                fern_verdict(class, control),
                "generates",
                "{class}/{control}"
            );
            for strict in [false, true] {
                let run =
                    refusal_run(&crozier, &shape(class, control), strict).expect("run crozier");
                if run.code != Some(0) || run.files.is_empty() {
                    failures.push(format!("{class}/{control}: {}", run.stderr.trim()));
                }
            }
        }
    }
    assert!(failures.is_empty(), "{}", failures.join("\n"));
}

sdk_env_full_schema!("accepted_specs.rs";
    ;
    "it generates no SDK (a refusal, another command or a repository tool), so it documents no worked call":
    shapes_behind_the_downloaded_refusals_name_their_registered_class,
);
