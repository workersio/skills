---
name: file-a-bug
description: Load when a check failed and you want to file it as an issue, or to say that an issue is fixed or was no bug.
---

# How to file a bug

A bug is a promise that your product broke, where a real user can meet it. A failed check is not a bug yet: the check can be wrong too. The example is made up: failure `F2` of the skill `read-a-run`, where a wallet pays out more than an account holds.

`RUN` stands for the run's id, `BUG-14` for the issue's key. Several projects in your account? Add `-p OWNER/NAME` to each command.

## Before you file

**1. Play it again:** `wio replay RUN F2`
Good: `The check failed in 3 of 3 plays on …`. One play that fails the same check in the same way is enough.
`Could not be played`? Write a small script that does the same calls on a fresh start, and run it three times with new data. It ends with `SHOWN` when the bug is there, and with `HOLDS` when the product answers right.

**2. Is it the product?** `wio replay show RUN F2`
Read each call and each answer. Then ask:
- Did the setup, a stand-in or the check do this? The skill `read-a-run` has the five questions. A mistake in the model comes back in every replay too.
- Do your docs promise it? If the promise is `assumed`, decide first whether you want to promise it.
- Can a real user meet it, however rarely? It is no bug if your own rules forbid the input, or if somebody you trust would have to do wrong.

Let somebody who did not find it answer the same questions, from the run and not from your opinion.

**3. Is it known?** `wio issue list --status all`
There are 50 on a page; `--page 2` shows the next. Compare what happens, not the titles. If the cause is the same, add this run to that issue, and stop here:

```
wio issue link BUG-14 --run RUN --path 17 --check accounts:overdraw_answers_409
```

`--path` is the branch that failed. `F1` and `F2` broke at the same step for one reason: that is one issue, not two.

## File it

**4. Write the title:** what goes wrong, and when, in a user's words.
Good: "A withdrawal larger than the balance is paid out". Not good: "overdraw_answers_409 fails".

**5. Write the text,** in a file `bug.md`:

```
**What we did**, on commit COMMIT, setup `wallet`, no fault:
1. Opened the account alice. It holds 0.
2. Withdrew 1 from alice.

**What came back:** 200, and the balance is -1.

**What should have come:** 409, and the balance stays 0.
The docs say: "409 when the balance is too low" (P-WD-1).

**How often:** 3 of 3 plays. See it: `wio replay RUN F2`
```

`COMMIT` stands in `wio run view RUN`, in the line `Commit:`. If the failure could not be played, write "3 of 3 runs of this script" as the last line, and add the script. Six steps at most. Leave out each call that the failure doesn't need.

**6. Choose how bad it is.** First, what does the user lose?

| Level | What is lost |
|---|---|
| `critical` | Data is lost, wrong, or shown to somebody who may not see it. Or much money is gone for good. |
| `high` | Some money is gone for good, or out of reach. Or the service is down, or refuses its users. |
| `medium` | A small loss, or it is slow. |
| `low` | Nothing: it only looks wrong, or trying again helps. |

Then go one level down if the loss heals by itself or on a retry, and one more if only a forced kill brings it. The example is `critical`: the stored balance is wrong, and a plain call does it.

**7. File it:**

```
wio issue create "A withdrawal larger than the balance is paid out" --severity critical \
  --file bug.md --run RUN --path 17 --check accounts:overdraw_answers_409
```

Good: it prints the key. The same command sent again files nothing more.

## After a fix

**8. Play it on the fix:** `wio replay RUN F2 --branch fix/overdraw`
Good: `The check did not fail in 3 plays on …`. That is a first sign, not a proof. `Could not be played` tells nothing about the fix.

**9. Look around it.** Start a new run on the fix: `wio run start wallet --branch fix/overdraw --limit 15m`
Good: in `wio run view RUN`, your check did not fail and does not stand under `Not judged`. Then try the neighbours, because a fix is often made for the example in the text: one more than the balance, exactly the balance, two withdrawals at once.

**10. Close it:** `wio issue close BUG-14 --fixed FULL_COMMIT_HASH`
Do this in a clone that holds the commit. It opens again when you link a failure of a later run of your default branch. By hand: `wio issue reopen BUG-14`.
Was it no bug? `wio issue close BUG-14 --reason notABug --note "The check missed a deposit beside it."` Mend the check first. The other reasons are `wontFix` and `duplicate`.

## Rules

1. **One cause is one issue,** also when several checks failed. A new cause on an old check is a new issue.
2. **Write what was seen, not a guessed cause.** Claim no more than the run or the script shows.
3. **Quote the promise.** If your docs don't have it, decide first whether you promise it.
4. **Never play it against a live service,** and put no password or key into the text.
5. **Don't rewrite an issue that somebody works on.** Link the new run instead.
6. **One pass never means fixed.** It takes several tries, on a version that is not older than the one that failed, and the case in other words.
