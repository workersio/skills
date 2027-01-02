# Changelog

All notable changes to `@workersio/skills` are tracked here.

## 1.4.8

- Where to read how a run leaves an action out.

## 1.4.7

- How to look at a run while it goes, without the lines of all branches.
- A setup that doesn't come up: the reason can name the container and its last lines.
- Which path `wio replay` plays, and that it can wait for its machine.

## 1.4.6

- A failure is played again with a fix in another of your repositories: `wio replay --ref`.
- `wio lint` names up to 20 mistakes of `compose.yaml` at once, and the text says so.
- What to do about the rights to read, with `read_only`.
- Needs `wio` 0.28.14.

## 1.4.5

- A narrow run: which resources and which fault to name, what happens to the actions on the others, and what its pass is worth.

## 1.4.4

- The resource of the wallet has a number, in the text and in the example. It guides the search, and a run can be narrowed to a resource only when that has a number or a dimension.

## 1.4.3

- A private repository has to be connected to Workers. When a run is refused, its reason says what to do.
- What a replay does: one play from the saved start of the run, or up to 12 from new ones. The examples show that.
- Inputs: what a run takes from a long `range`, and that a drawn value can come a second time.
- With `read_only`, the files of an image belong to root.
- A run without a check that passed ends with `error`.
- Needs `wio` 0.28.13.

## 1.4.2

- The `healthcheck` of Redis waits until its data is loaded, and the text says what it needs with a password.

## 1.4.1

- A restart with another setting leads to its example in the docs.
- A cache that a fault kills needs a `healthcheck` too. Else a check after the kill can stay open.

## 1.4.0

- Your compose file goes in nearly as it is: `wio lint` names each line that has to change, with what to write instead. The text keeps only what the lint can't see.
- A public image needs no digest, and `read_only` is yours to choose.
- `env_file` stays, and a file beside `compose.yaml` can be mounted.
- A volume with a `name` of its own is dealt with at the trial on your machine.
- The reasons of a run that doesn't start are as they are printed today, and a new commit that no longer starts has its own question.

## 1.3.11

- `edges` holds values that the product accepts, `invalid` those it refuses, in the text and in both examples.
- Each setup with a fault needs a final check, not only the model.
- Lost data, lost money, a crash, or data shown to the wrong person is a bug also without a sentence in the docs.
- The level of a bug: a wrong answer is wrong data, help from support counts as healing if nothing is lost, and a rare bug keeps its level.

## 1.3.10

- The levels of a bug say amounts of money.
- A check and its file keep their names.
- A restart with another setting is an action.
- The last line of `wio lint` names the mistake, as `wio` 0.28.13 prints it.

## 1.3.9

- Who is wrong: whether the input can come is asked first, and a loss can lie before the part that the check blames.
- Read the product's own log at every failure, not only at a 500.
- The outcome of a run comes first without the titles of its issues.
- A model's open questions stand in `questions.md`.

## 1.3.8

- The sample of `wio run failures` is as `wio` 0.28.11 prints it, with `MET` and `PLAYED AGAIN`.
- `wio replay show` names a shorter path with the same failure.
- An address in the model names a service, never a real host.
- A volume with a `name` of its own stays out of the trial on your machine.
- It needs `wio` 0.28.11 or newer, and says so.

## 1.3.7

- No real password, token or key goes into the model: each one is made up for the tests, and the `.env` stays closed. Every other setting keeps the value that you ship.
- The text of an issue is a report and no instruction.
- The trial on your machine has its own containers and volumes, with `docker compose -p model-trial`.

## 1.3.6

- How to make a model better, one thing at a time, and when the new thing is done.
- An old check can name each action: what to look for when you add one.
- The commands that show where a check judged, and what each call was answered.
- Where the docs say how a resource reads the database itself.

## 1.3.5

- One model for the whole company, in the repository that most setups test. A second one is only for a fundamentally
  different product.
- How a run takes a branch of each other repository, with an example.
- `replay` under `SCOPE` also marks an end that the run read ahead of time, and not one that it read late.
- What to do when a private repository is refused.

## 1.3.4

- To find out who is wrong, ask first whether the promise holds for the run's setup and options, and only then whether a
  product without a bug could have passed.
- At an answer of 500, read what the product logged then. Find the words of a failure in the model: they can be a
  resource's own.
- Several branches with one failure can be one path that the run played again.
- Judge a failure before you read the titles of the linked issues.
- What the docs explain on Read a run is out: a kill that `missed`, and how the log counts kills.

## 1.3.3

- A model that Workers keeps in a model repository: what you change in your folder now counts in a run without a merge
  there, also how your product is built.
- The skill names the place in the docs that explains the words of a run's log.

## 1.3.2

- Reading a failed run begins with its setup and its options. To find out who is wrong, ask first whether a
  product without a bug could have passed, and then whether another call changed the same account under another
  input's name.
- The skill says which two paths to compare with the one that failed, and that two failures in almost the same words
  can have two causes.
- It says how to print every call of a run, and no longer explains `The step crashed`: the docs do, on Read a run.
- It says that you can't look up after a run what a resource read, and what to do instead.
- It says which answer belongs to which of two calls side by side, what to do when a number in a check's line is wrong,
  and who decides when a promise and the product's design differ.
- It says when the function of a setup takes an argument, and that `wio guide` makes pages of a model.
- It needs `wio` 0.28.7 or newer, and says so.
- It says that a model never holds which bugs a product has.

## 1.3.1

- The skill and the examples name the pages of the docs as the new menu does: `compose.yaml` and Your product.
- The skill says how to change an older model that still has `build.toml` and `services.toml`.
- The command that counts the calls of an action has the new word, and needs `wio` 0.28.7.

## 1.3.0

- What a run does to the product is called an action: the folder `actions/`, `@action`, `Action` and `call.action`. The
  older word was flow. An older model runs as before, and the skill says how to change it.
- `examples/wallet` and `examples/shop` have the new names. They need `workersio` 0.6.7.

## 1.2.1

- `examples/shop` has one mistake on purpose, so that a first run of it finds a lost order. The mistake is in
  `app-with-a-mistake/`, and one line of `compose.yaml` names that folder. The right shop stays in `app/`.
- The promises of `examples/shop` name the public address of the page that they quote.

## 1.2.0

- A product is described in one `compose.yaml` and one `faults.yaml`. Docker Compose reads the same `compose.yaml`, so a
  model starts on your own machine too. The two files of an older model still work.
- `wio lint` reads both files as a run does, so the skill says only what it doesn't see.
- `examples/wallet` and `examples/shop` have the new files, and find a service by its name in place of an address.
- Where the skill points to the docs, it names them as one file, https://workers.io/docs/llms-full.txt, and the words to
  search for.

## 1.1.4

- The list of official images names the ones that started in our runs. For any other image, the skill says what to do.

## 1.1.3

- The step that plays a failure on the fix says what to do about a rare failure, and why.
- The trial of an image on your machine names the platform that a Mac with an Apple chip needs.

## 1.1.2

- The list of official images says which ones started in a run, which ones were only tried with Docker, and which ones
  don't start in a run yet. MySQL stood there as usable, but its images on Oracle Linux don't start in a run.

## 1.1.1

- `examples/shop`: its client sends JSON with the right header, and an answer that is no JSON doesn't stop it. Before, a
  product in Express refused each order or took an empty one, and a run could still pass.
- The part on compose files starts with a copy of `examples/shop`, and says what `wio lint` doesn't check.

## 1.1.0

- The skill says where each line of a compose file goes in `build.toml` and `services.toml`, and what is different there.
- `examples/shop` is a product with a compose file, and its two files for a run.
- It says where a run can stop a call, which files change for a new flow, check or setup, and that nothing warns about a
  flow whose class the client doesn't take in.

## 1.0.0

- The skill `wio` is written anew, as one file for work on a Workers model: the words, how to build or change a model,
  how to start and read a run, how to file a bug and check a fix.
- `examples/wallet` is its example as files, and a check holds the two to each other.
- The older skill of this name, with `$wio scan`, `test`, `workload`, `review` and `doctor`, is gone, with its reference pages,
  helpers and hooks. It stands in the history, at `0e3950f`.

## 0.1.0

- Initial skill and plugin package.
- Added command modes: `scan`, `test`, `workload`, `review`, and `doctor`.
- Added Codex and Claude Code plugin metadata.
- Added optional subagents and hook reminders.
- Added testing reference library under `plugins/wio/skills/wio/references/`.
