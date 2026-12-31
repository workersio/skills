# A model of a wallet

The example of the skill [build-a-model](../../plugins/wio/skills/build-a-model/SKILL.md), as files.
It needs the command `wio` (`npm install -g @workersio/cli`) and [uv](https://docs.astral.sh/uv/). Go into this folder
and run `wio lint`. It prints:

```
Clean · 2 promises, 1 flow, 1 resource, 2 checks, 1 fault
```

Then change something and run it again. In `checks/accounts.py`, for example, let the first check name a promise that
nobody wrote.

There is no wallet behind it, so you can't start a run with it. The page `docs/api.md`, the part `api` and its address
`10.77.0.2:8080` belong to that wallet, so you don't find them here. Nor do you find the `[[fault]]` in `.workers/services.toml` that a
run needs to kill `api`. How a product is built, started and broken stands in the
[docs](https://workers.io/docs/sdk/build-and-services).
