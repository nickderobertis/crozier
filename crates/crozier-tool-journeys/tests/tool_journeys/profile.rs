//! `CROZIER_PROFILE` and `just profile-runtime`, driven as a user drives them: the
//! built `crozier` over the committed two-file document in `profile/`, with the real
//! `ruff`, `curl`, `git` and `sh` it starts. Where a journey needs to know what `ruff`
//! did, `ruff-delay-wrapper` (this crate's own binary) stands first on `PATH`, logs
//! each invocation, sleeps a known delay and runs the real `ruff`, so the profile's
//! counts and times are checked against work the test itself measured.

use std::collections::{BTreeMap, BTreeSet};
use std::ffi::OsString;
use std::path::{Path, PathBuf};
use std::process::Output;
use std::time::{Duration, Instant};

use serde_json::Value;

use super::{crozier_bin, repo_root};

/// The committed document every journey generates from (`openapi.yml` naming its
/// schemas in `components.yml`).
const FIXTURE: &str = "crates/crozier-tool-journeys/tests/tool_journeys/profile";

/// A `generate` profile's phases, as `docs/configuration.md` lists them.
const GENERATE_PHASES: [&str; 7] = [
    "settings",
    "load",
    "refusal-checks",
    "lower",
    "emit",
    "format",
    "write",
];

/// `compare`'s own phases.
const COMPARE_PHASES: [&str; 3] = ["reference", "generate", "parity"];

/// What the wrapper adds to every `ruff` invocation in the delayed run.
const DELAY: Duration = Duration::from_millis(100);

fn fixture() -> PathBuf {
    repo_root().join(FIXTURE)
}

/// One profile file, read and checked against the documented `schema_version` 1 shape.
#[derive(Debug)]
struct Profile {
    file: String,
    command: String,
    total: f64,
    /// Phase name to (seconds, count).
    phases: BTreeMap<String, (f64, u64)>,
    /// Program to (spawns, seconds).
    spawns: BTreeMap<String, (u64, f64)>,
}

impl Profile {
    fn phase(&self, name: &str) -> (f64, u64) {
        *self
            .phases
            .get(name)
            .unwrap_or_else(|| panic!("{} names no `{name}` phase: {self:?}", self.file))
    }

    fn seconds(&self, name: &str) -> f64 {
        self.phase(name).0
    }
}

fn number(value: &Value, key: &str, file: &str) -> f64 {
    value[key]
        .as_f64()
        .filter(|n| *n >= 0.0)
        .unwrap_or_else(|| panic!("{file}: `{key}` is not a non-negative number: {value}"))
}

fn whole(value: &Value, key: &str, file: &str) -> u64 {
    value[key]
        .as_u64()
        .filter(|n| *n >= 1)
        .unwrap_or_else(|| panic!("{file}: `{key}` is not a positive whole number: {value}"))
}

fn keys(value: &Value) -> BTreeSet<&str> {
    value
        .as_object()
        .expect("a JSON object")
        .keys()
        .map(String::as_str)
        .collect()
}

/// Every profile in `dir`, each validated; their names are crozier's
/// `crozier-profile-<pid>-<unix-nanos>.json`.
fn profiles(dir: &Path) -> Vec<Profile> {
    let Ok(entries) = std::fs::read_dir(dir) else {
        return Vec::new();
    };
    let mut found: Vec<Profile> = entries
        .map(|entry| {
            let path = entry.expect("a readable directory entry").path();
            let file = path.file_name().unwrap().to_string_lossy().into_owned();
            let stem = file
                .strip_prefix("crozier-profile-")
                .and_then(|rest| rest.strip_suffix(".json"))
                .unwrap_or_else(|| panic!("{file} is not a crozier profile name"));
            let (pid, nanos) = stem.split_once('-').expect("<pid>-<unix-nanos>");
            assert!(
                pid.parse::<u32>().is_ok() && nanos.parse::<u128>().is_ok(),
                "{file}"
            );
            let value: Value =
                serde_json::from_str(&std::fs::read_to_string(&path).unwrap()).unwrap();
            assert_eq!(
                keys(&value),
                BTreeSet::from([
                    "schema_version",
                    "command",
                    "total_seconds",
                    "phases",
                    "subprocesses"
                ]),
                "{file}"
            );
            assert_eq!(value["schema_version"], 1, "{file}");
            let mut phases = BTreeMap::new();
            for phase in value["phases"].as_array().expect("phases is an array") {
                assert_eq!(keys(phase), BTreeSet::from(["name", "seconds", "count"]));
                let name = phase["name"].as_str().unwrap().to_string();
                let entry = (
                    number(phase, "seconds", &file),
                    whole(phase, "count", &file),
                );
                assert!(
                    phases.insert(name, entry).is_none(),
                    "{file}: a phase twice"
                );
            }
            let mut spawns = BTreeMap::new();
            for program in value["subprocesses"]
                .as_array()
                .expect("subprocesses is an array")
            {
                assert_eq!(
                    keys(program),
                    BTreeSet::from(["program", "spawns", "seconds"])
                );
                let name = program["program"].as_str().unwrap().to_string();
                let entry = (
                    whole(program, "spawns", &file),
                    number(program, "seconds", &file),
                );
                assert!(
                    spawns.insert(name, entry).is_none(),
                    "{file}: a program twice"
                );
            }
            Profile {
                command: value["command"].as_str().expect("command").to_string(),
                total: number(&value, "total_seconds", &file),
                phases,
                spawns,
                file,
            }
        })
        .collect();
    found.sort_by(|a, b| a.file.cmp(&b.file));
    found
}

fn only_profile(dir: &Path) -> Profile {
    let mut found = profiles(dir);
    assert_eq!(found.len(), 1, "one profile per process: {found:?}");
    found.remove(0)
}

/// A crozier invocation with no profiling variable inherited from the caller.
fn crozier(cwd: &Path) -> assert_cmd::Command {
    let mut command = assert_cmd::Command::new(crozier_bin());
    command.current_dir(cwd).env_remove("CROZIER_PROFILE");
    command
}

/// Run `command`, returning its output and the wall time measured around it.
fn timed(command: &mut assert_cmd::Command) -> (Output, f64) {
    let started = Instant::now();
    let output = command.output().expect("crozier runs");
    (output, started.elapsed().as_secs_f64())
}

fn generate_args(output: &Path) -> Vec<OsString> {
    vec![
        "generate".into(),
        "--no-config".into(),
        "--spec".into(),
        fixture().join("openapi.yml").into(),
        "--output".into(),
        output.into(),
    ]
}

fn exe(name: &str) -> String {
    format!("{name}{}", std::env::consts::EXE_SUFFIX)
}

/// The `ruff` the wrapper hands every invocation to: the first on `PATH`.
fn real_ruff() -> PathBuf {
    let path = std::env::var_os("PATH").unwrap_or_default();
    std::env::split_paths(&path)
        .map(|dir| dir.join(exe("ruff")))
        .find(|candidate| candidate.is_file())
        .expect("ruff on PATH; `just bootstrap` installs it")
}

/// `ruff-delay-wrapper`, installed as `ruff` in `dir`; returns the `PATH` that puts
/// it first.
fn install_wrapper(dir: &Path) -> OsString {
    std::fs::create_dir_all(dir).unwrap();
    std::fs::copy(
        env!("CARGO_BIN_EXE_ruff-delay-wrapper"),
        dir.join(exe("ruff")),
    )
    .expect("the wrapper copies in as ruff");
    let path = std::env::var_os("PATH").unwrap_or_default();
    std::env::join_paths(std::iter::once(dir.to_path_buf()).chain(std::env::split_paths(&path)))
        .unwrap()
}

/// One profiled generation through the wrapper at `delay`: its profile, how many
/// `ruff` invocations the wrapper logged, and the wall time around the process.
fn wrapped_generation(root: &Path, delay: Duration) -> (Profile, usize, f64) {
    let log = root.join("ruff.log");
    let profile_dir = root.join("profiles");
    let path = install_wrapper(&root.join("bin"));
    let (output, wall) = timed(
        crozier(root)
            .args(generate_args(&root.join("out")))
            .env("CROZIER_PROFILE", &profile_dir)
            .env("PATH", path)
            .env("RUFF_WRAPPER_LOG", &log)
            .env("RUFF_WRAPPER_DELAY_MS", delay.as_millis().to_string())
            .env("RUFF_WRAPPER_REAL", real_ruff()),
    );
    assert!(
        output.status.success(),
        "{}",
        String::from_utf8_lossy(&output.stderr)
    );
    let invocations = std::fs::read_to_string(&log)
        .unwrap()
        .lines()
        .filter(|line| line.starts_with("ruff "))
        .count();
    (only_profile(&profile_dir), invocations, wall)
}

#[test]
fn a_generation_profile_times_every_phase_and_each_ruff_spawn() {
    let plain = tempfile::tempdir().unwrap();
    let delayed = tempfile::tempdir().unwrap();
    let (fast, fast_spawns, _) = wrapped_generation(plain.path(), Duration::ZERO);
    let (slow, spawned, wall) = wrapped_generation(delayed.path(), DELAY);

    assert_eq!(slow.command, "generate");
    assert_eq!(
        slow.phases
            .keys()
            .map(String::as_str)
            .collect::<BTreeSet<_>>(),
        BTreeSet::from(GENERATE_PHASES),
        "{slow:?}"
    );
    for name in GENERATE_PHASES {
        let (seconds, count) = slow.phase(name);
        assert!(seconds > 0.0 && count >= 1, "{name}: {slow:?}");
    }
    let (emit, format) = (slow.seconds("emit"), slow.seconds("format"));
    assert!(format <= emit, "format is inside emit: {slow:?}");
    let top_level: f64 = GENERATE_PHASES
        .iter()
        .filter(|name| **name != "format")
        .map(|name| slow.seconds(name))
        .sum();
    assert!(top_level <= slow.total, "{top_level} > total: {slow:?}");
    assert!(slow.total <= wall, "total {} > wall {wall}", slow.total);

    // The wrapper's own log is the count; its sleeps are the floor on every timer
    // that contains them.
    assert!(spawned >= 1, "the document generates Python files");
    assert_eq!(
        fast_spawns, spawned,
        "the same document, the same ruff runs"
    );
    let (ruff_spawns, ruff_seconds) = slow.spawns["ruff"];
    assert_eq!(ruff_spawns, spawned as u64, "{slow:?}");
    assert_eq!(slow.spawns.keys().collect::<Vec<_>>(), ["ruff"], "{slow:?}");
    let floor = DELAY.as_secs_f64() * spawned as f64;
    assert!(ruff_seconds >= floor && ruff_seconds <= emit, "{slow:?}");
    for (name, seconds) in [("format", format), ("emit", emit), ("total", slow.total)] {
        assert!(seconds >= floor, "{name} {seconds} < {floor}: {slow:?}");
    }
    // Without the delay the same timers record less: they measure that work.
    assert!(fast.spawns["ruff"].1 < ruff_seconds, "{fast:?}");
    for name in ["format", "emit"] {
        assert!(fast.seconds(name) < slow.seconds(name), "{name}: {fast:?}");
    }
    assert!(fast.total < slow.total, "{fast:?}");
}

/// The phases `docs/configuration.md` tables are the ones crozier declares, and the
/// ones its profiles above and below are held to.
#[test]
fn the_documented_phase_table_is_the_one_crozier_writes() {
    let guide = std::fs::read_to_string(repo_root().join("docs/configuration.md")).unwrap();
    let section = guide
        .split_once("\n## Profiling crozier itself\n")
        .expect("docs/configuration.md documents CROZIER_PROFILE")
        .1;
    let section = section.split("\n## ").next().unwrap();
    let rows: Vec<(String, String)> = section
        .lines()
        .filter_map(|line| line.strip_prefix("| `"))
        .map(|rest| {
            let cells: Vec<&str> = rest.split(" | ").collect();
            (
                cells[0].trim_end_matches('`').to_string(),
                cells[1].trim_matches('`').to_string(),
            )
        })
        .collect();
    let documented: Vec<&str> = rows.iter().map(|(name, _)| name.as_str()).collect();
    let declared: Vec<&str> = crozier::profile::Phase::ALL
        .iter()
        .map(|phase| phase.as_str())
        .collect();
    assert_eq!(documented, declared);
    let of = |command: &str| -> Vec<&str> {
        rows.iter()
            .filter(|(_, owner)| owner == command)
            .map(|(name, _)| name.as_str())
            .collect()
    };
    assert_eq!(of("generate"), GENERATE_PHASES);
    assert_eq!(of("compare"), COMPARE_PHASES);
}

#[test]
fn a_compare_profile_times_its_own_phases_and_counts_git_and_sh() {
    let root = tempfile::tempdir().unwrap();
    let profile_dir = root.path().join("profiles");
    let project = root.path().join("project");
    std::fs::create_dir_all(&project).unwrap();
    for file in ["openapi.yml", "components.yml"] {
        std::fs::copy(fixture().join(file), project.join(file)).unwrap();
    }
    std::fs::write(
        project.join("crozier.yml"),
        "spec: ./openapi.yml\ngenerators:\n  python:\n    output: ./sdk\n",
    )
    .unwrap();
    // The reference is crozier itself, with profiling off, so this directory holds
    // the compare process's profile alone.
    let reference = format!(
        "CROZIER_PROFILE= '{}' generate --no-config --spec \"$CROZIER_REFERENCE_SPEC\" \
         --output \"$CROZIER_REFERENCE_OUTPUT/sdk\"",
        crozier_bin().display()
    );
    let (output, wall) = timed(
        crozier(&project)
            .args(["compare", "--reference-command", &reference])
            .env("CROZIER_PROFILE", &profile_dir),
    );
    let stderr = String::from_utf8_lossy(&output.stderr);
    let profile = only_profile(&profile_dir);
    assert_eq!(profile.command, "compare");
    assert!(profile.total <= wall, "{profile:?}");
    // Discovery asks git for the work tree whether or not it finds one.
    assert!(profile.spawns["git"].0 >= 1, "{profile:?}");
    if cfg!(windows) {
        // crozier runs reference commands only where `sh` does (src/cli.rs), so
        // Windows reports the generator unchecked before any compare phase.
        assert_eq!(output.status.code(), Some(4), "{stderr}");
        assert!(!profile.spawns.contains_key("sh"), "{profile:?}");
        assert!(!profile.phases.contains_key("reference"), "{profile:?}");
        return;
    }
    assert_eq!(output.status.code(), Some(0), "{stderr}");
    assert_eq!(profile.spawns["sh"].0, 1, "{profile:?}");
    for name in COMPARE_PHASES {
        let (seconds, count) = profile.phase(name);
        assert!(seconds > 0.0 && count == 1, "{name}: {profile:?}");
    }
    let own: f64 = COMPARE_PHASES
        .iter()
        .map(|name| profile.seconds(name))
        .sum();
    assert!(own <= profile.total, "{profile:?}");
    // The reference phase contains the shell it ran; crozier's generation
    // contains its own generate phases.
    assert!(profile.spawns["sh"].1 <= profile.seconds("reference"));
    assert!(profile.seconds("emit") <= profile.seconds("generate"));
}

#[test]
fn a_document_fetched_by_url_records_its_curl_spawn() {
    use std::io::{BufRead, BufReader, Write};
    use std::sync::atomic::{AtomicUsize, Ordering};
    use std::sync::Arc;

    let listener = std::net::TcpListener::bind("127.0.0.1:0").expect("a loopback port");
    let address = listener.local_addr().unwrap();
    let served = Arc::new(AtomicUsize::new(0));
    let counter = Arc::clone(&served);
    let body = std::fs::read_to_string(fixture().join("components.yml")).unwrap();
    let server = std::thread::spawn(move || loop {
        let (mut stream, _) = listener.accept().expect("a request");
        let mut reader = BufReader::new(stream.try_clone().unwrap());
        let mut request = String::new();
        reader.read_line(&mut request).unwrap();
        if request.starts_with("GET /stop ") {
            return;
        }
        assert!(request.starts_with("GET /components.yml "), "{request}");
        let mut line = String::new();
        while reader.read_line(&mut line).unwrap() > 0 && !line.trim().is_empty() {
            line.clear();
        }
        write!(
            stream,
            "HTTP/1.1 200 OK\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{body}",
            body.len()
        )
        .unwrap();
        counter.fetch_add(1, Ordering::SeqCst);
    });

    let root = tempfile::tempdir().unwrap();
    let spec = root.path().join("openapi.yml");
    let text = std::fs::read_to_string(fixture().join("openapi.yml")).unwrap();
    std::fs::write(
        &spec,
        text.replace(
            "./components.yml",
            &format!("http://{address}/components.yml"),
        ),
    )
    .unwrap();
    let profile_dir = root.path().join("profiles");
    let (output, wall) = timed(
        crozier(root.path())
            .args(["generate", "--no-config", "--spec"])
            .arg(&spec)
            .arg("--output")
            .arg(root.path().join("out"))
            .env("CROZIER_PROFILE", &profile_dir),
    );
    std::net::TcpStream::connect(address)
        .and_then(|mut stop| stop.write_all(b"GET /stop HTTP/1.1\r\n\r\n"))
        .unwrap();
    server.join().expect("the server answered every request");
    assert!(
        output.status.success(),
        "{}",
        String::from_utf8_lossy(&output.stderr)
    );
    let profile = only_profile(&profile_dir);
    let fetched = served.load(Ordering::SeqCst) as u64;
    assert!(fetched >= 1);
    let (spawns, seconds) = profile.spawns["curl"];
    assert_eq!(spawns, fetched, "{profile:?}");
    assert!(seconds > 0.0 && seconds <= profile.total && profile.total <= wall);
}

#[test]
fn a_failing_generation_still_writes_its_profile() {
    let root = tempfile::tempdir().unwrap();
    let spec = root.path().join("broken.yml");
    std::fs::write(&spec, "openapi: 3.0.3\ninfo: [unclosed\n").unwrap();
    let profile_dir = root.path().join("profiles");
    let (output, wall) = timed(
        crozier(root.path())
            .args(["generate", "--no-config", "--spec"])
            .arg(&spec)
            .arg("--output")
            .arg(root.path().join("out"))
            .env("CROZIER_PROFILE", &profile_dir),
    );
    assert_eq!(output.status.code(), Some(1));
    let profile = only_profile(&profile_dir);
    assert_eq!(profile.command, "generate");
    assert!(profile.total <= wall, "{profile:?}");
    // It got as far as the first refusal check, and no further.
    assert!(profile.phases.contains_key("settings"), "{profile:?}");
    assert!(profile.phases.contains_key("refusal-checks"), "{profile:?}");
    assert!(!profile.phases.contains_key("emit"), "{profile:?}");
    assert!(!root.path().join("out").exists());
}

#[test]
fn concurrent_processes_each_write_their_own_profile() {
    let root = tempfile::tempdir().unwrap();
    let profile_dir = root.path().join("profiles");
    let children: Vec<std::process::Child> = (0..4)
        .map(|index| {
            std::process::Command::new(crozier_bin())
                .current_dir(root.path())
                .args(generate_args(&root.path().join(format!("out-{index}"))))
                .env("CROZIER_PROFILE", &profile_dir)
                .stdout(std::process::Stdio::null())
                .stderr(std::process::Stdio::null())
                .spawn()
                .expect("crozier starts")
        })
        .collect();
    let pids: BTreeSet<String> = children.iter().map(|c| c.id().to_string()).collect();
    for mut child in children {
        assert!(child.wait().unwrap().success());
    }
    let found = profiles(&profile_dir);
    assert_eq!(found.len(), 4, "{found:?}");
    let written: BTreeSet<String> = found
        .iter()
        .map(|p| p.file.split('-').nth(2).unwrap().to_string())
        .collect();
    assert_eq!(written, pids, "one file per process, named by its pid");
    for profile in &found {
        assert_eq!(profile.command, "generate");
        assert_eq!(
            profile
                .phases
                .keys()
                .map(String::as_str)
                .collect::<BTreeSet<_>>(),
            BTreeSet::from(GENERATE_PHASES)
        );
    }
}

#[test]
fn a_command_outside_generation_writes_one_profile_naming_it() {
    let root = tempfile::tempdir().unwrap();
    let profile_dir = root.path().join("profiles");
    let (output, wall) = timed(
        crozier(root.path())
            .args(["config", "--no-config"])
            .env("CROZIER_PROFILE", &profile_dir),
    );
    assert!(output.status.success());
    let profile = only_profile(&profile_dir);
    assert_eq!(profile.command, "config");
    assert!(profile.total > 0.0 && profile.total <= wall, "{profile:?}");
    assert!(profile.spawns.is_empty(), "{profile:?}");
}

#[test]
fn an_error_before_generation_still_writes_one_profile() {
    let root = tempfile::tempdir().unwrap();
    let profile_dir = root.path().join("profiles");
    let (output, wall) = timed(
        crozier(root.path())
            .args(["generate", "--config"])
            .arg(root.path().join("missing.yml"))
            .env("CROZIER_PROFILE", &profile_dir),
    );
    assert_eq!(output.status.code(), Some(1));
    assert!(String::from_utf8_lossy(&output.stderr).contains("missing.yml"));
    let profile = only_profile(&profile_dir);
    assert_eq!(profile.command, "generate");
    assert!(profile.total <= wall, "{profile:?}");
    assert!(!profile.phases.contains_key("load"), "{profile:?}");
}

#[test]
fn a_profile_that_cannot_be_written_never_fails_the_run() {
    let root = tempfile::tempdir().unwrap();
    let blocker = root.path().join("a-file");
    std::fs::write(&blocker, "").unwrap();
    let output = crozier(root.path())
        .args(["config", "--no-config"])
        .env("CROZIER_PROFILE", &blocker)
        .output()
        .unwrap();
    assert!(output.status.success());
    let stderr = String::from_utf8_lossy(&output.stderr);
    assert!(
        stderr.contains("could not write the CROZIER_PROFILE profile into")
            && stderr.contains("point CROZIER_PROFILE at a writable directory, or unset it"),
        "{stderr}"
    );
    assert!(String::from_utf8_lossy(&output.stdout).contains("generator `python`"));
}

/// A process's whole observable result: exit code, both streams, and every file
/// under its working directory, by `/`-separated relative path.
#[derive(Debug, PartialEq)]
struct Observed {
    code: Option<i32>,
    stdout: Vec<u8>,
    stderr: Vec<u8>,
    tree: BTreeMap<String, Vec<u8>>,
}

fn observed(command: &mut assert_cmd::Command, cwd: &Path) -> Observed {
    let output = command.output().expect("crozier runs");
    let mut tree = BTreeMap::new();
    let mut pending = vec![cwd.to_path_buf()];
    while let Some(dir) = pending.pop() {
        for entry in std::fs::read_dir(&dir).unwrap() {
            let path = entry.unwrap().path();
            let rel = path
                .strip_prefix(cwd)
                .unwrap()
                .to_string_lossy()
                .replace('\\', "/");
            if path.is_dir() {
                pending.push(path);
            } else {
                tree.insert(rel, std::fs::read(&path).unwrap());
            }
        }
    }
    Observed {
        code: output.status.code(),
        stdout: output.stdout,
        stderr: output.stderr,
        tree,
    }
}

#[test]
fn profiling_changes_no_output_message_or_exit_code() {
    let profile_root = tempfile::tempdir().unwrap();
    for (case, spec) in [
        ("generates", None),
        ("fails", Some("openapi: 3.0.3\ninfo: [unclosed\n")),
    ] {
        let mut runs = Vec::new();
        for setting in [
            None,
            Some(OsString::new()),
            Some(profile_root.path().join(case).into_os_string()),
        ] {
            let cwd = tempfile::tempdir().unwrap();
            for file in ["openapi.yml", "components.yml"] {
                std::fs::copy(fixture().join(file), cwd.path().join(file)).unwrap();
            }
            if let Some(text) = spec {
                std::fs::write(cwd.path().join("openapi.yml"), text).unwrap();
            }
            let mut command = crozier(cwd.path());
            command.args([
                "generate",
                "--no-config",
                "--spec",
                "openapi.yml",
                "--output",
                "out",
            ]);
            if let Some(value) = &setting {
                command.env("CROZIER_PROFILE", value);
            }
            let result = observed(&mut command, cwd.path());
            assert!(
                !result
                    .tree
                    .keys()
                    .any(|path| path.contains("crozier-profile-")),
                "{case}: a profile landed in the working tree"
            );
            runs.push(result);
        }
        assert_eq!(
            runs[0].code,
            Some(if spec.is_some() { 1 } else { 0 }),
            "{case}"
        );
        for run in &runs[1..] {
            assert!(
                run == &runs[0],
                "{case}: a profiled run differs from the unprofiled one"
            );
        }
        assert_eq!(profiles(&profile_root.path().join(case)).len(), 1, "{case}");
    }
    // Unset and empty wrote nothing anywhere: the only profiles are the set runs'.
    assert_eq!(std::fs::read_dir(profile_root.path()).unwrap().count(), 2);
}

/// The median the recipe documents: the middle value, or the mean of the two.
fn median(values: &[f64]) -> f64 {
    let mut sorted = values.to_vec();
    sorted.sort_by(f64::total_cmp);
    let n = sorted.len();
    if n % 2 == 1 {
        sorted[n / 2]
    } else {
        (sorted[n / 2 - 1] + sorted[n / 2]) / 2.0
    }
}

/// Whether `printed` is `expected` at `places` decimals, allowing a last-place step
/// for the two programs' rounding of a value on the boundary.
fn states(printed: &str, expected: f64, places: i32) -> bool {
    let value: f64 = printed.trim_end_matches('%').parse().unwrap();
    (value - expected).abs() <= 1.01 * 10f64.powi(-places)
}

fn just(args: &[&str]) -> Output {
    std::process::Command::new("just")
        .current_dir(repo_root())
        .args(args)
        .env("CROZIER_BIN", crozier_bin())
        .env_remove("CROZIER_PROFILE")
        .output()
        .expect("just on PATH; `just bootstrap` needs it")
}

#[test]
fn the_profile_runtime_recipe_prints_the_profiles_it_keeps() {
    let spec = format!("{FIXTURE}/openapi.yml");
    let output = just(&["profile-runtime", &spec, "3"]);
    let stdout = String::from_utf8_lossy(&output.stdout).into_owned();
    assert!(
        output.status.success(),
        "{stdout}{}",
        String::from_utf8_lossy(&output.stderr)
    );
    let lines: Vec<&str> = stdout.lines().collect();
    let dir = PathBuf::from(
        lines
            .last()
            .and_then(|line| line.strip_prefix("profiles: "))
            .unwrap_or_else(|| panic!("the last line names the profiles: {stdout}")),
    );
    let found = profiles(&dir);
    assert_eq!(found.len(), 3, "{stdout}");

    let mut rows: BTreeMap<&str, Vec<&str>> = BTreeMap::new();
    for line in &lines[1..lines.len() - 2] {
        let cells: Vec<&str> = line.split_whitespace().collect();
        assert_eq!(cells.len(), 4, "{line}");
        rows.insert(cells[0], cells[1..].to_vec());
    }
    let mut expected: BTreeSet<&str> = BTreeSet::from(GENERATE_PHASES);
    expected.insert("total");
    assert_eq!(
        rows.keys().copied().collect::<BTreeSet<_>>(),
        expected,
        "{stdout}"
    );
    let totals: Vec<f64> = found.iter().map(|p| p.total).collect();
    let median_total = median(&totals);
    for (name, cells) in &rows {
        let values: Vec<f64> = if *name == "total" {
            totals.clone()
        } else {
            found
                .iter()
                .map(|p| p.phases.get(*name).map_or(0.0, |phase| phase.0))
                .collect()
        };
        let m = median(&values);
        let min = values.iter().copied().fold(f64::INFINITY, f64::min);
        assert!(states(cells[0], m, 6), "{name} median: {stdout}");
        assert!(states(cells[1], min, 6), "{name} minimum: {stdout}");
        assert!(
            states(cells[2], m / median_total * 100.0, 1),
            "{name} share: {stdout}"
        );
    }
    let spawns: Vec<f64> = found.iter().map(|p| p.spawns["ruff"].0 as f64).collect();
    let per_spawn: Vec<f64> = found
        .iter()
        .map(|p| p.spawns["ruff"].1 * 1000.0 / p.spawns["ruff"].0 as f64)
        .collect();
    let ruff = lines[lines.len() - 2];
    let words: Vec<&str> = ruff.split_whitespace().collect();
    assert_eq!(words[0], "ruff:", "{ruff}");
    assert!(states(words[1], median(&spawns), 1), "{ruff}");
    assert!(states(words[6], median(&per_spawn), 2), "{ruff}");
    std::fs::remove_dir_all(dir.parent().expect("the run's work directory")).unwrap();
}

#[test]
fn the_profile_runtime_recipe_refuses_what_it_cannot_run() {
    let missing = just(&["profile-runtime", "no/such/openapi.yml", "3"]);
    assert!(!missing.status.success());
    assert!(String::from_utf8_lossy(&missing.stderr)
        .contains("no OpenAPI document at 'no/such/openapi.yml'"));
    let spec = format!("{FIXTURE}/openapi.yml");
    let zero = just(&["profile-runtime", &spec, "0"]);
    assert!(!zero.status.success());
    assert!(
        String::from_utf8_lossy(&zero.stderr).contains("repeat must be a positive whole number")
    );
    assert!(zero.stdout.is_empty() && missing.stdout.is_empty());
}
