//! The `crozier` binary — the process shim. It parses argv and maps the
//! library's result to an exit code; all real logic lives in `crozier::cli`, so
//! this file is intentionally excluded from the coverage measurement (it runs
//! only when the built binary runs, which the e2e tier exercises).

use std::process::ExitCode;

use crozier::cli::{execute, parse_args};

/// Schema resolution and lowering recurse once per nesting level of the
/// document, so the platform's main-thread stack (1 MiB on Windows, 8 MiB on
/// Linux) would otherwise bound which real specs generate. Run on a thread
/// whose stack is the same on every platform; it is reserved, not committed.
const STACK_BYTES: usize = 64 * 1024 * 1024;

fn main() -> ExitCode {
    crozier::profile::start();
    let spawned = std::thread::Builder::new()
        .name("crozier".to_owned())
        .stack_size(STACK_BYTES)
        .spawn(run);
    let worker = match spawned {
        Ok(worker) => worker,
        Err(error) => {
            eprintln!(
                "crozier: could not start a thread with a {} MiB stack: {error}; free memory or raise the process's virtual memory limit, then retry",
                STACK_BYTES / (1024 * 1024)
            );
            return ExitCode::FAILURE;
        }
    };
    match worker.join() {
        Ok(code) => code,
        Err(panic) => std::panic::resume_unwind(panic),
    }
}

fn run() -> ExitCode {
    use crozier::profile::{finish, Command};
    match parse_args(std::env::args_os()) {
        Ok(cli) => {
            let command = cli.profiled_command();
            let result = execute(cli);
            finish(command);
            match result {
                Ok(code) => ExitCode::from(code),
                Err(message) => {
                    eprintln!("crozier: {message}");
                    ExitCode::FAILURE
                }
            }
        }
        // clap already printed help/version/usage; propagate its exit code.
        Err(e) => {
            finish(match e.kind() {
                clap::error::ErrorKind::DisplayVersion => Command::Version,
                clap::error::ErrorKind::DisplayHelp => Command::Help,
                _ => Command::UsageError,
            });
            e.exit()
        }
    }
}
