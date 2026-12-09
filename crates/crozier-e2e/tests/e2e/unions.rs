//! The union shapes the hand-written union fixtures prove, driven through the
//! real binary: each fixture's complete certified tree in both enum modes,
//! a retired parameter/reference diagnostic, the two union extensions under
//! both spellings and with conflicting values, and
//! the refusals beside the shapes that now generate.

use std::path::{Path, PathBuf};

use super::{
    departure_ledger, golden_path, golden_tree_failures, probe_artifact_digest, probe_command,
    refusal_run, refused_failures, repo_root, walk_files, GoldenLedger, HANDWRITTEN_DIR,
    PROBE_DOCUMENTS_DIR, PROBE_EXPECTED_DIR,
};

/// Every hand-written union fixture, each with a literals overlay under
/// [`LITERALS_DIR`].
const FIXTURES: [&str; 14] = [
    "atlas-untagged-inline-discriminator",
    "bakery-get-body-member",
    "ferry-mapping-outside-schemas",
    "greenhouse-undiscriminated-unions",
    "harbor-nullable-inline-object",
    "kitchen-nested-mapping-target",
    "library-union-shared-fields",
    "museum-titled-array-items",
    "orchard-dispatch-schemas",
    "pharmacy-nullable-scalar-unions",
    "quiz-nullable-response-union",
    "survey-map-value-union",
    "telescope-renamed-discriminant",
    "thermostat-nullable-member",
];

/// Where each fixture's literals overlay lives: the files of the tree Fern
/// generated with `enum_type` unset that differ from its `fern-expected/`, and
/// a manifest naming the files it omits and the complete tree's digest.
const LITERALS_DIR: &str = "docs/fern-measurements/union-literals";
/// The directory in each fixture's entry that holds Fern's overlay tree.
const OVERLAY_DIR: &str = "fern-expected";
/// Retired fallback retained as complete-tree diagnostic evidence.
const DIAGNOSTIC_DIR: &str =
    "docs/fern-measurements/combination-diagnostics/orchard-dispatch-schemas";

/// Retired parameter/reference fallback, retained as a complete-tree diagnostic.
const PARAMETER_DIAGNOSTIC_DIR: &str =
    "docs/fern-measurements/combination-diagnostics/harbor-parcel-requests";

const MANIFEST: &str = ".crozier-overlay.json";

/// Every retained diagnostic base and literals overlay the comparisons read,
/// as the compared-goldens inventory records it: its repository-relative path
/// and any file no comparison reads (an overlay manifest).
pub(super) fn compared() -> Vec<(String, Vec<String>)> {
    [
        (format!("{DIAGNOSTIC_DIR}/fern-expected"), Vec::new()),
        (
            format!("{PARAMETER_DIAGNOSTIC_DIR}/fern-expected"),
            Vec::new(),
        ),
    ]
    .into_iter()
    .chain(FIXTURES.iter().map(|name| {
        (
            format!("{LITERALS_DIR}/{name}/{OVERLAY_DIR}"),
            vec![MANIFEST.to_string()],
        )
    }))
    .collect()
}

/// Fixtures kept as `measured` probe trees rather than hand-written fixtures:
/// their arm left the site table when crozier stopped branching on it, or a
/// registered real specification now reaches it, so they carry no cover, but
/// their Fern trees stay byte-gated here and by Contract A.
const PROBE_FIXTURES: [&str; 6] = [
    "kitchen-nested-mapping-target",
    "library-union-shared-fields",
    "harbor-nullable-inline-object",
    "thermostat-nullable-member",
    "museum-titled-array-items",
    "pharmacy-nullable-scalar-unions",
];

/// A measured probe keeps its document beside the other probes; every other
/// fixture keeps it in its own hand-written directory.
fn fixture_spec(name: &str) -> PathBuf {
    if name == "orchard-dispatch-schemas" {
        return repo_root().join(DIAGNOSTIC_DIR).join("openapi.yml");
    }
    if PROBE_FIXTURES.contains(&name) {
        return repo_root()
            .join(PROBE_DOCUMENTS_DIR)
            .join(format!("{name}.yml"));
    }
    repo_root()
        .join(HANDWRITTEN_DIR)
        .join(name)
        .join("openapi.yml")
}

/// The complete tree Fern generated from [`fixture_spec`].
fn fixture_tree(name: &str) -> PathBuf {
    if name == "orchard-dispatch-schemas" {
        return repo_root().join(DIAGNOSTIC_DIR).join("fern-expected");
    }
    if PROBE_FIXTURES.contains(&name) {
        return repo_root().join(PROBE_EXPECTED_DIR).join(name);
    }
    repo_root()
        .join(HANDWRITTEN_DIR)
        .join(name)
        .join("fern-expected")
}

/// `fixture`'s literals tree: `fern-expected/` less the files the manifest
/// removes, with the overlay laid over it, held to the manifest's digest of the
/// complete tree Fern generated; and the ledger that tree is held to — the
/// overlay's own rows for the files it carries, `fern-expected/`'s for the
/// rest.
fn literals_tree(name: &str) -> Result<(tempfile::TempDir, GoldenLedger), String> {
    let overlay = repo_root().join(LITERALS_DIR).join(name).join(OVERLAY_DIR);
    let text = std::fs::read_to_string(overlay.join(MANIFEST))
        .map_err(|error| format!("{name}: cannot read its literals manifest: {error}"))?;
    let manifest: serde_json::Value = serde_json::from_str(&text)
        .map_err(|error| format!("{name}: invalid literals manifest: {error}"))?;
    let pair = crozier::emit::certified_fern_pair();
    for (key, value) in [
        ("enum_type", "literals"),
        ("base", "fern-expected"),
        ("fern_cli_version", pair.cli),
        ("fern_python_sdk_version", pair.python_sdk),
    ] {
        if manifest[key] != value {
            return Err(format!(
                "{name}: its literals manifest must record {key} `{value}`"
            ));
        }
    }
    let removed: Vec<&str> = manifest["removed"]
        .as_array()
        .ok_or_else(|| format!("{name}: its literals manifest has no `removed` list"))?
        .iter()
        .map(|entry| {
            entry.as_str().ok_or_else(|| {
                format!("{name}: its literals manifest lists a non-path in `removed`: {entry}")
            })
        })
        .collect::<Result<_, _>>()?;
    let tree = tempfile::tempdir().map_err(|error| format!("tempdir: {error}"))?;
    let copy = |from: &Path, rel: &str| -> Result<(), String> {
        let to = tree.path().join(rel);
        std::fs::create_dir_all(to.parent().expect("a file has a parent"))
            .and_then(|()| std::fs::copy(from.join(rel), &to).map(drop))
            .map_err(|error| format!("{name}: cannot copy {rel}: {error}"))
    };
    let base = fixture_tree(name);
    for rel in walk_files(&base) {
        if !removed.contains(&rel.as_str()) {
            copy(&base, &rel)?;
        }
    }
    for rel in walk_files(&overlay) {
        if rel != MANIFEST {
            copy(&overlay, &rel)?;
        }
    }
    let digest = probe_artifact_digest(tree.path())?;
    if manifest["digest"] != digest.as_str() {
        return Err(format!(
            "{name}: the rebuilt literals tree hashes to {digest}, not the {} its manifest \
             records — a committed Fern file changed; restore it",
            manifest["digest"]
        ));
    }
    let own = walk_files(&overlay)
        .into_iter()
        .filter(|rel| rel != MANIFEST)
        .collect();
    let removed: Vec<String> = removed.iter().map(|rel| (*rel).to_string()).collect();
    let ledger = departure_ledger()
        .golden(&format!("{LITERALS_DIR}/{name}/{OVERLAY_DIR}"), &[])
        .and_then(|own_rows| {
            Ok(own_rows.inherit(
                departure_ledger().golden(&golden_path(&base), &[])?,
                own,
                &removed,
            ))
        })
        .map_err(|failures| failures.join("\n"))?;
    Ok((tree, ledger))
}

/// Every way crozier's output over `spec` under `enum_type` fails to match the
/// Fern tree `expected`, held to `ledger`.
fn tree_failures(
    name: &str,
    spec: &Path,
    expected: &Path,
    enum_type: &str,
    ledger: &GoldenLedger,
) -> Vec<String> {
    let out = tempfile::tempdir().expect("tempdir");
    let result = probe_command(spec, out.path())
        .args(["--enum-type", enum_type])
        .output()
        .expect("crozier runs");
    if !result.status.success() {
        return vec![format!(
            "{name}, enum-type={enum_type}: crozier failed: {}",
            String::from_utf8_lossy(&result.stderr)
        )];
    }
    golden_tree_failures(
        &format!("{name}, enum-type={enum_type}"),
        &spec.display().to_string(),
        ledger,
        expected,
        out.path(),
    )
}

/// The retired parameter/reference fallback retains its complete certified tree
/// after its unexhausted fallback is retired; it remains diagnostic evidence.
// llmlint: ignore[expensive_tests_stay_behind_their_own_edge] This diagnostic shares the golden-comparison binary's e2eReads edge. The family-wide graph split is tracked by the drafted follow-up "Give generator replay diagnostics a narrower Nx dependency edge".
#[test]
fn retired_parameter_reference_matches_complete_golden() {
    let root = repo_root().join(PARAMETER_DIAGNOSTIC_DIR);
    let expected = root.join("fern-expected");
    let ledger = departure_ledger()
        .golden(&golden_path(&expected), &[])
        .unwrap_or_else(|failures| panic!("{}", failures.join("\n")));
    let failures = tree_failures(
        "harbor-parcel-requests",
        &root.join("openapi.yml"),
        &expected,
        "python-enums",
        &ledger,
    );
    assert!(failures.is_empty(), "{}", failures.join("\n\n"));
}

/// The ledger rows `fixture`'s committed python-enums tree is held to.
fn fern_expected_ledger(name: &str) -> Result<GoldenLedger, Vec<String>> {
    departure_ledger().golden(&golden_path(&fixture_tree(name)), &[])
}

/// Each fixture's complete certified tree, Python enums and literals, byte-equal
/// to crozier's under the same setting through `src/parity.rs` and the
/// catalogued departures alone.
#[test]
fn union_shapes_match_complete_goldens_in_both_enum_modes() {
    let mut failures = Vec::new();
    for name in FIXTURES {
        let spec = fixture_spec(name);
        failures.extend(matches_golden(name, &spec));
        match literals_tree(name) {
            Ok((tree, ledger)) => {
                failures.extend(tree_failures(name, &spec, tree.path(), "literals", &ledger))
            }
            Err(error) => failures.push(error),
        }
    }
    assert!(failures.is_empty(), "{}", failures.join("\n\n"));
}

/// The literals overlays are exactly the fixtures': one per fixture, and none
/// beside them where no test would read it.
#[test]
fn union_literals_overlays_are_exactly_the_fixtures() {
    let mut found: Vec<String> = std::fs::read_dir(repo_root().join(LITERALS_DIR))
        .expect("the literals overlays are committed")
        .map(|entry| {
            entry
                .expect("entry")
                .file_name()
                .to_string_lossy()
                .into_owned()
        })
        .filter(|name| name != "README.md")
        .collect();
    found.sort();
    assert_eq!(found, FIXTURES);
}

/// A spelling variant of a committed fixture (alias, conflict, bare) kept off
/// the fixture itself, whose golden certifies only its own bytes; hold the
/// returned directory until crozier has read the path.
fn edited(name: &str, edit: impl Fn(&str) -> String) -> (tempfile::TempDir, PathBuf) {
    let text = std::fs::read_to_string(fixture_spec(name)).expect("fixture");
    let dir = tempfile::tempdir().expect("tempdir");
    let path = dir.path().join("openapi.yml");
    std::fs::write(&path, edit(&text)).expect("write the edited document");
    (dir, path)
}

/// Each `x-fern-<stem>: <value>` line of `text` respelled by `with`, which is
/// handed the line's indentation and value.
fn respell(text: &str, stem: &str, with: impl Fn(&str, &str) -> String) -> String {
    let key = format!("x-fern-{stem}: ");
    let mut seen = 0;
    let lines: Vec<String> = text
        .lines()
        .map(|line| match line.trim_start().strip_prefix(&key) {
            Some(value) => {
                seen += 1;
                with(&line[..line.len() - line.trim_start().len()], value)
            }
            None => line.to_string(),
        })
        .collect();
    assert!(seen > 0, "the fixture writes no {key}");
    lines.join("\n") + "\n"
}

/// The fixture's certified tree against crozier over `spec`, Python enums.
fn matches_golden(name: &str, spec: &Path) -> Vec<String> {
    match fern_expected_ledger(name) {
        Ok(ledger) => tree_failures(name, spec, &fixture_tree(name), "python-enums", &ledger),
        Err(failures) => failures,
    }
}

/// `x-crozier-discriminated` and the discriminator's `x-crozier-property-name`
/// are read exactly as their Fern spellings, and the crozier spelling wins when
/// a node carries both with different values: each edit below must still match
/// the tree Fern generated from the `x-fern-*` document, while the losing value
/// alone is shown to change the output.
#[test]
fn union_extension_aliases_match_and_win() {
    for (name, stem, losing) in [
        ("greenhouse-undiscriminated-unions", "discriminated", "true"),
        (
            "telescope-renamed-discriminant",
            "property-name",
            "signalKind",
        ),
    ] {
        let (_alias_dir, alias) = edited(name, |text| {
            respell(text, stem, |indent, value| {
                format!("{indent}x-crozier-{stem}: {value}")
            })
        });
        let failures = matches_golden(name, &alias);
        assert!(
            failures.is_empty(),
            "{name}, x-crozier-{stem}: {}",
            failures.join("\n")
        );

        let (_conflict_dir, conflict) = edited(name, |text| {
            respell(text, stem, |indent, value| {
                format!("{indent}x-fern-{stem}: {losing}\n{indent}x-crozier-{stem}: {value}")
            })
        });
        let failures = matches_golden(name, &conflict);
        assert!(
            failures.is_empty(),
            "{name}, both spellings: {}",
            failures.join("\n")
        );

        let (_losing_dir, losing_only) = edited(name, |text| {
            respell(text, stem, |indent, _| {
                format!("{indent}x-fern-{stem}: {losing}")
            })
        });
        assert!(
            !matches_golden(name, &losing_only).is_empty(),
            "{name}: x-fern-{stem}: {losing} alone generates the same tree, so the conflict \
             above proves nothing"
        );
    }
}

/// Both extensions are documented in the reference's vendor-extension table
/// under both spellings.
#[test]
fn union_extensions_are_documented_under_both_spellings() {
    let reference = std::fs::read_to_string(repo_root().join("docs/fern-reference.md"))
        .expect("docs/fern-reference.md");
    for stem in ["discriminated", "property-name"] {
        assert!(
            reference.lines().any(|row| row.starts_with('|')
                && row.contains(&format!("`x-fern-{stem}`"))
                && row.contains(&format!("`x-crozier-{stem}`"))
                && row.contains("iscriminat")),
            "docs/fern-reference.md has no vendor-extension row naming x-fern-{stem} and \
             x-crozier-{stem} for a discriminated union"
        );
    }
}

/// The refusals beside the shapes that now generate: a non-identifier
/// discriminant with no declared Python name is still refused, and the
/// union-member body is still refused when the operation is a POST, in both
/// modes, while the fixtures' own documents generate.
#[test]
fn union_refusal_controls_hold_beside_the_generating_shapes() {
    let crozier = super::crozier;
    let (_bare_dir, bare) = edited("telescope-renamed-discriminant", |text| {
        text.lines()
            .filter(|line| {
                !line
                    .trim_start()
                    .starts_with("x-fern-property-name: targetClass")
            })
            .collect::<Vec<_>>()
            .join("\n")
            + "\n"
    });
    let (_post_dir, post) = edited("bakery-get-body-member", |text| {
        text.replacen(
            "  /loaves/preview:\n    get:",
            "  /loaves/preview:\n    post:",
            1,
        )
    });
    for (spec, class, element) in [
        (
            &bare,
            "discriminant-value-unsuitable",
            "#/components/schemas/Target discriminant \"$class\"",
        ),
        (&post, "type-not-defined", "components/schemas/Loaf/oneOf/0"),
    ] {
        for strict in [false, true] {
            let run = refusal_run(&crozier, spec, strict).expect("crozier runs");
            let failures = refused_failures(class, &run, element, strict);
            assert!(failures.is_empty(), "{class}: {}", failures.join("\n"));
        }
    }
    for name in ["telescope-renamed-discriminant", "bakery-get-body-member"] {
        for strict in [false, true] {
            let run = refusal_run(&crozier, &fixture_spec(name), strict).expect("crozier runs");
            assert_eq!(run.code, Some(0), "{name}: {}", run.stderr);
            assert!(!run.files.is_empty(), "{name} wrote nothing");
        }
    }
}

/// A discriminator's declared Python name is trimmed before use, and a blank
/// one declares nothing: padding either spelling still generates the certified
/// tree, while a blank `x-fern-property-name`, or a blank canonical
/// `x-crozier-property-name` beside a usable Fern one (the crozier spelling
/// wins even when blank), leaves the `"$class"` discriminant refused in both
/// modes, as with no declaration at all.
#[test]
fn discriminator_property_names_are_trimmed_and_blanks_declare_nothing() {
    const NAME: &str = "telescope-renamed-discriminant";
    let key = "x-fern-property-name: targetClass";
    for (spelling, padded) in [
        ("x-fern", "x-fern-property-name: '  targetClass  '"),
        ("x-crozier", "x-crozier-property-name: \"\\ttargetClass \""),
    ] {
        let (_dir, spec) = edited(NAME, |text| {
            assert!(text.contains(key), "the fixture writes no {key}");
            text.replacen(key, padded, 1)
        });
        let failures = matches_golden(NAME, &spec);
        assert!(
            failures.is_empty(),
            "a padded {spelling} property name: {}",
            failures.join("\n")
        );
    }

    let crozier = super::crozier;
    let element = "#/components/schemas/Target discriminant \"$class\"";
    for (label, replacement) in [
        (
            "a blank x-fern-property-name",
            "x-fern-property-name: ' '".to_string(),
        ),
        (
            "a blank x-crozier-property-name beside x-fern-property-name: targetClass",
            "x-crozier-property-name: ''\n        x-fern-property-name: targetClass".to_string(),
        ),
    ] {
        let (_dir, spec) = edited(NAME, |text| text.replacen(key, &replacement, 1));
        for strict in [false, true] {
            let run = refusal_run(&crozier, &spec, strict).expect("crozier runs");
            let failures = refused_failures("discriminant-value-unsuitable", &run, element, strict);
            assert!(failures.is_empty(), "{label}: {}", failures.join("\n"));
        }
    }
}

sdk_env_full_schema!("unions.rs";
    // Known defect, emitted by the certified pair too: the first variant's value is also valid under its open sibling.
    union_extension_aliases_match_and_win [
        "POST /observations": "is valid under each of",
    ],
    // Known defect, emitted by the certified pair too: the first variant's value is also valid under its open sibling.
    discriminator_property_names_are_trimmed_and_blanks_declare_nothing [
        "POST /observations": "is valid under each of",
    ],
    retired_parameter_reference_matches_complete_golden,
    // Known defects pinned under ruling a3, exposed by validating this journey's committed or compared documents. Certified pair: Fern matches.
    union_shapes_match_complete_goldens_in_both_enum_modes [
        "POST /tickets": "'grill' is not one of ['pastry']",
        "POST /observations": "is valid under each of {'$ref': '#/components/schemas/GalaxyTarget'}, {'$ref': '#/components/schemas/StarTarge",
    ],
    ;
    "it generates no SDK (a refusal, another command or a repository tool), so it documents no worked call":
    union_literals_overlays_are_exactly_the_fixtures,
    union_extensions_are_documented_under_both_spellings,
    union_refusal_controls_hold_beside_the_generating_shapes,
);
