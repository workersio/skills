---
name: read-a-run
description: Load when you start a run of a model, read what came back, or play a failure again.
---

# How to run a model and read the run

A run starts your product in one setup, makes calls, breaks things, and judges the checks after each step. It tries many paths. Each path is a branch with a name, such as `#17`. The example is made up: the wallet of the skill `build-a-model`.

`RUN` stands for the run's id. Several projects in your account? Add `-p OWNER/NAME` to each `wio run` and `wio replay`.

## Start a run

**1. Lint the folder:** `wio lint`
Good: `Clean`, and the counts grew by what you added.

**2. Choose the setup:** `ls setups`
Take the smallest one that starts the part you changed. Before a release, take the full one.

**3. Start:** `wio run start wallet --branch main --limit 15m`
`--branch` is the branch of your product. The model is the folder you stand in, committed or not. Does Workers keep your model in a model repository? Then how your product is built (`build.toml` and its scripts, in `.workers`) comes from that repository's main branch.
Good: a line `Model:` with your folder, and the run's id. The build doesn't count against the limit.

**4. Follow:** `wio run log RUN --follow`
Good: calls with answers. Only errors? `wio run cancel RUN`, and mend that first.

## Read it

**5. The outcome:** `wio run view RUN`

| It says | It means |
|---|---|
| `passed` | No check failed on the paths that this run tried. |
| `failed` | At least one check was false on at least one path. |
| `error` | The run did not start, or it broke off. The line `Error:` says why. It tells nothing about your product. |
| `Not judged` | These checks had no case, or could not know. That is not a pass. |

`Totals:` ends with the faults. `0 faults` means that nothing was broken, whatever the setup offers: this run says nothing about faults.

Which model did it use? `wio run model RUN` lists its files, and `wio run model RUN promises.py` prints one. A run from a model folder has none there, so commit the folder before each run.

**6. Why was a check not judged?** `wio run log RUN --all-branches --steps --kind note | grep overdraw_answers_409 | sed 's/.*decided: //' | sort | uniq -c`
Good: each reason with its count, such as `5431 no call of withdraw`. A failed check, as here, has some too. If it never judged: more time, or better inputs.

**7. The failures:** `wio run failures RUN`

```
FAILURE CAN PLAY STEP BRANCH STEPS ISSUE CHECK                          WHAT IT SAID
F1      yes        17 #17      419 -     accounts:never_negative        balances below zero: [{'name': 'alice', 'balance': -1}]
F2      yes        17 #17      537 -     accounts:overdraw_answers_409  asked for 1, held 0, answered 200
F3      yes       123 #125     371 -     accounts:refused_moves_nothing refused, but money moved
```

F1 and F2 broke at the same step: one cause, two checks. One check can also fill several lines, for alice and for bob: compare the calls.

**8. What led to one:** `wio replay show RUN F3`
It plays nothing. It prints the calls, answers and faults before the failure. `$wio_made` says how `domains.py` made an input: `"gap":16,"listed":"alice"` is alice's balance plus 16. Then look at a path that went well from the same point. `wio run branches RUN | grep '#125 '` names the PARENT, #65; `grep '#65 '` finds #124, `ok`: `wio run log RUN --branch 124 --path`.

**9. Who is wrong?** Ask in this order:
1. The setup: did each part start, and stay up?
2. A stand-in for another service: does the real one answer like this?
3. The check: did it know enough? Did another call run beside this one?
4. The promise: do your docs say it?
5. The product.

F2 is the product: Alice had 0, asked for 1, and got it. F3 is the check: a deposit ran beside the refused withdrawal, and the deposit moved the money. That check must skip a call that has another one beside it.

**10. Play it again:** `wio replay RUN F2`

| Answer | Exit code | It means |
|---|---:|---|
| `The check failed in 3 of 3 plays on …` | 3 | It comes back. Step 9 says whose fault it is. |
| `The check did not fail in 3 plays on …` | 0 | It did not show again on this build. |
| `Could not be played …` | 4 | You know nothing new. The next line says why. Play the calls with a script (`file-a-bug`, step 1). |

On another version: `wio replay RUN F2 --branch fix/overdraw`.

Is it the product? Go on with the skill `file-a-bug`.

**11. You mended the model? Start a new run.** A replay takes the model of the failed run, not your folder. Look for two things: the false alarm is gone, and a real failure still shows.

**12. Look closer with a narrow run:**

```
wio run start wallet --branch main --limit 15m --resources accounts --faults process_killed
```

`--faults none` breaks nothing. `--option NAME=VALUE` changes one option of the setup. A wrong name starts no run, and the answer lists the right ones.

## Rules

1. **Read every failure,** not only the first.
2. **Look at the answers.** If every call was refused, the checks behind them prove nothing.
3. **A fault counts only where the log shows it:** `wio run log RUN --all-branches --steps --kind fault`.
4. **A narrow run says nothing about what was off.** Say what was off, and start a wide one too.
5. **No two runs are equal,** each draws anew. Compare several of one setup, by steps and not by minutes.
6. **A pass says only this:** no check failed on these paths, in this setup, with these faults, in this time.
