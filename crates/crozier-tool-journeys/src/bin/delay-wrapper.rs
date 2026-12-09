//! A pass-through program the profile journeys stand in for another with. Copied in
//! as `ruff` (with the platform's executable suffix) first on `PATH`, or named as the
//! recipe's `CROZIER_BIN`, it appends one line to `WRAPPER_LOG`, sleeps
//! `WRAPPER_DELAY_MS` milliseconds, then runs the program at `WRAPPER_REAL` with the
//! same arguments and standard streams, exiting with its status. `WRAPPER_UNSET`, when
//! set, names one variable the real program does not inherit. `WRAPPER_SLEPT`, when
//! set, names a file that gains one line per invocation: the whole milliseconds the
//! sleep was measured to take, so a journey reads the delay that happened rather than
//! the one it asked for. Compiled rather than a
//! shell script because Windows starts only executables for a bare program name.

use std::ffi::OsString;
use std::io::Write;
use std::process::{Command, ExitCode};
use std::time::{Duration, Instant};

fn required(name: &str) -> Result<OsString, String> {
    std::env::var_os(name)
        .filter(|value| !value.is_empty())
        .ok_or_else(|| format!("{name} is unset; the profile journeys set it before running it"))
}

fn run() -> Result<ExitCode, String> {
    let log = required("WRAPPER_LOG")?;
    let delay = required("WRAPPER_DELAY_MS")?;
    let delay: u64 = delay
        .to_str()
        .and_then(|value| value.parse().ok())
        .ok_or_else(|| {
            format!("WRAPPER_DELAY_MS must be a whole number of milliseconds, not {delay:?}")
        })?;
    let real = required("WRAPPER_REAL")?;
    let args: Vec<OsString> = std::env::args_os().skip(1).collect();
    let mut line = String::from("run");
    for arg in &args {
        line.push(' ');
        line.push_str(&arg.to_string_lossy());
    }
    line.push('\n');
    std::fs::OpenOptions::new()
        .create(true)
        .append(true)
        .open(&log)
        .and_then(|mut file| file.write_all(line.as_bytes()))
        .map_err(|error| {
            format!(
                "could not append to WRAPPER_LOG {}: {error}",
                log.to_string_lossy()
            )
        })?;
    let asleep = Instant::now();
    std::thread::sleep(Duration::from_millis(delay));
    let slept = asleep.elapsed().as_millis();
    if let Some(record) = std::env::var_os("WRAPPER_SLEPT").filter(|path| !path.is_empty()) {
        std::fs::OpenOptions::new()
            .create(true)
            .append(true)
            .open(&record)
            .and_then(|mut file| writeln!(file, "{slept}"))
            .map_err(|error| {
                format!(
                    "could not append to WRAPPER_SLEPT {}: {error}",
                    record.to_string_lossy()
                )
            })?;
    }
    let mut command = Command::new(&real);
    command.args(&args);
    if let Some(name) = std::env::var_os("WRAPPER_UNSET").filter(|name| !name.is_empty()) {
        command.env_remove(name);
    }
    let status = command.status().map_err(|error| {
        format!(
            "could not run WRAPPER_REAL {}: {error}",
            real.to_string_lossy()
        )
    })?;
    Ok(status
        .code()
        .and_then(|code| u8::try_from(code).ok())
        .map_or(ExitCode::FAILURE, ExitCode::from))
}

fn main() -> ExitCode {
    run().unwrap_or_else(|message| {
        eprintln!("delay-wrapper: {message}");
        ExitCode::from(2)
    })
}
