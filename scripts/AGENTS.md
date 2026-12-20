# shared-scripts

- The scripts every project, workflow and recipe shares (`lib.sh`, the installers, the
  boundary check, the release and smoke scripts). It is a project so a change to one of them
  selects a check of its own: `lint` runs ShellCheck over every `scripts/*.sh` (#1020).
- Tagged `type:crate`, as `tests/support` is: every project type may read a crate's files, and
  each project naming a script here in its `inputs` draws an edge to this project.
- Each script keeps its own runtime interface; nothing here is built or tested as a unit, and a
  script's behaviour is proved by the suites of the projects that run it.
