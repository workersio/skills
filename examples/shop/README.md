# From a compose file to a run

`compose.yaml` starts a small shop: an app, PostgreSQL and Redis. The two files in `.workers/` start the same shop in a run.

| Path | What it is |
|---|---|
| `compose.yaml`, `app/`, `docs/api.md` | the product: the shop, and what it promises |
| `.workers/build.toml` | which images the build makes |
| `.workers/services.toml` | the three containers, the disk of the database, and the fault |
| everything else | the model |

[Build and services](https://workers.io/docs/sdk/build-and-services) explains the two files, line by line beside the compose file.
