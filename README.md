# Skills for testing your product with Workers

[Workers](https://workers.io) runs your product, makes the calls that your users make, breaks things on purpose, and
checks what your product promises. What it promises and how it is called stand in a **model**, a folder of Python that
you change like your own code. These three skills teach your coding agent to work on it.

| Skill | Load it to |
|---|---|
| [build-a-model](plugins/wio/skills/build-a-model/SKILL.md) | write or change a model: promises, flows, inputs, resources, checks, faults, setups |
| [read-a-run](plugins/wio/skills/read-a-run/SKILL.md) | start a run, and find out what failed, what held and what was never judged |
| [file-a-bug](plugins/wio/skills/file-a-bug/SKILL.md) | play a failure again, decide who is wrong, and write it up |

Each is one page. They are plain Markdown, so you can read them yourself, or hand one to any agent.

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

The skills use the command `wio`:

```sh
npm install -g @workersio/cli
wio login
```

A model also needs Python 3.11 or newer, [uv](https://docs.astral.sh/uv/), and our Python library. On PyPI it is called
`workersio`, and in Python `wio`. The model's `pyproject.toml` names it, and `wio lint` installs it from there.

## See a small model

[examples/wallet](examples/wallet) is the example of build-a-model, as files:

```sh
git clone https://github.com/workersio/skills
cd skills/examples/wallet
wio lint
```

## Change them

Open a pull request. A skill stays one page of at most 1,000 words and says only what holds today. The rest stands in
the [docs](https://workers.io/docs); for an agent, they are one file: https://workers.io/docs/llms-full.txt.

Tried with `wio` 0.28.3 and version 0.6.4 of the Python library that a model uses.

MIT, see [LICENSE](LICENSE).
