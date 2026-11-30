# profile-runtime

- `just profile-runtime`'s scripts: `profile-runtime.sh` builds and runs crozier under
  `CROZIER_PROFILE`, `profile-summary.sh` tables the profiles. Their journeys live in
  `crozier-tool-journeys` (beside the `CROZIER_PROFILE` ones), which reads these files
  through `toolJourneyReads`; this project only lints them.
