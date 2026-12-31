---
name: build-a-model
description: Load before you write or change a model of a product, in the folder that `wio lint` checks.
---

# How to build a model

A model is a folder of Python that says what your product promises. A run starts the product, makes calls, breaks things, and checks the promises. Example: a [wallet](https://github.com/workersio/skills/tree/main/examples/wallet).

**You have a model already?** Start with its `README.md`.

## The seven parts

**1. A promise** is one sentence that users rely on, in your docs' words.

```python
# promises.py, in the list PROMISES; holds: "per call", "always" or "at end"
dict(id="P-AMT-1", holds="per call", surface="external", source="docs", cite="docs/api.md",
     says="An amount of zero or less is refused.", quote="400 unless amount is above zero"),
```

Not in your docs? `source="assumed"`, and `rests_on="why"` for `quote` and `cite`. Aim for 5 to 20, in your users' words, each with any number of checks. A small rule is no promise of its own: name it in the `details` of a bigger one.

**2. A flow** is one thing users do. It judges nothing.

```python
# flows/accounts.py, in class Accounts
@flow
def deposit(self, account: Account, amount: Amount) -> requests.Response:
    """Put AMOUNT into ACCOUNT."""
    return self.post("/deposit", json={"account": account, "amount": amount})
```

`client/client.py` takes the class in, or no run makes the call: `class Wallet(requests.Session, Accounts)`.

**3. Inputs** say which values the run may pick.

```python
# domains.py
Amount = Annotated[int, domain("amount", doc="cents", legal=[1, 50, 500], edges=[0])]
Account = Annotated[str, domain("account", ref=accounts, take="key", invalid=["nobody"])]
```

`edges` lie at and past a limit. `ref` takes an existing row: a flow or setup creates some.

**4. A resource** is what users can see. The run reads it around each step.

```python
# resources/accounts.py
@resource(entity="account", key="name")
def accounts(wallet) -> list[dict]:
    """Every account, with its balance."""
    answer = wallet.get("/accounts")
    answer.raise_for_status()
    return answer.json()
```

**5. A check** compares with the right answer.

```python
# checks/accounts.py
@check(promise="P-AMT-1")
def zero_is_refused(deposit: Flow) -> None:
    """A deposit of zero answers 400."""
    skip_unless(deposit.inputs["amount"] <= 0 and deposit.status is not None, "above zero, or no answer")
    expect(deposit.status == 400, f"answered {deposit.status}")

@check(promise="P-BAL-1")   # its row says: "No balance is below zero."
def never_negative(accounts: Resource) -> None:
    expect(all(a["balance"] >= 0 for a in accounts.now), f"{accounts.now}")
```

A parameter's name picks a flow or a resource. `skip_unless` says why it judges nothing. `accounts.before` has the rows from before the call; other calls may run beside it.

**6. A fault** is what may go wrong. The run picks the moment.

```python
# faults/__init__.py
process_killed = fault("process_killed")
```

**7. A setup** says what may break, and hands over what the others take by name.

```python
# setups/wallet.py
@setup(fault_targets={"process_killed": ["api"]})
def wallet():
    yield {"wallet": Wallet("http://10.77.0.2:8080")}
```

Handing over `wallet` switches on `accounts`, which takes it. Your containers stand in `.workers/services.toml` and start first. There, `[part.api]` with its `address`, and a `[[fault]]` with `kind = "process_killed"` and `part = "api"`, let the run kill `api` and restart it. Search the [docs](https://workers.io/docs/llms-full.txt) for `services.toml`.

## The folder

`promises.py`, `domains.py`, `flows/`, `client/`, `resources/`, `checks/`, `faults/`, `setups/`, `shape.toml`, `.workers/`, and `pyproject.toml`, with the dependency `workersio`. Import `flow` and `Flow` from `wio`, your own as `from ..domains import Amount`.

`wio lint` must say "Clean" before every run. Only a run shows which checks were never judged.

## Five rules

1. **Write each thing once.** The setup decides what is on.
2. **One check judges one promise,** and never takes the right answer from the one it judges. It skips what it can't know.
3. **See every check fail** before you trust it: `wio.judge(never_negative, {"accounts": [{"balance": -5}]})` must answer "failed". Then try a broken copy.
4. **Choose inputs by kind,** at and around each limit, never for one known bug.
5. **Replay a failure before you file it.** The check can be wrong too.
