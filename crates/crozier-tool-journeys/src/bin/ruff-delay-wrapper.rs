//! A `ruff` the profile journeys put first on `PATH`, copied in as `ruff` (with the
//! platform's executable suffix) so every platform's process search finds it. Each
//! invocation appends one line to `RUFF_WRAPPER_LOG`, sleeps `RUFF_WRAPPER_DELAY_MS`
//! milliseconds, then runs the real ruff at `RUFF_WRAPPER_REAL` with the same
//! arguments and standard streams, exiting with its status. A compiled stand-in rather
//! than a shell script, because Windows starts only executables for `ruff`.

use std::ffi::OsString;
use std::io::Write;
use std::process::{Command, ExitCode};
use std::time::Duration;

fn required(name: &str) -> Result<OsString, String> {
    std::env::var_os(name)
        .filter(|value| !value.is_empty())
        .ok_or_else(|| {
            format!("{name} is unset; the profile journeys set it before running crozier")
        })
}

fn run() -> Result<ExitCode, String> {
    let log = required("RUFF_WRAPPER_LOG")?;
    let delay = required("RUFF_WRAPPER_DELAY_MS")?;
    let delay: u64 = delay
        .to_str()
        .and_then(|value| value.parse().ok())
        .ok_or_else(|| {
            format!("RUFF_WRAPPER_DELAY_MS must be a whole number of milliseconds, not {delay:?}")
        })?;
    let real = required("RUFF_WRAPPER_REAL")?;
    let args: Vec<OsString> = std::env::args_os().skip(1).collect();
    let mut line = String::from("ruff");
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
                "could not append to RUFF_WRAPPER_LOG {}: {error}",
                log.to_string_lossy()
            )
        })?;
    std::thread::sleep(Duration::from_millis(delay));
    let status = Command::new(&real).args(&args).status().map_err(|error| {
        format!(
            "could not run the real ruff {}: {error}",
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
        eprintln!("ruff-delay-wrapper: {message}");
        ExitCode::from(2)
    })
}
