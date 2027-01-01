# Changelog

All notable changes to `@workersio/skills` are tracked here.

## 1.1.0

- The skill says where each line of a compose file goes in `build.toml` and `services.toml`, and what is different there.
- `examples/shop` is a product with a compose file, and its two files for a run.
- It says where a run can stop a call, which files change for a new flow, check or setup, and that nothing warns about a
  flow whose class the client doesn't take in.

## 1.0.0

- The skill `wio` is written anew, as one file for work on a Workers model: the words, how to build or change a model,
  how to start and read a run, how to file a bug and check a fix.
- `examples/wallet` is its example as files, and a check holds the two to each other.
- The older skill of this name, with `$wio scan`, `test`, `workload`, `review` and `doctor`, is gone, with its reference pages,
  helpers and hooks. It stands in the history, at `0e3950f`.

## 0.1.0

- Initial skill and plugin package.
- Added command modes: `scan`, `test`, `workload`, `review`, and `doctor`.
- Added Codex and Claude Code plugin metadata.
- Added optional subagents and hook reminders.
- Added testing reference library under `plugins/wio/skills/wio/references/`.
