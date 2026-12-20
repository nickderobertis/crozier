//! The Windows test lane's offline step schedules its own tasks (#1021). It
//! passes `--comparison-first=crozier-e2e`, so the gate starts the golden
//! comparison chain (the lane's longest) and its prerequisites first within
//! the usual pool, and runs every `parallelism: false` suite with nothing else
//! active, over exactly the tasks Nx would have run. Left to Nx, an exclusive
//! suite could start first and hold the pool alone while the chain waited.
//! The schedule is the gate's own `--plan`, taken over this checkout's real
//! Windows sweep graph; the task set it must equal is Nx's own `--graph`.

use std::collections::{BTreeMap, BTreeSet};
use std::path::{Path, PathBuf};
use std::process::Command;

use serde_json::Value;

const CI_WORKFLOW: &str = include_str!("../../../.github/workflows/ci.yml");
const JUSTFILE: &str = include_str!("../../../justfile");

fn root() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR")).join("../..")
}

/// The gate arguments the Windows lane's offline step passes `just ci-test`,
/// read from the `test-windows` job's step of that name.
fn windows_step_args() -> Vec<String> {
    let job = CI_WORKFLOW
        .split("\n  test-windows:\n")
        .nth(1)
        .expect("ci.yml has a test-windows job");
    let job = &job[..job.find("\n  test-").unwrap_or(job.len())];
    let mut lines = job
        .lines()
        .skip_while(|line| line.trim() != "- name: Test the affected projects");
    lines
        .next()
        .expect("test-windows tests the affected projects");
    let run = lines
        .next()
        .and_then(|line| line.trim().strip_prefix("run: just ci-test "))
        .expect("the step runs `just ci-test` on one line");
    run.split_whitespace().map(str::to_owned).collect()
}

/// `lane_test_targets` as the justfile sets it on Windows.
fn windows_lane_targets() -> String {
    let line = JUSTFILE
        .lines()
        .find(|line| line.starts_with("lane_test_targets := "))
        .expect("the justfile sets lane_test_targets");
    let windows = line
        .split("os() == \"windows\" { \"")
        .nth(1)
        .and_then(|rest| rest.split('"').next())
        .expect("lane_test_targets names Windows' targets");
    windows.to_owned()
}

struct Entry {
    id: String,
    start: usize,
    end: usize,
    role: String,
    company: String,
}

fn parse_schedule(plan: &str) -> Vec<Entry> {
    plan.lines()
        .filter_map(|line| line.strip_prefix("gate: schedule "))
        .map(|line| {
            let (steps, rest) = line.split_once(": ").expect("steps: task");
            let (start, end) = steps.split_once('-').expect("start-end");
            let (id, detail) = rest.split_once(" (").expect("task (role; company)");
            let (role, company) = detail
                .strip_suffix(')')
                .and_then(|detail| detail.split_once("; "))
                .expect("role; company");
            Entry {
                id: id.to_owned(),
                start: start.parse().expect("a step"),
                end: end.parse().expect("a step"),
                role: role.to_owned(),
                company: company.to_owned(),
            }
        })
        .collect()
}

fn nx_bin() -> PathBuf {
    ["nx", "nx.cmd", "nx.exe"]
        .iter()
        .map(|name| root().join("node_modules/.bin").join(name))
        .find(|path| path.exists())
        .expect("Nx is installed: run 'just bootstrap'")
}

#[test]
fn the_windows_sweep_starts_the_comparison_chain_first_and_runs_each_exclusive_suite_alone() {
    let step = windows_step_args();
    assert!(
        step.iter()
            .any(|arg| arg == "--comparison-first=crozier-e2e"),
        "the Windows offline step schedules the golden comparison chain first: {step:?}"
    );
    let targets = format!("--targets={}", windows_lane_targets());
    let plan = Command::new("node")
        .args([
            "tools/ci/gate.mjs",
            "--plan",
            "--sweep",
            "--platform=windows",
        ])
        .args(&step)
        .args(["--", "nx", "run-many", &targets])
        .current_dir(root())
        .env("NX_DAEMON", "false")
        .env_remove("NX_PARALLEL")
        .output()
        .expect("node runs the gate");
    let stdout = String::from_utf8_lossy(&plan.stdout);
    assert!(
        plan.status.success(),
        "{stdout}{}",
        String::from_utf8_lossy(&plan.stderr)
    );
    assert!(
        stdout.contains("each task dispatched by the gate, 3 at once"),
        "the pool keeps Nx's own size: {stdout}"
    );

    // The tasks Nx itself would run for that command.
    let command = stdout
        .lines()
        .find_map(|line| line.strip_prefix("gate: would run: nx "))
        .expect("the plan names its Nx command");
    let scratch = tempfile::tempdir().expect("a scratch directory");
    let graph_file = scratch.path().join("tasks.json");
    let graphed = Command::new(nx_bin())
        .args(command.split(' ').filter(|arg| *arg != "--skipNxCache"))
        .arg(format!("--graph={}", graph_file.display()))
        .current_dir(root())
        .env("NX_DAEMON", "false")
        .output()
        .expect("Nx runs");
    assert!(
        graphed.status.success(),
        "{}",
        String::from_utf8_lossy(&graphed.stderr)
    );
    let graph: Value =
        serde_json::from_str(&std::fs::read_to_string(&graph_file).expect("Nx wrote the graph"))
            .expect("the graph is JSON");
    let tasks = graph["tasks"]["tasks"]
        .as_object()
        .expect("the graph's tasks");
    let deps: BTreeMap<&str, Vec<&str>> = tasks
        .keys()
        .map(|id| {
            let list = graph["tasks"]["dependencies"][id]
                .as_array()
                .expect("each task's dependencies")
                .iter()
                .map(|dep| dep.as_str().expect("a task id"))
                .collect();
            (id.as_str(), list)
        })
        .collect();
    let held: BTreeSet<&str> = tasks
        .iter()
        .filter(|(_, task)| task["parallelism"] == false)
        .map(|(id, _)| id.as_str())
        .collect();

    let schedule = parse_schedule(&stdout);
    let scheduled: Vec<&str> = schedule.iter().map(|entry| entry.id.as_str()).collect();
    let unique: BTreeSet<&str> = scheduled.iter().copied().collect();
    assert_eq!(unique.len(), scheduled.len(), "each task is scheduled once");
    assert_eq!(
        unique,
        tasks.keys().map(String::as_str).collect::<BTreeSet<_>>(),
        "the schedule runs exactly Nx's task set"
    );

    // The chain: crozier-e2e's tasks and everything they wait on.
    let mut chain = BTreeSet::new();
    let mut stack: Vec<&str> = deps
        .keys()
        .copied()
        .filter(|id| id.starts_with("crozier-e2e:"))
        .collect();
    while let Some(id) = stack.pop() {
        if chain.insert(id) {
            stack.extend(deps[id].iter().copied());
        }
    }
    assert!(chain.contains("crozier-e2e:test"), "{chain:?}");
    assert!(
        chain.len() > 1,
        "the comparison waits on its replay build: {chain:?}"
    );
    let at: BTreeMap<&str, &Entry> = schedule
        .iter()
        .map(|entry| (entry.id.as_str(), entry))
        .collect();
    for entry in &schedule {
        assert_eq!(
            entry.role == "chain",
            chain.contains(entry.id.as_str()),
            "{} is the chain's exactly when it is in it",
            entry.id
        );
    }
    // A ready chain task never waits while another task takes a slot: from the step what it
    // waits on ends, nothing else starts before it does.
    let position: BTreeMap<&str, usize> = scheduled
        .iter()
        .enumerate()
        .map(|(index, id)| (*id, index))
        .collect();
    for id in &chain {
        let ready_at = deps[id].iter().map(|dep| at[dep].end).max().unwrap_or(0);
        assert!(
            at[id].start >= ready_at,
            "{id} starts before what it waits on ends"
        );
        for other in schedule
            .iter()
            .filter(|entry| entry.role != "chain" && entry.role != "noop")
        {
            assert!(
                other.start < ready_at || position[other.id.as_str()] > position[id],
                "{} started at step {} while {id}, ready at step {ready_at}, waited until step {}",
                other.id,
                other.start,
                at[id].start
            );
        }
    }
    let first_other = schedule
        .iter()
        .position(|entry| entry.role != "chain")
        .expect("other tasks run too");
    for id in chain.iter().filter(|id| deps[*id].is_empty()) {
        assert!(
            scheduled[..first_other].contains(id),
            "{id} starts before any other task"
        );
    }

    // Each exclusive suite runs with no other task active.
    assert!(!held.is_empty(), "the Windows sweep runs exclusive suites");
    for id in &held {
        let entry = at[id];
        assert_eq!(entry.role, "exclusive", "{id}");
        assert_eq!(entry.company, "alone", "{id}");
        for other in schedule
            .iter()
            .filter(|other| other.id != entry.id && other.role != "noop")
        {
            assert!(
                other.end <= entry.start || other.start >= entry.end,
                "{} ran beside the exclusive {id}",
                other.id
            );
        }
    }
}
