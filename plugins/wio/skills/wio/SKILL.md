---
name: wio
description: Load before you write or change a Workers model of a product (the folder that `wio lint` checks), when you start a run with `wio`, read what came back or play a failure again, and when you file, link or close a `wio` issue or check its fix.
---

# Work on a Workers model

A model is a folder of Python that says what your product promises. A run starts the product, makes calls, breaks things, and checks the promises. The example is a [wallet](https://github.com/workersio/skills/tree/main/examples/wallet). The runs and the bug in parts 3 and 4 are made up: that wallet doesn't have it.

`RUN` stands for a run's id, `BUG-14` for an issue's key. Several projects in your account? Add `-p OWNER/NAME` to each `wio run`, `wio replay` and `wio issue`.

## 1. The words

| Word | What it is |
|---|---|
| Promise | one sentence that users rely on |
| Flow | one thing users do. It judges nothing |
| Input | which values the run may pick for a call |
| Resource | what users can see. The run reads it around each step |
| Check | compares with the right answer |
| Fault | what may go wrong. The run picks the moment |
| Setup | which parts are on, and what may break |
| Run | many paths through one setup, judged after each step |
| Branch | one path of a run, such as `#17`. After `wio run start` and `wio replay`, `--branch` is a branch of your product |

## 2. Build or change a model

You have a model already? Start with its `README.md`.

**A promise,** in the words of your docs:

```python
# promises.py, in the list PROMISES; holds: "per call", "always" or "at end"
dict(id="P-AMT-1", holds="per call", surface="external", source="docs", cite="docs/api.md",
     says="An amount of zero or less is refused.", quote="400 unless amount is above zero"),
```

Not in your docs? `source="assumed"`, and `rests_on="why"` in place of `quote` and `cite`. Aim for 5 to 20, each with any number of checks. A small rule is no promise of its own: name it in the `details` of a bigger one.

**A flow:**

```python
# flows/accounts.py, in class Accounts
@flow
def deposit(self, account: Account, amount: Amount) -> requests.Response:
    """Put AMOUNT into ACCOUNT."""
    return self.post("/deposit", json={"account": account, "amount": amount})
```

`client/client.py` takes the class in, or no run makes the call: `class Wallet(requests.Session, Accounts)`. Nothing warns you, `wio lint` neither. How often did a run make the call? `wio run log RUN --all-branches --steps --kind flowStart | grep -cw deposit`: `0` means never.

At each HTTP request that a call sends with `http.client`, `requests` or `httpx`, the run can stop it and let another call or a fault in. Two cases need a mark of yours, `point("before_commit")` from `wio`: a step that isn't HTTP, and a thread that the call starts itself.

**Inputs:**

```python
# domains.py
Amount = Annotated[int, domain("amount", doc="cents", legal=[1, 50, 500], edges=[0])]
Account = Annotated[str, domain("account", ref=accounts, take="key", invalid=["nobody"])]

# A withdrawal is drawn around the balance of an account: at it, below it, and above it.
Balance = Annotated[int, domain("balance", ref=accounts, take="balance")]
Gap = Annotated[int, domain("gap", doc="cents above the balance", legal=[-50, -1, 0], edges=[1, 50])]
Withdrawal = Annotated[int, domain("withdrawal", of=[Balance, Gap], make=lambda balance, gap: balance + gap)]
```

`edges` lie at and past a limit. `ref` takes an existing row: a flow or setup creates some. `make` builds a value from others, where the limit moves.

**A resource:**

```python
# resources/accounts.py
@resource(entity="account", key="name")
def accounts(wallet) -> list[dict]:
    """Every account, with its balance."""
    answer = wallet.get("/accounts")
    answer.raise_for_status()
    return answer.json()
```

An error raises here: an empty list would say that every account is gone.

**A check:**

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

A parameter's name picks a flow or a resource. `skip_unless` says why it judges nothing. A call has `inputs`, `status` (`None` without an answer), `answer` (what the flow returned) and `faults`.

**A check that compares with the rows from before** must know that no other call changed them meanwhile:

```python
# checks/accounts.py
def _alone(call: Flow, history: History) -> bool:
    """No other call ran since the read before CALL, so `before` is what CALL met."""
    others = [c for c in history if c.n != call.n and (c.t1 is None or c.t1 > call.before_began)]
    sending = [s for s in history.sending if s["n"] != call.n]
    return not (others or sending or call.together)

@check(promise="P-WD-1")
def overdraw_answers_409(withdraw: Flow, accounts: Resource, history: History) -> None:
    """A withdrawal of more than the account holds answers 409."""
    held = {a["name"]: a["balance"] for a in accounts.before}.get(withdraw.inputs["account"])
    amount = withdraw.inputs["amount"]
    skip_unless(withdraw.status is not None and held is not None, "no answer, or no such account")
    skip_unless(amount > held, "the balance covers it")
    skip_unless(_alone(withdraw, history), "another call beside it")
    expect(withdraw.status == 409, f"asked for {amount}, held {held}, answered {withdraw.status}")
```

`history: History` holds every call so far. A helper's name begins with `_`. With `at="end"` a check judges once, when a path is over and the product is quiet again: `answered_moves_are_kept` in the folder sums up all moves there.

**A fault:**

```python
# faults/__init__.py
process_killed = fault("process_killed")
```

**A setup** hands over what the others take by name:

```python
# setups/wallet.py
def back(handles, name, part):
    """What to ask after a fault: it is over only when `is_up` answers True."""
    return handles["wallet"].is_up

@setup(fault_targets={"process_killed": ["api"]}, fault_wait=back)
def wallet():
    yield {"wallet": Wallet("http://10.77.0.2:8080")}
```

Handing over `wallet` switches on `accounts`, which takes it. `is_up` is yours, in `client/`: does `GET /accounts` answer?

**A model with a fault needs a check with `at="end"`.** Right after a kill `api` still starts, so the rows can't be read, and `never_negative` isn't judged. With such a check the run waits at the end of a path until the fault is over, reads once more, and judges it and every other check that takes no flow. A check of a call, such as `overdraw_answers_409`, isn't asked again there.

**How your product is built and started** stands in two files. The first says what to build:

```toml
# .workers/build.toml
[source.wallet]
repo = "github.com/workersio/skills"
build = "docker build -t wallet examples/wallet/app && keep-image api wallet"
images = ["api"]
packages = ["requests==2.34.2", "certifi==2026.11.20", "charset-normalizer==3.5.3", "idna==3.22", "urllib3==2.8.1"]

[setup.wallet]
needs = ["wallet"]
```

The build runs on a machine of Workers, in the root of `repo`, at the branch that the run names. `repo` is yours. A private one needs `private = true`, and is the repository that your project is connected to. `keep-image NAME TAG` hands an image over; on your own machine that command isn't there, so try only the `docker build`. `packages` are what your client imports, with all that those need, each as a wheel for any system or for Alpine Linux.

The second says what starts, before the setup, and what a run may break. It kills `api`, and starts it again:

```toml
# .workers/services.toml
schema = 1
memory_mib = 1024
python_path = ["py"]

[[file]]
from = "wallet/py"
to = "py"

[disks]
data = 256

[[container]]
name = "api"
image = "build:wallet/api"
network = "bridge"
args = ["/usr/local/bin/python3", "-u", "/wallet.py"]
disk = { "/data" = "data" }
ready = ["/usr/local/bin/python3", "-c", "import urllib.request as u; u.urlopen('http://10.77.0.2:8080/accounts')"]

[part.api]
address = "10.77.0.2"
ports = [8080]

[[fault]]
kind = "process_killed"
part = "api"
```

Five names must each stay the same wherever they stand:
- the setup, `wallet`: the function and `[setup.wallet]`
- the source, `wallet`: in `needs`, `build:wallet/api` and `wallet/py`
- the image, `api`: in `images`, `keep-image` and `build:wallet/api`
- the container, `api`: also the part, and the target in `fault_targets`
- the client, `wallet`: the key after `yield`, and the parameter of each function in `resources/`

**Your product has a compose file?** Workers doesn't read it. Start from [examples/shop](https://github.com/workersio/skills/tree/main/examples/shop), a whole model, with PostgreSQL and Redis:

```bash
git clone --depth 1 https://github.com/workersio/skills
cp -r skills/examples/shop shop-model
cd shop-model
wio lint
```

Good: `Clean`. That speaks of the Python files only: no command checks the two files in `.workers/` without a run. `compose.yaml`, `app/`, `docs/` and `README.md` are the shop itself: delete them, and point each `quote` and `cite` in `promises.py` to your own docs. Then put the product in its place, with the lines of its compose file in the two files in `.workers/`:

| In compose | Here |
|---|---|
| `build` | `build`, which runs in the root of the repository, and `images` in `build.toml`, then `image = "build:SOURCE/NAME"`. With a `target`: `docker build --target NAME …`, and take the stage that you ship. A development stage often downloads or compiles when it starts, and a run has no internet |
| `image: postgres:17` | `image = "docker.io/library/postgres@sha256:…"`: registry and digest, no tag. `docker pull postgres:17` prints the digest |
| `command` | `args`, a list of words. A line of shell: `["/bin/sh", "-c", "…"]` |
| `entrypoint`, `user` | no field: they come from the image, so set them in your `Dockerfile` |
| `environment`, `env_file` | `env`, with addresses in place of names, and the value itself in place of `${NAME}` |
| `working_dir` | `directory` |
| `ports` | no field: every port of a container is open at its address |
| `volumes` with a name | one disk for each in `[disks]`, with its size in MiB, and `disk` in the container. 512 is enough to start: an empty PostgreSQL takes 40, MariaDB 165, MySQL 210 |
| `volumes` with a path of your machine | no field: copy the files into the image, in your `Dockerfile` |
| `tmpfs` | `memory`, with a size in MiB |
| `cap_add` | `capabilities` |
| `depends_on` | the order of the containers: each one waits until the one before it is ready |
| `healthcheck` | `ready`, a list of words as in `args`, and the first one is a full path |
| `restart` | `restarts`, a number |
| others, such as `networks`, `container_name` or `expose` | no field: leave them out |
| a service that neither the model nor the product calls: a proxy, a front end, an admin page | leave it out |

A container that does one job and ends, such as a migration, stops the run. Put its command before that of your app: `args = ["/bin/sh", "-c", "migrate && exec serve"]`.

Four things are different from compose:

1. **Containers have addresses, not names.** With `network = "bridge"` in each, the first one has `10.77.0.2`, the next one `10.77.0.3`, and so on: `db:5432` becomes `10.77.0.2:5432`. `localhost` is a name too: write `127.0.0.1`. Does a name stand in your code? Read it from a variable first. Added, removed or moved a container? Correct the addresses in `env`, `ready`, `[part.NAME]` and the setup.
2. **The files of an image are read-only.** Each folder that the program writes to needs a `disk` or a `memory`. A `disk` keeps its files when the run kills the container, `memory` doesn't. A `disk` isn't empty: it holds `lost+found`. A database that refuses it needs a folder inside, as `PGDATA` in `db`.
3. **A `VOLUME` of an image** needs a `disk` or a `memory` with exactly the same path.
4. **A container has no rights,** even if its program runs as root. List what it needs in `capabilities`. For an image that changes the owner of a folder and then its own user, the five of `db` in the shop are usually enough. A port below 1024, such as 80, needs `CAP_NET_BIND_SERVICE`.

**Your image has a `USER` line?** Then its program doesn't run as root, and rights don't help it. It can write to a `disk` and listen on ports from 1024. For a folder in `memory`, make the folder in your `Dockerfile` with `chmod 1777`.

These official images started in our runs:

- PostgreSQL 17: as `db` of the shop, with your digest.
- PostgreSQL 18 and 19: as `db`, with your digest and your version in the path of `ready`, but with the `disk` at `/var/lib/postgresql`. `PGDATA` stays as it is. For 19, our runs also gave the right `CAP_KILL`.
- Redis 7: as `cache` of the shop.

In an `-alpine` image of PostgreSQL the path is `/usr/local/bin/pg_isready`. Of the `-alpine` images, only the one of PostgreSQL 18 started in our runs. No version in the compose file? `docker run --rm postgres --version` prints it.

Not tried in a run yet. Each was started, killed and started again, but only with Docker on a machine of ours, with read-only files and only the rights named here:

- PostgreSQL 14 to 16: as `db`, with your digest, and your version in the path of `ready`.
- Redis 7 with `/data` on a `disk`: as `cache`, but with the five rights of `db`. Redis 8: as `cache`, but without `capabilities`.
- MariaDB 11.8: a `disk` at `/var/lib/mysql`, `memory = { "/run/mysqld" = 1, "/tmp" = 64 }`, the five rights of `db`, `ready = ["/usr/bin/mariadb-admin", "-h", "127.0.0.1", "ping"]`.
- MySQL 8.0, only as `mysql:8.0-debian`: a `disk` at `/var/lib/mysql`, `args = ["--datadir=/var/lib/mysql/data"]`, `memory = { "/run/mysqld" = 1, "/tmp" = 64 }`, the five rights of `db`, `ready = ["/usr/bin/mysqladmin", "-h", "127.0.0.1", "ping"]`.
- nginx: `memory = { "/var/cache/nginx" = 64, "/run" = 1 }`, the three rights of `cache` and `CAP_NET_BIND_SERVICE`, `ready = ["/usr/bin/curl", "-fsS", "-o", "/dev/null", "http://127.0.0.1:80/"]`.

**These images don't start in a run yet:** `mysql:8.0`, `mysql:8.4` and `mysql:9`, and each image that is built on Oracle Linux or Amazon Linux, also one that you build yourself. With Docker they start, so the trial below doesn't show it.

**Any other image:** this starts it alone on your machine, with the limits of a run on files and rights, and without a network. Its variables go after `-e`. On a Mac with an Apple chip, add `--platform linux/amd64`: a run takes the image for that platform, and `mysql:8.0-debian` exists for no other.

```bash
docker run --rm --read-only --cap-drop ALL \
  --security-opt no-new-privileges \
  --sysctl net.ipv4.ip_unprivileged_port_start=1024 \
  --network none -v /dev/null:/etc/hosts \
  IMAGE
```

`Read-only file system`: add `--tmpfs FOLDER:exec`, or `--tmpfs FOLDER:exec,mode=755` if the image doesn't have the folder. `Operation not permitted` or `Permission denied`: add a right, for example `--cap-add CAP_CHOWN`, which helps only a program that runs as root. Then write the same into `services.toml`. This isn't the run: your other containers are missing, so an app that connects to its database at the start ends with a connection error; docker gives each `VOLUME` a place by itself (`docker image inspect -f '{{.Config.Volumes}}' IMAGE` lists them), and it doesn't show what a start after a kill needs: give a database on a `disk` the five rights of `db`.

**The run doesn't start?** `wio run view RUN` gives the reason. For `services.toml` it is usually one of these:

| The reason | What to do |
|---|---|
| `The model's run files cannot be used, so the run was not started: .workers/services.toml: …` | an error in the file, or a field that doesn't exist here, such as `restart`: correct what it names |
| `The run could not be started because of a fault on our side, in how we build your product; …` | you get this also for a `VOLUME` without a place. Give it a `disk` or a `memory`. For Redis: `memory = { "/data" = 64 }` |
| `The run could not be started because of a fault on our side; we tried …` | you get this also for an image that we can't read: its digest is wrong, or the image is private. Correct the digest, or build the image in `build.toml` |
| `The run could not be started because of a fault on our side. Nothing is wrong with your branch. …` | you get this also for an image that doesn't start in a run yet, such as `mysql:9`: use another one, such as `mysql:8.0-debian`. No such image? Start the run again. If it fails in the same way, write to us in Slack |
| `The setup did not come up with your branch and the model folder you sent, so the run was not started.` | as a rule a container ended before it was ready, or its `ready` never succeeded. The run has no log, so go through the four points above for each container, then try its image as above |

**A check that finds nothing to read decides nothing,** and a run can pass that way: after a loss of the whole database your product answers an error, and there are no rows to compare. So give each check that reads after a fault a second one: the product answers again. In the shop that is `the_shop_is_back`. For a product that confirms nothing, it is the smallest honest check.

`wio lint` doesn't read these two files. All fields: [Build and services](https://workers.io/docs/sdk/build-and-services). The page doesn't open for you? Search https://workers.io/docs/llms-full.txt for `services.toml`.

**The folder:** `promises.py`, `domains.py`, `flows/`, `client/`, `resources/`, `checks/`, `faults/`, `setups/`, `shape.toml` (one line: `tree = "."`), `.workers/`, and `pyproject.toml`, with the dependency `workersio`. A package of pip's that your client imports stands in four files: `dependencies` in `pyproject.toml`, `imports = ["httpx"]` in `shape.toml` (not for `requests`), `packages` in `build.toml`, and `[[file]]` with `python_path` in `services.toml`, as in the wallet. Import `flow` and `Flow` from `wio`, your own as `from ..domains import Amount`.

| New | Always | In some cases |
|---|---|---|
| A flow | the method in `flows/` | `client/client.py`, if its class is new. `domains.py`, if it has a new input |
| A check | the function in `checks/` | `promises.py`, if the promise is new. `resources/`, if no resource reads what the check needs |
| A setup | the function in `setups/`, and `[setup.NAME]` in `build.toml` | `services.toml`, if it needs other containers. Without `setups = ["NAME"]`, a container starts in every setup |

**See every check fail** before you trust it. `wio.judge(never_negative, {"accounts": [{"balance": -5}]})` must answer "failed". For a call, make one up: `{"deposit": SimpleNamespace(inputs={"amount": 0}, status=200)}`. "not applied" means that it skipped. Then put the bug into your product, on a branch of its own, and see the check fail in a run.

## 3. Start a run and read it

**1. Lint:** `wio lint`, in the folder, before every run.
Good: `Clean`, and the counts grew by what you added.

**2. Start:** `wio run start wallet --branch main --limit 15m`
`ls setups` shows the setups. Take the smallest one that starts the part you changed, and before a release the full one. The model is the folder you stand in, the one with `shape.toml`, committed or not. `--branch` is a branch of the repository in `repo`, so yours can be `master`. Several sources? It goes to the first one from the repository of your project. `--ref SOURCE=BRANCH` names another's, else `ref` in `build.toml` does, else it is `main`. Does Workers keep your model in a model repository? Then how your product is built (`build.toml` and its scripts, in `.workers`) comes from that repository's main branch.
Good: a line `Model:` with your folder, and the run's id. The build doesn't count against the limit, the start of your product does.

**3. Follow:** `wio run log RUN --follow`
Good: calls with answers. Only errors? `wio run cancel RUN`, and mend that first.

**4. The outcome:** `wio run view RUN`

| It says | It means |
|---|---|
| `passed` | No check failed on these paths, in this setup, with these faults, in this time. No more than that. |
| `failed` | At least one check was false on at least one path. |
| `error` | It did not start, or it broke off: see the line `Error:`. "Your branch did not build" comes with the last lines of the build: mend the build, and start again. A fault on our side? Start again. The same once more: look at the names in `build.toml`. |
| `Not judged` | These checks had no case, or could not know. That is not a pass. |

`Totals:` ends with the faults. `0 faults`: nothing was broken, whatever the setup offers. Which struck, and when: `wio run log RUN --all-branches --steps --kind fault`.

Which model did it use? `wio run model RUN` lists its files, and `wio run model RUN promises.py` prints one. A run from a model folder has none there, so commit the folder before each run.

**5. Why was a check not judged?** `wio run log RUN --all-branches --steps --kind note | grep overdraw_answers_409 | sed 's/.*decided: //' | sort | uniq -c`
Good: each reason with its count, such as `5431 no call of withdraw`. A failed check has some too. If it never judged: more time, or better inputs. `accounts was not read` means that the product didn't answer. Right after a kill that is normal, as long as a check with `at="end"` judges later.

**6. The failures:** `wio run failures RUN`

```
FAILURE CAN PLAY STEP BRANCH STEPS ISSUE CHECK                          WHAT IT SAID
F1      yes        17 #17      419 -     accounts:never_negative        balances below zero: [{'name': 'alice', 'balance': -1}]
F2      yes        17 #17      537 -     accounts:overdraw_answers_409  asked for 1, held 0, answered 200
F3      yes       123 #125     371 -     accounts:refused_moves_nothing refused, but money moved
```

F1 and F2 broke at the same step: one cause, two checks. One check can also fill several lines, for alice and for bob: compare the calls.

**7. What led to one:** `wio replay show RUN F3`
It plays nothing. It prints the calls, answers and faults before the failure. `$wio_made` says how `domains.py` made an input: `"balance":"alice","gap":1` is alice's balance plus 1. Then compare a path that went well from the same point. `wio run branches RUN | grep '#125 '` names the PARENT, #65; `grep '#65 '` finds #124, `ok`: `wio run log RUN --branch 124 --path`.

**8. Play it again,** once the run is over: `wio replay RUN F2`

| Answer | Exit code | It means |
|---|---:|---|
| `The check failed in 3 of 3 plays on …` | 3 | It comes back. One play that fails the same check in the same way is enough. |
| `The check did not fail in 3 plays on …` | 0 | It did not show again on this build. |
| `Could not be played …` | 4 | You know nothing new. The next line says why. |

Could not be played, or refused? A repository that was connected only lately may not be ready for it yet. Write a small script that does the same calls on a fresh start, and run it three times with new data. It ends with `SHOWN` when the bug is there, and with `HOLDS` when the product answers right.

**9. Who is wrong?** A mistake in the model comes back in every replay too. Read each call and answer, and ask in this order:
1. The setup: did each part start, and stay up?
2. A stand-in for another service: does the real one answer like this?
3. The check: did it know enough? Did another call run beside this one?
4. The promise: do your docs say it? If it is `assumed`, decide first whether you promise it.
5. The product, if a real user can meet it, however rarely. It is no bug if your own rules forbid the input, or if somebody you trust would have to do wrong.

Let somebody who did not find it answer the same, from the run and not from your opinion.

F2 is the product: Alice had 0, asked for 1, and got it. F3 is the check: a deposit ran beside the refused withdrawal and moved the money. It must skip such a call, as `_alone` does in part 2.

**10. You mended the model? Start a new run.** A replay takes the model of the failed run, not your folder. Look for two things: the false alarm is gone, and a real failure still shows.

**11. Look closer with a narrow run:**

```
wio run start wallet --branch main --limit 15m --resources accounts --faults process_killed
```

`--faults none` breaks nothing. `--option NAME=VALUE` changes one option of the setup. A wrong name starts no run, and the answer lists the right ones.

## 4. File a bug and check a fix

A failed check is not a bug yet. Steps 8 and 9 come first.

**12. Is it known?** `wio issue list --status all`
There are 50 on a page; `--page 2` shows the next. Compare what happens, not the titles. One cause is one issue, also when several checks failed; a new cause on an old check is a new one. The same cause? Add this run to that issue, and stop here:

```
wio issue link BUG-14 --run RUN --path 17 --check accounts:overdraw_answers_409
```

`--path` is the branch of the run that failed.

**13. Write the title:** what goes wrong, and when, in a user's words.
Good: "A withdrawal larger than the balance is paid out". Not good: "overdraw_answers_409 fails".

**14. Write the text,** in a file `bug.md`:

```
**What we did**, on commit COMMIT, setup `wallet`, no fault:
1. Opened the account alice. It holds 0.
2. Withdrew 1 from alice.

**What came back:** 200, and the balance is -1.

**What should have come:** 409, and the balance stays 0.
The docs say: "409 when the balance is too low" (P-WD-1).

**How often:** 3 of 3 plays. See it: `wio replay RUN F2`
```

`COMMIT` stands in `wio run view RUN`, in the line `Commit:`. If the failure could not be played, write "3 of 3 runs of this script" as the last line, and add the script. Six steps at most, and no call that the failure doesn't need.

**15. Choose how bad it is.** First, what does the user lose?

| Level | What is lost |
|---|---|
| `critical` | Data is lost, wrong, or shown to somebody who may not see it. Or much money is gone for good. |
| `high` | Some money is gone for good, or out of reach. Or the service is down, or refuses its users. |
| `medium` | A small loss, or it is slow. |
| `low` | Nothing: it only looks wrong, or annoys. |

Then go one level down if the loss heals by itself or on a retry, and one more if only a forced kill brings it. The example is `critical`: the stored balance is wrong, and a plain call does it.

**16. File it:**

```
wio issue create "A withdrawal larger than the balance is paid out" --severity critical \
  --file bug.md --run RUN --path 17 --check accounts:overdraw_answers_409
```

Good: it prints the key. The same command sent again files nothing more.

**17. Play it on the fix:** `wio replay RUN F2 --branch fix/overdraw`
Good: `The check did not fail in 3 plays on …`. That is a first sign, not a proof. After a fix, a rare failure may need more plays before you trust that it is gone. On a branch, a replay always takes a new start, so a failure that depends on timing can stay away in some plays. `Could not be played` tells nothing about the fix.

**18. Look around the fix:** `wio run start wallet --branch fix/overdraw --limit 15m`
Good: in `wio run view RUN`, your check did not fail and does not stand under `Not judged`. Then try the neighbours, because a fix is often made for the example in the text: one more than the balance, exactly the balance, two withdrawals at once.

**19. Close it:** `wio issue close BUG-14 --fixed FULL_COMMIT_HASH`
One pass never means fixed: it takes several tries, on a version not older than the one that failed, and the case in other words. Do this in a clone that holds the commit. It opens again when you link a failure of a later run of your default branch. By hand: `wio issue reopen BUG-14`.
Was it no bug? Mend the check first, then `wio issue close BUG-14 --reason notABug --note "The check missed a deposit beside it."` The other reasons are `wontFix` and `duplicate`.

## Rules

1. Write each thing once. The setup decides what is on.
2. One check judges one promise, and never takes the right answer from the one it judges. It skips what it can't know.
3. Choose inputs by kind, at and around each limit, never for one known bug.
4. Read every failure, not only the first, and look at the answers. If every call was refused, the checks behind them prove nothing.
5. A fault counts only where the log shows it, and only if something was judged after it. After a narrow run, say what was off, and start a wide one too.
6. No two runs are equal, each draws anew. Compare several of one setup, by steps and not by minutes.
7. Write what was seen, not a guessed cause. Claim no more than the run or the script shows, and quote the promise.
8. Never play it against a live service, and put no password or key into the text.
9. Don't rewrite an issue that somebody works on. Link the new run instead.
