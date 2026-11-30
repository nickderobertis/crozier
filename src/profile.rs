//! Opt-in profile of crozier's own run time (`CROZIER_PROFILE`).
//!
//! When `CROZIER_PROFILE` names a directory, each process writes one
//! `crozier-profile-<pid>-<unix-nanos>.json` there as it exits, success or
//! error: its total time, the time and run count of each named [`Phase`], and
//! the spawn count and time of each [`Program`] it started. Unset or empty, the
//! variable is read once and every timer here is a no-op, so crozier's output
//! is unchanged. The file's shape (`schema_version` 1) is documented in
//! `docs/configuration.md`, whose phase table the profile journeys hold to
//! [`Phase::ALL`].

use std::ffi::OsString;
use std::path::PathBuf;
use std::sync::{Mutex, OnceLock};
use std::time::{Duration, Instant, SystemTime, UNIX_EPOCH};

/// The variable that turns profiling on by naming the profiles' directory.
pub const ENV: &str = "CROZIER_PROFILE";

/// The `schema_version` of the file this module writes.
pub const SCHEMA_VERSION: u32 = 1;

/// The command a profile is filed under: crozier's subcommands, and the
/// answers clap gives itself (`--version`, `--help`, a refused invocation).
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Command {
    /// `crozier` or `crozier generate`.
    Generate,
    /// `crozier init`.
    Init,
    /// `crozier config`.
    Config,
    /// `crozier compare`.
    Compare,
    /// `crozier schema`.
    Schema,
    /// The hidden `crozier internal-strip`.
    InternalStrip,
    /// `crozier --version`.
    Version,
    /// `crozier --help` (or a subcommand's).
    Help,
    /// An invocation clap refused.
    UsageError,
}

impl Command {
    /// The `command` value written for this command.
    #[must_use]
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Generate => "generate",
            Self::Init => "init",
            Self::Config => "config",
            Self::Compare => "compare",
            Self::Schema => "schema",
            Self::InternalStrip => "internal-strip",
            Self::Version => "version",
            Self::Help => "help",
            Self::UsageError => "usage-error",
        }
    }
}

/// A timed phase. Names are a published contract: new phases may be added,
/// existing ones are never renamed.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Phase {
    /// `generate`: config discovery and per-generator resolution.
    Settings,
    /// `generate`: reading and parsing the document and resolving its references.
    Load,
    /// `generate`: the document and name refusal checks.
    RefusalChecks,
    /// `generate`: building the IR.
    Lower,
    /// `generate`: rendering the files, formatting included.
    Emit,
    /// `generate`, inside [`Phase::Emit`]: the time in `ruff format`.
    Format,
    /// `generate`: cleaning the output tree, writing files and example records.
    Write,
    /// `compare`: running and locating the reference SDK.
    Reference,
    /// `compare`: crozier's own generation of the compared tree.
    Generate,
    /// `compare`: comparing the two trees.
    Parity,
}

impl Phase {
    /// Every phase, in the order the documentation lists them.
    pub const ALL: [Self; 10] = [
        Self::Settings,
        Self::Load,
        Self::RefusalChecks,
        Self::Lower,
        Self::Emit,
        Self::Format,
        Self::Write,
        Self::Reference,
        Self::Generate,
        Self::Parity,
    ];

    /// The `name` written for this phase.
    #[must_use]
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Settings => "settings",
            Self::Load => "load",
            Self::RefusalChecks => "refusal-checks",
            Self::Lower => "lower",
            Self::Emit => "emit",
            Self::Format => "format",
            Self::Write => "write",
            Self::Reference => "reference",
            Self::Generate => "generate",
            Self::Parity => "parity",
        }
    }
}

/// A program crozier starts, counted under its own name.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Program {
    /// `ruff format` and `ruff check`.
    Ruff,
    /// `git`, which `compare` asks for the work tree.
    Git,
    /// `sh`, which runs `compare`'s reference command.
    Sh,
    /// `curl`, which fetches a document another one names by URL.
    Curl,
}

impl Program {
    /// The `program` value written for this program.
    #[must_use]
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Ruff => "ruff",
            Self::Git => "git",
            Self::Sh => "sh",
            Self::Curl => "curl",
        }
    }
}

/// One phase's or one program's running total, in first-recorded order.
#[derive(Debug, Clone, Copy, PartialEq)]
struct Total {
    name: &'static str,
    elapsed: Duration,
    count: u64,
}

fn add(totals: &mut Vec<Total>, name: &'static str, elapsed: Duration) {
    match totals.iter_mut().find(|total| total.name == name) {
        Some(total) => {
            total.elapsed += elapsed;
            total.count += 1;
        }
        None => totals.push(Total {
            name,
            elapsed,
            count: 1,
        }),
    }
}

#[derive(Debug, Default)]
struct Totals {
    phases: Vec<Total>,
    spawns: Vec<Total>,
}

/// One process's profile while it runs.
#[derive(Debug)]
struct Recorder {
    dir: PathBuf,
    start: Instant,
    totals: Mutex<Totals>,
}

impl Recorder {
    /// A recorder for the variable's value; `None` when unset or empty.
    fn from_value(value: Option<OsString>) -> Option<Self> {
        let dir = value.filter(|value| !value.is_empty())?;
        Some(Self {
            dir: PathBuf::from(dir),
            start: Instant::now(),
            totals: Mutex::new(Totals::default()),
        })
    }

    fn totals(&self) -> std::sync::MutexGuard<'_, Totals> {
        // A panic while holding the lock leaves plain totals, still worth writing.
        self.totals
            .lock()
            .unwrap_or_else(std::sync::PoisonError::into_inner)
    }

    fn phase(&self, phase: Phase, elapsed: Duration) {
        add(&mut self.totals().phases, phase.as_str(), elapsed);
    }

    fn spawned(&self, program: Program, elapsed: Duration) {
        add(&mut self.totals().spawns, program.as_str(), elapsed);
    }

    /// The profile's JSON, with `total` as `total_seconds`.
    fn render(&self, command: Command, total: Duration) -> String {
        let totals = self.totals();
        let phases: Vec<String> = totals
            .phases
            .iter()
            .map(|t| {
                format!(
                    "{{\"name\":\"{}\",\"seconds\":{:.9},\"count\":{}}}",
                    t.name,
                    t.elapsed.as_secs_f64(),
                    t.count
                )
            })
            .collect();
        let spawns: Vec<String> = totals
            .spawns
            .iter()
            .map(|t| {
                format!(
                    "{{\"program\":\"{}\",\"spawns\":{},\"seconds\":{:.9}}}",
                    t.name,
                    t.count,
                    t.elapsed.as_secs_f64()
                )
            })
            .collect();
        format!(
            "{{\"schema_version\":{SCHEMA_VERSION},\"command\":\"{}\",\"total_seconds\":{:.9},\
             \"phases\":[{}],\"subprocesses\":[{}]}}\n",
            command.as_str(),
            total.as_secs_f64(),
            phases.join(","),
            spawns.join(","),
        )
    }

    /// Write the profile into its directory, creating it; the path written.
    fn write(&self, command: Command) -> std::io::Result<PathBuf> {
        let body = self.render(command, self.start.elapsed());
        let nanos = SystemTime::now()
            .duration_since(UNIX_EPOCH)
            .map_or(0, |since| since.as_nanos());
        let path = self.dir.join(format!(
            "crozier-profile-{}-{nanos}.json",
            std::process::id()
        ));
        std::fs::create_dir_all(&self.dir)?;
        std::fs::write(&path, body)?;
        Ok(path)
    }
}

/// The process's recorder: the variable is read once, on first use.
fn recorder() -> Option<&'static Recorder> {
    static RECORDER: OnceLock<Option<Recorder>> = OnceLock::new();
    RECORDER
        .get_or_init(|| Recorder::from_value(std::env::var_os(ENV)))
        .as_ref()
}

/// Start the process clock; call first thing in `main`.
pub fn start() {
    let _ = recorder();
}

/// A running phase; its time is added to the phase when it drops.
#[must_use = "a phase is timed until the guard drops"]
#[derive(Debug)]
pub struct PhaseTimer {
    phase: Phase,
    started: Option<Instant>,
}

/// Time the rest of the enclosing scope (or until dropped) as `phase`.
pub fn phase(phase: Phase) -> PhaseTimer {
    PhaseTimer {
        phase,
        started: recorder().map(|_| Instant::now()),
    }
}

impl Drop for PhaseTimer {
    fn drop(&mut self) {
        if let (Some(recorder), Some(started)) = (recorder(), self.started) {
            recorder.phase(self.phase, started.elapsed());
        }
    }
}

/// One child of a program, timed from just before its launch until the guard
/// drops. It is counted only once [`SpawnTimer::started`] says the process
/// started, so a program that could not be launched is never a spawn.
#[must_use = "a spawn is timed until the guard drops"]
#[derive(Debug)]
pub struct SpawnTimer {
    program: Program,
    clock: Option<Instant>,
    started: bool,
}

/// Time one launch of `program`; call [`SpawnTimer::started`] once it runs.
pub fn spawn(program: Program) -> SpawnTimer {
    SpawnTimer {
        program,
        clock: recorder().map(|_| Instant::now()),
        started: false,
    }
}

impl SpawnTimer {
    /// The process started, so it counts as a spawn when the guard drops.
    pub fn started(&mut self) {
        self.started = true;
    }
}

impl Drop for SpawnTimer {
    fn drop(&mut self) {
        if !self.started {
            return;
        }
        if let (Some(recorder), Some(clock)) = (recorder(), self.clock) {
            recorder.spawned(self.program, clock.elapsed());
        }
    }
}

/// Write this process's profile, if profiling is on. It never fails the run: a
/// profile that cannot be written is reported on stderr and dropped.
pub fn finish(command: Command) {
    let Some(recorder) = recorder() else { return };
    if let Err(error) = recorder.write(command) {
        eprintln!(
            "crozier: could not write the {ENV} profile into {}: {error}; point {ENV} at a \
             writable directory, or unset it",
            recorder.dir.display()
        );
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn unset_or_empty_records_nothing() {
        assert!(Recorder::from_value(None).is_none());
        assert!(Recorder::from_value(Some(OsString::new())).is_none());
    }

    #[test]
    fn totals_accumulate_per_name_in_first_recorded_order() {
        let recorder = Recorder::from_value(Some("unused".into())).unwrap();
        recorder.phase(Phase::Emit, Duration::from_millis(3));
        recorder.phase(Phase::Format, Duration::from_millis(1));
        recorder.phase(Phase::Emit, Duration::from_millis(2));
        recorder.spawned(Program::Ruff, Duration::from_millis(1));
        recorder.spawned(Program::Ruff, Duration::from_millis(1));
        assert_eq!(
            recorder.render(Command::Generate, Duration::from_millis(10)),
            "{\"schema_version\":1,\"command\":\"generate\",\"total_seconds\":0.010000000,\
             \"phases\":[{\"name\":\"emit\",\"seconds\":0.005000000,\"count\":2},\
             {\"name\":\"format\",\"seconds\":0.001000000,\"count\":1}],\
             \"subprocesses\":[{\"program\":\"ruff\",\"spawns\":2,\"seconds\":0.002000000}]}\n"
        );
    }

    #[test]
    fn writes_one_named_file_and_reports_an_unwritable_directory() {
        let dir = tempfile::tempdir().unwrap();
        let recorder =
            Recorder::from_value(Some(dir.path().join("nested").into_os_string())).unwrap();
        recorder.phase(Phase::Settings, Duration::from_nanos(1));
        let path = recorder.write(Command::Config).unwrap();
        let name = path.file_name().unwrap().to_string_lossy().into_owned();
        assert!(
            name.starts_with(&format!("crozier-profile-{}-", std::process::id()))
                && name.ends_with(".json"),
            "{name}"
        );
        let body = std::fs::read_to_string(&path).unwrap();
        assert!(body.contains("\"command\":\"config\""), "{body}");

        let file = dir.path().join("a-file");
        std::fs::write(&file, "").unwrap();
        let blocked = Recorder::from_value(Some(file.into_os_string())).unwrap();
        assert!(blocked.write(Command::Config).is_err());
    }

    #[test]
    fn names_are_the_documented_ones() {
        let names: Vec<&str> = Phase::ALL.iter().map(|phase| phase.as_str()).collect();
        assert_eq!(
            names,
            [
                "settings",
                "load",
                "refusal-checks",
                "lower",
                "emit",
                "format",
                "write",
                "reference",
                "generate",
                "parity"
            ]
        );
        let commands = [
            Command::Generate,
            Command::Init,
            Command::Config,
            Command::Compare,
            Command::Schema,
            Command::InternalStrip,
            Command::Version,
            Command::Help,
            Command::UsageError,
        ];
        assert_eq!(
            commands.map(Command::as_str),
            [
                "generate",
                "init",
                "config",
                "compare",
                "schema",
                "internal-strip",
                "version",
                "help",
                "usage-error"
            ]
        );
        assert_eq!(
            [Program::Ruff, Program::Git, Program::Sh, Program::Curl].map(Program::as_str),
            ["ruff", "git", "sh", "curl"]
        );
    }
}
