"""The shop of ../app with one mistake on purpose, for a first run to find. It is in do_POST."""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import psycopg
import redis

cache = redis.from_url(os.environ["REDIS_URL"], socket_timeout=5)


def database() -> psycopg.Connection:
    return psycopg.connect(os.environ["DATABASE_URL"], connect_timeout=5)


class Shop(BaseHTTPRequestHandler):
    def answer(self, status, body):
        self.send_response(status)
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())

    def do_GET(self):
        if self.path == "/orders":
            with database() as db:
                rows = db.execute("SELECT id, item, quantity FROM orders ORDER BY id").fetchall()
            return self.answer(200, [dict(zip(("id", "item", "quantity"), row)) for row in rows])
        # An order never changes, so the cache is never out of date.
        if (kept := cache.get(self.path)) is not None:
            return self.answer(200, json.loads(kept))
        with database() as db:
            number = int(self.path.removeprefix("/orders/"))
            row = db.execute("SELECT id, item, quantity FROM orders WHERE id = %s", [number]).fetchone()
        if row is None:
            return self.answer(404, "no such order")
        order = dict(zip(("id", "item", "quantity"), row))
        cache.set(self.path, json.dumps(order))
        self.answer(200, order)

    def do_POST(self):
        asked = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if asked["quantity"] < 1:
            return self.answer(400, "the quantity must be at least one")
        with database() as db:
            row = db.execute(
                "INSERT INTO orders (item, quantity) VALUES (%s, %s) RETURNING id", [asked["item"], asked["quantity"]]
            ).fetchone()
            # The mistake. The end of this block stores the order, and the answer goes out before that. If the database
            # crashes in between, the shop has confirmed an order that is gone.
            self.answer(201, {"id": row[0]})


with database() as db:
    db.execute("CREATE TABLE IF NOT EXISTS orders (id bigserial PRIMARY KEY, item text NOT NULL, quantity int NOT NULL)")
ThreadingHTTPServer(("0.0.0.0", 8000), Shop).serve_forever()
