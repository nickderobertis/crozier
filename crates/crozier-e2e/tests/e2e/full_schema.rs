//! Full-schema validation of the worked calls the journeys generate. A
//! journey asserts what it repairs as text; its `sdk_env_full_schema` twin
//! runs the same journey with `full_schema_generate.py` standing where the
//! crozier binary does, so every SDK the journey generates from a document it
//! wrote is sent through `worked_calls_validate.py`, which runs each documented
//! call against the generated SDK and validates the request it sends against
//! its operation's whole schema (required fields, types, formats, enums and
//! composition) with jsonschema. The twins need httpx, pydantic and jsonschema
//! from PyPI, so they are `sdk_env_*` journeys, run by `just test-sdk-env`.
//!
//! A twin whose journey documents a call its schema rejects, a known defect
//! this run does not correct, pins each such rejection by its operation and
//! the validator's message; it passes only while exactly those rejections
//! occur, so the defect neither spreads nor is corrected unnoticed.
//!
//! Every file of this suite names each of its journeys in one
//! `sdk_env_full_schema!` invocation, as a twin or under the reason it
//! documents no worked call a twin validates;
//! `every_journey_file_registers_its_full_schema_twins` fails for a file that
//! has none, and the invocation's own journey for a journey it leaves out.

use std::cell::{Cell, RefCell};
use std::path::{Path, PathBuf};

thread_local! {
    /// Where the running twin's generations record their validation.
    static RECORDS: RefCell<Option<tempfile::TempDir>> = const { RefCell::new(None) };
    static UNSATISFIABLE: RefCell<Vec<String>> = const { RefCell::new(Vec::new()) };
    static NESTED: Cell<bool> = const { Cell::new(false) };
}

const SCRIPT: &str = "crates/crozier-e2e/tests/e2e/worked_calls_validate.py";
const GENERATE: &str = "crates/crozier-e2e/tests/e2e/full_schema_generate.py";

/// What `full_schema_generate.py` passes the validator the unsatisfiable
/// operations in.
const UNSATISFIABLE_ENV: &str = "CROZIER_FULL_SCHEMA_UNSATISFIABLE";

/// Set on a generation from a committed golden's source staged outside the
/// checkout, naming the golden: `full_schema_generate.py` records it as the
/// replay it is rather than as a document the journey wrote.
pub(crate) const GOLDEN_REPLAY_ENV: &str = "CROZIER_FULL_SCHEMA_GOLDEN_REPLAY";

/// Name operations (`"POST /path"`) whose schema no value satisfies: under the
/// twin, the validator must reject their requests rather than accept them.
/// Called before the generations that document them.
pub(crate) fn unsatisfiable(labels: &[&str]) {
    UNSATISFIABLE
        .with_borrow_mut(|held| held.extend(labels.iter().map(|label| (*label).to_string())));
}

/// The interpreter of the environment the validator runs in.
fn validator_python() -> PathBuf {
    super::python_env_with(
        "crozier-worked-calls-validate",
        &[
            "httpx",
            "pydantic",
            "pytest",
            "jsonschema==4.26.0",
            "PyYAML==6.0.3",
        ],
    )
    .expect("an environment holding httpx, pydantic, jsonschema and PyYAML")
}

/// Run the validator over the tree `out` generated from `spec`.
pub(crate) fn validate(spec: &Path, out: &Path, unsatisfiable: &[String]) -> std::process::Output {
    let mut command = std::process::Command::new(validator_python());
    command
        .arg(super::repo_root().join(SCRIPT))
        .arg(out)
        .arg(spec)
        .env("PYTHONDONTWRITEBYTECODE", "1")
        .env_remove("PYTHONPATH");
    for label in unsatisfiable {
        command.arg("--unsatisfiable").arg(label);
    }
    command.output().expect("run the worked-call validator")
}

/// Under a twin, the command that runs `crozier` and validates what it
/// generates (`full_schema_generate.py`); otherwise `None`.
pub(crate) fn validating_command(crozier: &Path) -> Option<assert_cmd::Command> {
    let records =
        RECORDS.with_borrow(|records| records.as_ref().map(|dir| dir.path().to_owned()))?;
    let mut command = assert_cmd::Command::new(validator_python());
    command
        .arg(super::repo_root().join(GENERATE))
        .arg(records)
        .arg(super::repo_root())
        .arg(crozier)
        .env(
            UNSATISFIABLE_ENV,
            UNSATISFIABLE.with_borrow(|labels| labels.join("\n")),
        );
    Some(command)
}

/// One generation's record, as `full_schema_generate.py` writes it.
#[derive(serde::Deserialize)]
struct Generation {
    status: String,
    #[serde(default)]
    arguments: Vec<String>,
    #[serde(default)]
    stdout: String,
    #[serde(default)]
    stderr: String,
    /// Each request the validator rejected, as it reports it.
    #[serde(default)]
    rejections: Vec<String>,
}

/// A rejection a twin expects: the operation that sends the request and a
/// part of the validator's message, both read in the rejection's line.
pub(crate) type Pin = (&'static str, &'static str);

/// Every generation the running twin recorded.
fn generations() -> Vec<Generation> {
    let Some(dir) =
        RECORDS.with_borrow(|records| records.as_ref().map(|dir| dir.path().to_owned()))
    else {
        return Vec::new();
    };
    let mut found = Vec::new();
    for entry in std::fs::read_dir(&dir).expect("read the twin's records") {
        let path = entry.expect("a record").path();
        let text = std::fs::read_to_string(&path).expect("read a record");
        found.push(
            serde_json::from_str(&text)
                .unwrap_or_else(|error| panic!("{}: {error}: {text}", path.display())),
        );
    }
    found
}

/// Run `journey` with every SDK it generates from a document it wrote
/// validated whole. Every request its schema rejects must be one `pins`
/// names, every pin must name one, and at least one generation must document
/// a call the validator read.
pub(crate) fn run_validated(journey: fn(), pins: &[Pin]) {
    assert!(
        !NESTED.replace(true),
        "a twin runs one journey on its own thread"
    );
    RECORDS.set(Some(
        tempfile::tempdir().expect("a directory for the records"),
    ));
    // A journey that fails still reports what its generations sent.
    struct Report;
    impl Drop for Report {
        fn drop(&mut self) {
            if std::thread::panicking() {
                eprintln!("{}", described(&generations()));
            }
        }
    }
    let report = Report;
    journey();
    drop(report);
    let generations = generations();
    if let Err(failure) = verdict(&generations, pins) {
        panic!("{failure}\n{}", described(&generations));
    }
}

/// What the validator said of each generation it rejected or could not read.
fn described(generations: &[Generation]) -> String {
    generations
        .iter()
        .filter(|generation| matches!(generation.status.as_str(), "rejected" | "validator-error"))
        .map(|generation| {
            format!(
                "crozier {}: {}\n{}{}",
                generation.arguments.join(" "),
                generation.status,
                generation.stdout,
                generation.stderr
            )
        })
        .collect::<Vec<_>>()
        .join("\n")
}

/// Whether `generations` are what a twin pinning `pins` accepts, or why not.
fn verdict(generations: &[Generation], pins: &[Pin]) -> Result<(), String> {
    if generations
        .iter()
        .any(|generation| generation.status == "validator-error")
    {
        return Err("the validator could not read a generation".to_string());
    }
    let pinned = |rejection: &str, (operation, message): &Pin| {
        rejection.contains(operation) && rejection.contains(message)
    };
    let rejections: Vec<&String> = generations
        .iter()
        .flat_map(|generation| &generation.rejections)
        .collect();
    let unpinned: Vec<&str> = rejections
        .iter()
        .filter(|rejection| !pins.iter().any(|pin| pinned(rejection, pin)))
        .map(|rejection| rejection.as_str())
        .collect();
    if !unpinned.is_empty() {
        return Err(format!(
            "a worked call sends a request its schema rejects:\n{}",
            unpinned.join("\n")
        ));
    }
    let gone: Vec<&Pin> = pins
        .iter()
        .filter(|pin| !rejections.iter().any(|rejection| pinned(rejection, pin)))
        .collect();
    if !gone.is_empty() {
        return Err(format!(
            "no worked call is rejected as pinned (drop the pin if the defect is corrected): {gone:?}"
        ));
    }
    let seen: Vec<&str> = generations
        .iter()
        .map(|generation| generation.status.as_str())
        .collect();
    if seen
        .iter()
        .any(|status| matches!(*status, "accepted" | "rejected"))
    {
        return Ok(());
    }
    Err(format!(
        "the journey generated no tree its twin validated (its generations: {seen:?}); name it \
         under the reason it documents no worked call instead"
    ))
}

/// The `#[test]` journeys of `source` (a file's text) that are not ignored. A
/// test a macro's body writes (`fn $name()`) is no journey of the file: the
/// macro's invocations name it, out of this reader's sight.
pub(crate) fn journeys(source: &str) -> Vec<String> {
    let mut found = Vec::new();
    let mut attributes = Vec::new();
    for line in source.lines().map(str::trim) {
        if line.starts_with("#[") {
            attributes.push(line);
            continue;
        }
        if let Some(rest) = line.strip_prefix("fn ") {
            if attributes.contains(&"#[test]")
                && !attributes
                    .iter()
                    .any(|attribute| attribute.starts_with("#[ignore"))
            {
                let name = rest.split('(').next().unwrap_or_default();
                if !name.starts_with('$') {
                    found.push(name.to_string());
                }
            }
        }
        if !line.starts_with("//") && !line.is_empty() {
            attributes.clear();
        }
    }
    found
}

/// The journey every `sdk_env_full_schema!` invocation writes.
pub(crate) const INVENTORY_JOURNEY: &str = "every_journey_has_its_full_schema_twin";

/// Hold one file's `sdk_env_full_schema!` invocation to the file: `twins` and
/// the journeys named under each of `reasons` are, once each, every un-ignored
/// journey of `source`, and every reason says something.
pub(crate) fn assert_inventory(source: &str, twins: &[&str], reasons: &[(&str, &[&str])]) {
    for (reason, names) in reasons {
        assert!(
            reason.split_whitespace().count() >= 4 && !names.is_empty(),
            "`{reason}` must say why its journeys document no worked call a twin validates, and name one"
        );
    }
    let mut named: Vec<&str> = twins
        .iter()
        .chain(reasons.iter().flat_map(|(_, names)| names.iter()))
        .copied()
        .collect();
    named.sort_unstable();
    let mut found = journeys(source);
    found.retain(|name| name != INVENTORY_JOURNEY && name != FILES_JOURNEY);
    found.sort();
    assert_eq!(
        named, found,
        "name each journey once in sdk_env_full_schema!: as a twin, or under the reason it \
         documents no worked call a twin validates"
    );
}

/// One `sdk_env_full_schema::<journey>` twin per journey named first, and a
/// journey asserting that those and the journeys named under a reason
/// (`"reason": journey, ...;`) are every un-ignored journey of `$file`. A twin
/// takes the attributes written before its name, so a journey compiled for
/// some platforms has a twin there only, and pins the rejections written
/// after it (`journey ["POST /path": "part of the validator's message"]`).
macro_rules! sdk_env_full_schema {
    ($file:literal; $($(#[$gate:meta])* $name:ident $([$($operation:literal: $message:literal),+ $(,)?])?),* $(,)? $(; $($reason:literal: $($none:ident),+ $(,)?);* $(;)?)?) => {
        /// The full-schema twins of this file's journeys (see `full_schema.rs`).
        mod sdk_env_full_schema {
            $(
                $(#[$gate])*
                #[test]
                #[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
                fn $name() {
                    crate::full_schema::run_validated(super::$name, &[$($(($operation, $message)),+)?]);
                }
            )*
        }

        #[test]
        fn every_journey_has_its_full_schema_twin() {
            crate::full_schema::assert_inventory(
                include_str!($file),
                &[$(stringify!($name)),*],
                &[$($(($reason, &[$(stringify!($none)),+])),*)?],
            );
        }
    };
}

const FILES_JOURNEY: &str = "every_journey_file_registers_its_full_schema_twins";

/// The files of this suite holding a journey that carry no
/// `sdk_env_full_schema!` invocation naming them: each must gain one.
fn unregistered_files(root: &Path) -> Vec<String> {
    let tests = root.join("crates/crozier-e2e/tests");
    let mut files = vec![tests.join("e2e.rs")];
    for entry in std::fs::read_dir(tests.join("e2e")).expect("read the journey files") {
        let path = entry.expect("a journey file").path();
        if path.extension().is_some_and(|extension| extension == "rs") {
            files.push(path);
        }
    }
    let mut missing = Vec::new();
    for path in files {
        let name = path
            .file_name()
            .expect("a file name")
            .to_string_lossy()
            .into_owned();
        let source = std::fs::read_to_string(&path).expect("read a journey file");
        let holds_a_journey = journeys(&source)
            .iter()
            .any(|journey| journey != INVENTORY_JOURNEY && journey != FILES_JOURNEY);
        if holds_a_journey && !source.contains(&format!("sdk_env_full_schema!(\"{name}\";")) {
            missing.push(name);
        }
    }
    missing.sort();
    missing
}

/// Every file of this suite that holds a journey invokes
/// `sdk_env_full_schema!` over itself, so its own
/// `every_journey_has_its_full_schema_twin` holds each of its journeys to a
/// twin or a stated reason; a file without one is found here.
#[test]
fn every_journey_file_registers_its_full_schema_twins() {
    let missing = unregistered_files(&super::repo_root());
    assert!(
        missing.is_empty(),
        "these files hold journeys but invoke no `sdk_env_full_schema!(\"<file>\"; ...)` naming \
         each as a twin or under the reason it documents no worked call: {missing:?}"
    );
}

/// The file inventory finds a journey file that registers nothing, and
/// passes it once it invokes the macro over itself; a file holding only
/// ignored journeys or helpers needs none.
#[test]
fn a_journey_file_without_an_invocation_is_named() {
    let root = tempfile::tempdir().expect("tempdir");
    let journeys = root.path().join("crates/crozier-e2e/tests/e2e");
    std::fs::create_dir_all(&journeys).expect("mkdir");
    let journey = "#[test]\nfn a_berth_is_moored() {}\n";
    std::fs::write(journeys.join("../e2e.rs"), "fn helper() {}\n").expect("write");
    std::fs::write(journeys.join("berths.rs"), journey).expect("write");
    std::fs::write(
        journeys.join("tides.rs"),
        "#[test]\n#[ignore = \"slow\"]\nfn a_tide_turns() {}\n",
    )
    .expect("write");
    assert_eq!(unregistered_files(root.path()), ["berths.rs"]);
    std::fs::write(
        journeys.join("berths.rs"),
        format!("{journey}sdk_env_full_schema!(\"berths.rs\";\n    a_berth_is_moored,\n);\n"),
    )
    .expect("write");
    assert!(unregistered_files(root.path()).is_empty());
}

/// One file's inventory passes with each journey named once, as a twin or
/// under a reason, and fails for a journey named nowhere, one named that the
/// file does not hold, and a reason that says nothing.
#[test]
fn a_journey_named_nowhere_fails_its_files_inventory() {
    let source =
        "#[test]\nfn a_berth_is_moored() {}\n\n#[test]\nfn a_closed_port_is_refused() {}\n";
    let refused = "the document is refused, so no SDK is written";
    assert_inventory(
        source,
        &["a_berth_is_moored"],
        &[(refused, &["a_closed_port_is_refused"])],
    );
    let failure = |twins: &'static [&'static str],
                   reasons: &'static [(&'static str, &'static [&'static str])]| {
        let panic = std::panic::catch_unwind(|| assert_inventory(source, twins, reasons))
            .expect_err("the inventory is refused");
        panic
            .downcast_ref::<String>()
            .cloned()
            .expect("an assertion message")
    };
    assert!(
        failure(&["a_berth_is_moored"], &[]).contains("name each journey once"),
        "a journey with neither a twin nor a reason"
    );
    assert!(
        failure(
            &["a_berth_is_moored", "a_closed_port_is_refused", "a_wreck"],
            &[]
        )
        .contains("name each journey once"),
        "a twin for a journey the file does not hold"
    );
    assert!(
        failure(
            &["a_berth_is_moored"],
            &[("none", &["a_closed_port_is_refused"])]
        )
        .contains("must say why"),
        "a reason that states nothing"
    );
}

/// A twin's verdict over what its generations recorded: it passes with
/// every rejection pinned and every pin met, and fails for a rejection no pin
/// names, one whose message changed under its pin, a pin nothing is rejected
/// under, and a validator that could not read a tree.
#[test]
fn a_twin_passes_only_with_exactly_its_pinned_rejections() {
    let generation = |status: &str, rejections: &[&str]| Generation {
        status: status.to_string(),
        arguments: Vec::new(),
        stdout: String::new(),
        stderr: String::new(),
        rejections: rejections.iter().map(|line| (*line).to_string()).collect(),
    };
    let quoted = "reference_2 POST /assets: body {\"takenOn\": \"\\\"2023-01-15\\\"\"}: ['takenOn']: '\"2023-01-15\"' is not a 'date'";
    let pin: &[Pin] = &[("POST /assets", "is not a 'date'")];
    let rejected = [
        generation("accepted", &[]),
        generation("rejected", &[quoted, quoted]),
    ];
    assert_eq!(verdict(&rejected, pin), Ok(()));
    let said = verdict(&rejected, &[]).expect_err("a rejection no pin names");
    assert!(
        said.starts_with("a worked call sends a request its schema rejects")
            && said.contains(quoted),
        "{said}"
    );
    let said = verdict(&rejected, &[("POST /assets", "is a required property")])
        .expect_err("a rejection whose message changed under its pin");
    assert!(said.contains(quoted), "{said}");
    let said = verdict(&rejected, &[pin[0], ("POST /albums", "is too short")])
        .expect_err("a second pin nothing is rejected under");
    assert!(
        said.contains("no worked call is rejected as pinned") && said.contains("POST /albums"),
        "{said}"
    );
    let said = verdict(&[generation("accepted", &[])], pin).expect_err("the defect is corrected");
    assert!(
        said.contains("no worked call is rejected as pinned"),
        "{said}"
    );
    let said = verdict(&[generation("validator-error", &[])], &[]).expect_err("a crash");
    assert!(said.contains("could not read a generation"), "{said}");
    assert!(verdict(&[generation("golden-replay", &[])], &[]).is_err());
}

/// What a twin holds a journey to: one that generates an SDK from a document
/// it wrote passes with every worked call validated; one whose document is
/// refused, or is a committed file of this checkout, validated nothing and
/// fails naming what its generations were, so it is registered under a reason
/// instead.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_full_schema_twin_passes_only_a_journey_whose_generation_it_validated() {
    const SPEC: &str = "openapi: 3.0.3\ninfo: {title: Harbor, version: '1'}\npaths:\n  /berths:\n    post:\n      operationId: moor\n      parameters:\n        - {name: slip, in: query, required: true, schema: {type: integer, minimum: 3}}\n      responses:\n        '204': {description: ok}\n";
    fn written() {
        super::generate_ok(SPEC);
    }
    fn refused() {
        let dir = tempfile::tempdir().expect("tempdir");
        std::fs::write(dir.path().join("api.yml"), "openapi: 3.0.3\n").expect("write");
        super::crozier()
            .current_dir(dir.path())
            .args(["generate", "--spec", "api.yml", "--output", "out"])
            .assert()
            .failure();
    }
    fn committed() {
        let dir = tempfile::tempdir().expect("tempdir");
        super::crozier()
            .args(["generate", "--spec"])
            .arg(
                super::repo_root()
                    .join("docs/openapi-surface/probes/annotated-ref-target-composed.yml"),
            )
            .arg("--output")
            .arg(dir.path().join("out"))
            .assert()
            .success();
    }
    let twin = |journey: fn(), pins: &'static [Pin]| {
        std::thread::spawn(move || run_validated(journey, pins))
            .join()
            .map_err(|panic| {
                panic
                    .downcast_ref::<String>()
                    .cloned()
                    .expect("an assertion message")
            })
    };
    assert_eq!(twin(written, &[]), Ok(()));
    let said = twin(refused, &[]).expect_err("nothing was generated");
    assert!(said.contains("its generations: []"), "{said}");
    let said = twin(committed, &[]).expect_err("a golden replay is not validated");
    assert!(
        said.contains("its generations: [\"golden-replay\"]"),
        "{said}"
    );
    let said = twin(written, &[("POST /berths", "is less than the minimum")])
        .expect_err("a pin nothing is rejected under");
    assert!(
        said.contains("no worked call is rejected as pinned"),
        "{said}"
    );
}

/// The validator over one generated tree: every worked call of a document
/// with a format, an enum, a bounded list and a nullable required property
/// validates; a `reference.md` value its schema rejects is reported with the
/// keyword that rejects it, and the corrected call validates again.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_full_schema_validator_rejects_a_value_its_schema_does() {
    let spec = "\
openapi: 3.0.3
info: {title: Harbor, version: '1'}
paths:
  /berths:
    post:
      operationId: moor
      tags: [berths]
      parameters:
        - {name: chart, in: query, required: true, schema: {type: string, format: uri}}
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [tide, slips, pilot]
              properties:
                tide: {type: string, enum: [ebb, flood]}
                slips: {type: array, minItems: 1, items: {type: integer, minimum: 3}}
                pilot: {type: string, nullable: true}
      responses:
        '204': {description: ok}
";
    let (dir, out) = super::generate_ok(spec);
    let spec = dir.path().join("api.yml");
    let run = validate(&spec, &out, &[]);
    let stdout = String::from_utf8_lossy(&run.stdout).into_owned();
    assert!(
        run.status.success(),
        "{stdout}{}",
        String::from_utf8_lossy(&run.stderr)
    );
    assert!(stdout.contains("worked-call requests validate"), "{stdout}");
    let reference = out.join("reference.md");
    let valid = std::fs::read_to_string(&reference).expect("reference.md");
    for (from, to, says) in [
        (
            "tide=MoorRequestTide.EBB",
            "tide=\"neap\"",
            "'neap' is not one of ['ebb', 'flood']",
        ),
        (
            "chart=\"https://example.com\"",
            "chart=\"not a uri\"",
            "is not a 'uri'",
        ),
        (
            "        3\n",
            "        1\n",
            "1 is less than the minimum of 3",
        ),
        ("pilot=None,\n", "", "'pilot' is a required property"),
    ] {
        assert!(valid.contains(from), "{from} in {valid}");
        std::fs::write(&reference, valid.replacen(from, to, 1)).expect("break the call");
        let run = validate(&spec, &out, &[]);
        let stderr = String::from_utf8_lossy(&run.stderr);
        assert_eq!(run.status.code(), Some(1), "{from}: {stderr}");
        assert!(
            stderr.contains("reference_") && stderr.contains(says),
            "{from}: {stderr}"
        );
    }
    std::fs::write(&reference, &valid).expect("restore the call");
    assert!(validate(&spec, &out, &[]).status.success());
}

/// The validator over a document it reads as crozier does where JSON Schema
/// alone could not: `Berth` and `Mooring` extend each other, `chart`'s first
/// alternative names a component the document does not declare, and
/// `readOnly` and `nullable` are written `1`. Every worked call validates
/// (the read-only `id` is not required of a request, `pilot` may be null),
/// and a value under `slip`'s minimum is still rejected.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_full_schema_validator_reads_cyclic_bases_undeclared_refs_and_numeric_booleans() {
    let spec = "\
openapi: 3.0.3
info: {title: Harbor, version: '1'}
paths:
  /berths:
    post:
      operationId: moor
      tags: [berths]
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/Berth'}
      responses:
        '204': {description: ok}
components:
  schemas:
    Berth:
      type: object
      required: [id, slip, pilot, chart]
      allOf:
        - $ref: '#/components/schemas/Mooring'
      properties:
        id: {type: string, readOnly: 1}
        slip: {type: integer, minimum: 3}
        pilot: {type: string, nullable: 1}
        chart:
          anyOf:
            - {$ref: '#/components/schemas/Uncharted'}
            - {type: string, minLength: 2}
    Mooring:
      allOf:
        - $ref: '#/components/schemas/Berth'
      properties:
        depth: {type: integer}
";
    let (dir, out) = super::generate_ok(spec);
    let spec = dir.path().join("api.yml");
    let run = validate(&spec, &out, &[]);
    let stdout = String::from_utf8_lossy(&run.stdout).into_owned();
    assert!(
        run.status.success(),
        "{stdout}{}",
        String::from_utf8_lossy(&run.stderr)
    );
    assert!(stdout.contains("worked-call requests validate"), "{stdout}");
    let reference = out.join("reference.md");
    let valid = std::fs::read_to_string(&reference).expect("reference.md");
    let from = "slip=3,";
    assert!(
        valid.contains(from) && valid.contains("pilot=None,"),
        "{valid}"
    );
    std::fs::write(&reference, valid.replacen(from, "slip=1,", 1)).expect("break the call");
    let run = validate(&spec, &out, &[]);
    let stderr = String::from_utf8_lossy(&run.stderr);
    assert_eq!(run.status.code(), Some(1), "{stderr}");
    assert!(
        stderr.contains("['slip']: 1 is less than the minimum of 3"),
        "{stderr}"
    );
}

/// The validator over object query parameters in the `form` style the
/// runtime sends them: exploded, each property is its own pair
/// (`label=label`); joined (`explode: false`), one `filter=label,label`
/// pair. Every generated call validates; an object sending no pair is a
/// required parameter not sent, and one missing a required property or
/// holding a value of the wrong type is rejected by its schema.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_full_schema_validator_reads_form_style_object_query_parameters() {
    let operation = |path: &str, id: &str, parameter: &str| {
        format!(
            "  {path}:\n    post:\n      operationId: {id}\n      tags: [berths]\n      parameters:\n        - {parameter}\n      responses:\n        '204': {{description: ok}}\n"
        )
    };
    let spec = format!(
        "openapi: 3.0.3\ninfo: {{title: Harbor, version: '1'}}\npaths:\n{}{}{}components:\n  schemas:\n    Mark:\n      type: object\n      required: [label]\n      properties:\n        label: {{type: string}}\n        rank: {{type: integer}}\n    Feedback:\n      type: object\n      properties:\n        reward: {{type: number}}\n",
        operation(
            "/marks",
            "placeMark",
            "{name: mark, in: query, required: true, schema: {$ref: '#/components/schemas/Mark'}}"
        ),
        operation(
            "/feedback",
            "sendFeedback",
            "{name: json, in: query, required: true, schema: {$ref: '#/components/schemas/Feedback'}}"
        ),
        operation(
            "/filters",
            "applyFilter",
            "{name: filter, in: query, required: true, explode: false, schema: {$ref: '#/components/schemas/Mark'}}"
        ),
    );
    let (dir, out) = super::generate_ok(&spec);
    let spec = dir.path().join("api.yml");
    let run = validate(&spec, &out, &[]);
    let stdout = String::from_utf8_lossy(&run.stdout).into_owned();
    assert!(
        run.status.success(),
        "{stdout}{}",
        String::from_utf8_lossy(&run.stderr)
    );
    assert!(stdout.contains("worked-call requests validate"), "{stdout}");
    let reference = out.join("reference.md");
    let valid = std::fs::read_to_string(&reference).expect("reference.md");
    let mark = "mark=Mark(\n        label=\"label\",\n    ),";
    let filter = "filter=Mark(\n        label=\"label\",\n    ),";
    for (from, to, says) in [
        (
            "json=Feedback(\n        reward=1.1,\n    ),",
            "json=Feedback(),",
            "POST /feedback: required query parameter 'json' is not sent",
        ),
        (
            mark,
            "mark={\"rank\": 2},",
            "POST /marks: query parameter 'mark'={'rank': 2}: value: 'label' is a required property",
        ),
        (
            mark,
            "mark={\"label\": \"label\", \"rank\": \"high\"},",
            "POST /marks: query parameter 'mark'={'label': 'label', 'rank': 'high'}: ['rank']: 'high' is not of type 'integer'",
        ),
        (
            filter,
            "filter={\"rank\": 2},",
            "POST /filters: query parameter 'filter'={'rank': 2}: value: 'label' is a required property",
        ),
        (
            filter,
            "filter={\"label\": \"label\", \"rank\": \"high\"},",
            "POST /filters: query parameter 'filter'={'label': 'label', 'rank': 'high'}: ['rank']: 'high' is not of type 'integer'",
        ),
    ] {
        assert!(valid.contains(from), "{from} in {valid}");
        std::fs::write(&reference, valid.replacen(from, to, 1)).expect("break the call");
        let run = validate(&spec, &out, &[]);
        let stderr = String::from_utf8_lossy(&run.stderr);
        assert_eq!(run.status.code(), Some(1), "{to}: {stderr}");
        assert!(
            stderr.contains("reference_") && stderr.contains(says),
            "{to}: {stderr}"
        );
    }
    std::fs::write(&reference, &valid).expect("restore the call");
    assert!(validate(&spec, &out, &[]).status.success());
}

/// The validator over a server-sent event stream's documented calls: the
/// sync docstring example yields at module level, and the async one yields
/// from its `main` and runs it with `asyncio.run`, an async generator that
/// sends nothing until it is iterated. Every documented call is driven, so
/// each sends its request and validates. An `Accept` header parameter, which
/// OpenAPI says SHALL be ignored and which the transport sends whatever the
/// operation declares, is not read as the operation's. A value the schema
/// rejects is reported, which proves the request was sent and read.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_full_schema_validator_drives_streamed_calls_and_ignores_transport_headers() {
    let spec = "\
openapi: 3.0.3
info: {title: Harbor, version: '1'}
paths:
  /tides/{port}/stream:
    get:
      operationId: streamTides
      tags: [tides]
      parameters:
        - {name: port, in: path, required: true, schema: {type: string, minLength: 2}}
        - name: Accept
          in: header
          required: false
          schema: {type: array, items: {$ref: '#/components/schemas/MediaType'}}
      responses:
        '200':
          description: tide events
          content:
            text/event-stream:
              schema: {type: string}
components:
  schemas:
    MediaType:
      type: object
      properties:
        type: {type: string}
";
    let (dir, out) = super::generate_ok(spec);
    let client = std::fs::read_to_string(out.join("src/acme/tides/client.py")).expect("tides");
    assert!(
        client.contains("async for chunk in response:\n                yield chunk")
            && client.contains("asyncio.run(main())"),
        "the async example yields from the `main` it runs: {client}"
    );
    let spec = dir.path().join("api.yml");
    let run = validate(&spec, &out, &[]);
    let stdout = String::from_utf8_lossy(&run.stdout).into_owned();
    assert!(
        run.status.success(),
        "{stdout}{}",
        String::from_utf8_lossy(&run.stderr)
    );
    assert!(
        stdout.starts_with("5 worked-call requests validate"),
        "both docstring examples, the reference call and the README's two each send their request: {stdout}"
    );
    let module = out.join("src/acme/tides/client.py");
    let from = "port=\"port\"";
    assert_eq!(client.matches(from).count(), 2, "{client}");
    std::fs::write(&module, client.replace(from, "port=\"p\"")).expect("break the calls");
    let run = validate(&spec, &out, &[]);
    let stderr = String::from_utf8_lossy(&run.stderr);
    assert_eq!(run.status.code(), Some(1), "{stderr}");
    assert_eq!(
        stderr
            .matches("path parameter 'port'='p': value: 'p' is too short")
            .count(),
        2,
        "the sync and the async docstring example each sent its request: {stderr}"
    );
}

/// The validator over a multipart body's JSON parts, which the SDK runtime
/// sends as one text part each: an object part, and a list of objects (the
/// encoding's default content type for both is `application/json`), are read
/// as the JSON they hold, so every worked call validates; a list part whose
/// item breaks the item schema is rejected.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_full_schema_validator_reads_json_multipart_parts() {
    let spec = "\
openapi: 3.0.3
info: {title: Harbor, version: '1'}
paths:
  /manifests:
    post:
      operationId: fileManifest
      tags: [manifests]
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              required: [crates, seal]
              properties:
                crates:
                  type: array
                  items: {$ref: '#/components/schemas/Crate'}
                seal:
                  type: object
                  required: [code]
                  properties:
                    code: {type: string}
      responses:
        '204': {description: ok}
components:
  schemas:
    Crate:
      type: object
      required: [mark, weight]
      properties:
        mark: {type: string}
        weight: {type: integer, minimum: 1}
";
    let (dir, out) = super::generate_ok(spec);
    let spec = dir.path().join("api.yml");
    let run = validate(&spec, &out, &[]);
    let stdout = String::from_utf8_lossy(&run.stdout).into_owned();
    assert!(
        run.status.success(),
        "{stdout}{}",
        String::from_utf8_lossy(&run.stderr)
    );
    assert!(stdout.contains("worked-call requests validate"), "{stdout}");
    let reference = out.join("reference.md");
    let valid = std::fs::read_to_string(&reference).expect("reference.md");
    let from = "weight=1,";
    assert!(valid.contains(from), "{valid}");
    std::fs::write(&reference, valid.replacen(from, "weight=0,", 1)).expect("break the call");
    let run = validate(&spec, &out, &[]);
    let stderr = String::from_utf8_lossy(&run.stderr);
    assert_eq!(run.status.code(), Some(1), "{stderr}");
    assert!(
        stderr.contains("['crates'][0]['weight']: 0 is less than the minimum of 1"),
        "{stderr}"
    );
}

sdk_env_full_schema!("full_schema.rs";
    ;
    "it holds the inventory itself to source text it writes, and generates nothing":
    a_journey_file_without_an_invocation_is_named,
    a_journey_named_nowhere_fails_its_files_inventory,
    a_twin_passes_only_with_exactly_its_pinned_rejections,
);
