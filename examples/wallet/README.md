# A model of a wallet

The example of the skill [wio](../../plugins/wio/skills/wio/SKILL.md), as files.

| Path | What it is |
|---|---|
| `app/`, `docs/api.md` | the product: a small wallet, and what it promises |
| `compose.yaml`, `faults.yaml` | how the wallet is built and starts, and the fault: it is killed and starts again |
| everything else | the model |

It needs the command `wio` (`npm install -g @workersio/cli@latest`) and [uv](https://docs.astral.sh/uv/). Go into this folder
and run `wio lint`. It prints:

```
Clean · 4 promises, 2 actions, 1 resource, 4 checks, 1 fault
wallet: starts api; images: api; faults: 1
```

Then change something and run it again. In `checks/accounts.py`, for example, let the first check name a promise that
nobody wrote.

To run it, you need a project in [Workers](https://app.workers.io). Sign in with `wio login`, then:

```sh
wio run start wallet --branch main --limit 5m -p OWNER/NAME
```

The build takes the wallet from this repository, not from your copy. To run a wallet that you have changed, let `context` in
`compose.yaml` name your own repository. How a product is built, started and broken stands in the
[docs](https://workers.io/docs/compose-file).
