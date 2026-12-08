//! Issue #601: a run of this suite started without the generator's build — a
//! bare `cargo nextest run -p crozier-e2e` after a source edit — refuses the
//! stale binary instead of proving the edit against the generator built before
//! it. Driven as such a run is: this suite's own executable, a real binary and
//! the dep-info cargo writes beside it, real modification times.

use std::path::Path;
use std::process::{Command, Output};
use std::time::{Duration, SystemTime};

/// One journey's first step, as every journey takes it: ask the harness for
/// the generator and run it.
#[test]
#[ignore = "the direct run the generator_freshness tests start as a subprocess"]
fn direct_run_probe() {
    let version = crate::crozier()
        .arg("--version")
        .output()
        .expect("run the generator");
    assert!(version.status.success(), "{version:?}");
    print!("{}", String::from_utf8_lossy(&version.stdout));
}

/// [`direct_run_probe`] against `binary`, outside any nextest run.
fn direct_run(binary: &Path) -> Output {
    Command::new(std::env::current_exe().expect("this suite"))
        .args([
            "generator_freshness::direct_run_probe",
            "--exact",
            "--ignored",
            "--nocapture",
        ])
        .env("CARGO_BIN_EXE_crozier", binary)
        .env_remove("NEXTEST_RUN_ID")
        .output()
        .expect("start the direct run")
}

fn set_modified(path: &Path, time: SystemTime) {
    std::fs::File::options()
        .write(true)
        .open(path)
        .and_then(|file| file.set_modified(time))
        .unwrap_or_else(|error| panic!("{}: {error}", path.display()));
}

#[test]
fn a_direct_run_refuses_a_generator_older_than_its_build_inputs() {
    // A build as cargo leaves one: the binary in a profile directory, and the
    // dep-info beside it naming the inputs it was built from, one of them with
    // a space in its path.
    let target = tempfile::tempdir().expect("a target directory");
    let profile = target.path().join("e2e");
    let sources = target.path().join("source tree");
    std::fs::create_dir_all(&profile).unwrap();
    std::fs::create_dir_all(&sources).unwrap();
    let binary = profile.join(format!("crozier{}", std::env::consts::EXE_SUFFIX));
    std::fs::copy(crate::crozier_bin(), &binary).expect("copy the built generator");
    let inputs = [sources.join("lib.rs"), sources.join("emit.rs")];
    for input in &inputs {
        std::fs::write(input, "").unwrap();
    }
    let dep_info: Vec<String> = inputs
        .iter()
        .map(|input| input.display().to_string().replace(' ', "\\ "))
        .collect();
    std::fs::write(
        binary.with_extension("d"),
        format!("{}: {}\n", binary.display(), dep_info.join(" ")),
    )
    .unwrap();
    let built = SystemTime::now() - Duration::from_secs(3600);
    set_modified(&binary, built);
    for input in &inputs {
        set_modified(input, built - Duration::from_secs(60));
    }

    let current = direct_run(&binary);
    let said = String::from_utf8_lossy(&current.stdout);
    assert!(
        current.status.success() && said.contains(&format!("crozier {}", crozier::VERSION)),
        "a current generator runs:\n{said}{}",
        String::from_utf8_lossy(&current.stderr)
    );

    // A source edited after the build.
    set_modified(&inputs[1], built + Duration::from_secs(60));
    let stale = direct_run(&binary);
    let said = String::from_utf8_lossy(&stale.stderr);
    assert!(
        !stale.status.success()
            && said.contains(&format!(
                "is older than its build input {}",
                inputs[1].display()
            ))
            && said.contains(
                "rebuild it with `cargo build --locked --profile e2e -p crozier --bin crozier`"
            )
            && said.contains("just test-e2e"),
        "a stale generator is refused with the rebuild command:\n{said}"
    );

    // The rebuild's effect: the binary is the newest file again.
    set_modified(&binary, built + Duration::from_secs(120));
    assert!(direct_run(&binary).status.success());

    // A source removed after the build leaves the binary stale too, and a
    // dep-info file that is not one is said, not skipped.
    std::fs::remove_file(&inputs[0]).unwrap();
    let said = direct_run(&binary);
    assert!(
        String::from_utf8_lossy(&said.stderr).contains(&format!(
            "is older than its build input {}",
            inputs[0].display()
        )),
        "{said:?}"
    );
    std::fs::write(binary.with_extension("d"), "not dep-info\n").unwrap();
    let said = direct_run(&binary);
    assert!(
        !said.status.success()
            && String::from_utf8_lossy(&said.stderr)
                .contains("cannot tell whether the crozier binary is current"),
        "{said:?}"
    );

    // An installed binary has no dep-info beside it and declares no inputs.
    std::fs::remove_file(binary.with_extension("d")).unwrap();
    assert!(direct_run(&binary).status.success());
}

sdk_env_full_schema!("generator_freshness.rs";
    ;
    "it generates no SDK (a refusal, another command or a repository tool), so it documents no worked call":
    a_direct_run_refuses_a_generator_older_than_its_build_inputs,
);
