# A skill for testing your product with Workers

[Workers](https://workers.io) runs your product, makes the calls that your users make, breaks things on purpose, and
checks what your product promises. What it promises and how it is called stand in a **model**, a folder of Python that
you change like your own code. This skill teaches your coding agent to work on it.

The skill is one file, [wio](plugins/wio/skills/wio/SKILL.md), in the order of the work:

1. **The words:** promise, action, input, resource, check, fault, setup, run, branch.
2. **Build or change a model,** and say how your product is built and started.
3. **Start a run and read it:** what failed, what held, what was never judged, and who is wrong.
4. **File a bug and check a fix.**

It is plain Markdown, so you can read it yourself, or hand it to any agent.

## Install

For any agent that takes skills:

```sh
npx skills add workersio/skills
```

As a plugin, in Claude Code:

```sh
claude plugin marketplace add workersio/skills
claude plugin install wio@wio
```

As a plugin, in Codex:

```sh
codex plugin marketplace add workersio/skills
codex plugin add wio@wio
```

The skill uses the command `wio`:

```sh
npm install -g @workersio/cli@latest
wio login
```

A model also needs Python 3.11 or newer, [uv](https://docs.astral.sh/uv/), and our Python library. On PyPI it is called
`workersio`, and in Python `wio`. The model's `pyproject.toml` names it, and `wio lint` installs it from there.

## See a small model

[examples/wallet](examples/wallet) is the example of the skill, as files, with the small wallet that it tests:

```sh
git clone https://github.com/workersio/skills
cd skills/examples/wallet
wio lint
```

[examples/shop](examples/shop) is a product with more parts: an app, PostgreSQL and Redis. Docker Compose and a run start it from
the same `compose.yaml`.

## Change it

Open a pull request. The skill stays one file and says only what holds today. The rest stands in
the [docs](https://workers.io/docs); for an agent, they are one file: https://workers.io/docs/llms-full.txt.

Tried with `wio` 0.28.13 and `workersio` 0.6.7.

MIT, see [LICENSE](LICENSE).
