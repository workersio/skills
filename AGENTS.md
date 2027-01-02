# AGENTS.md

This repository holds one skill for work on a Workers model, packaged as a plugin for Claude Code and Codex.

| Path | What it is |
|---|---|
| `plugins/wio/skills/wio/SKILL.md` | the skill, one file: the words, the model, the run, the bug, the rules |
| `examples/wallet` | its example as files, with the wallet that it tests; `tools/check_example.py` holds the two to each other |
| `examples/shop` | a product with PostgreSQL and Redis, started from its compose file; the docs show these files: search https://workers.io/docs/llms-full.txt for `# Your product` |
| `plugins/wio/.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` | the plugin and its entry, for Claude Code |
| `plugins/wio/.codex-plugin/plugin.json`, `.agents/plugins/marketplace.json` | the same for Codex |
| `tools/check_install.py` | installs the skill from this folder in each way of the README, and refuses a changed plugin without a new version |

- The skill says each thing once, in plain words, with no rule that has no use today. No reference pages beside it.
- Every command in it is one that the newest published `wio` has, and every Python example passes `wio lint`.
- The example is the small wallet everywhere, and the small shop for a compose file. No real company, run or bug.
- A changed skill gets a new version number in both plugin files and the Claude marketplace entry, and a line in
  `CHANGELOG.md`.
