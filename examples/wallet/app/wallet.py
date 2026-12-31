"""The wallet that the model tests: accounts with balances, on port 8080. Each move is on the disk before it is answered."""

import json
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

LOG = "/data/moves.jsonl"
balances = {"alice": 0, "bob": 0}
one_at_a_time = threading.Lock()


class Wallet(BaseHTTPRequestHandler):
    def answer(self, status, body):
        self.send_response(status)
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())

    def do_GET(self):
        with one_at_a_time:
            rows = [{"name": name, "balance": balance} for name, balance in balances.items()]
        self.answer(200, rows)

    def do_POST(self):
        asked = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        account, amount = asked["account"], asked["amount"]
        if amount <= 0:
            return self.answer(400, "the amount must be above zero")
        if account not in balances:
            return self.answer(404, "no such account")
        if self.path == "/withdraw":
            amount = -amount
        with one_at_a_time:
            if balances[account] + amount < 0:
                return self.answer(409, "the balance is too low")
            with open(LOG, "a") as log:
                log.write(json.dumps([account, amount]) + "\n")
                log.flush()
                os.fsync(log.fileno())
            balances[account] += amount
        self.answer(200, balances[account])


if os.path.exists(LOG):
    for line in open(LOG):
        account, amount = json.loads(line)
        balances[account] += amount
ThreadingHTTPServer(("0.0.0.0", 8080), Wallet).serve_forever()
