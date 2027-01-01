# From a compose file to a run

A small shop: an app, PostgreSQL and Redis. Docker Compose and Workers IO both start it from `compose.yaml`.

| Path | What it is |
|---|---|
| `compose.yaml` | the three containers, and how the app is built |
| `faults.yaml` | the fault: it kills the database and starts it again |
| `compose.override.yaml` | the port of the app on your own machine; a run doesn't read it |
| `app/`, `docs/api.md` | the product: the shop, and what it promises |
| everything else | the model |

[Start your product in a run](https://workers.io/docs/sdk/start-your-product) shows how to put your own product in its place.
