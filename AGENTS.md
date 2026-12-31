# AGENTS.md

This repository holds three skills for work on a Workers model, packaged as one plugin for Claude Code and Codex.

| Path | What it is |
|---|---|
| `plugins/wio/skills/*/SKILL.md` | the skills; each says a thing once, and names the other two where it leans on them |
| `plugins/wio/.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` | the plugin and its entry, for Claude Code |
| `plugins/wio/.codex-plugin/plugin.json`, `.agents/plugins/marketplace.json` | the same for Codex |

- A skill is one page: at most 1,000 words, plain words, no rule without a use today.
- Every command in a skill is one that the newest published `wio` has, and every example passes `wio lint`.
- The example is the small wallet in all three. No real company, run or bug in any of them.
- A changed skill gets a new version number in both plugin files and the Claude marketplace entry, and a line in
  `CHANGELOG.md`.
