# From a compose file to a run

A small shop: an app, PostgreSQL and Redis. Docker Compose and Workers IO both start it from `compose.yaml`.

| Path | What it is |
|---|---|
| `compose.yaml` | the three containers, and how the app is built |
| `faults.yaml` | the fault: it kills the database and starts it again |
| `compose.override.yaml` | the port of the app on your own machine; a run doesn't read it |
| `app/`, `docs/api.md` | the product: the shop, and what it promises |
| `app-with-a-mistake/` | the same shop with one mistake on purpose: it confirms an order before the order is stored |
| everything else | the model |

`compose.yaml` names the shop with the mistake, so that a first run finds a lost order. For the right shop, write
`examples/shop/app` there. Then the same run finds nothing.

[Start your product in a run](https://workers.io/docs/sdk/start-your-product) shows how to put your own product in its place.
