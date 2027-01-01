import http.client
import json
from types import SimpleNamespace

from ..actions.orders import Orders


def as_json(text: bytes) -> object:
    """None for an answer that is no JSON, such as an error page in HTML: its status still counts."""
    try:
        return json.loads(text)
    except ValueError:
        return None


class Shop(Orders):
    def __init__(self, host: str, port: int) -> None:
        self.host, self.port = host, port

    def send(self, method: str, path: str, body: object = None) -> SimpleNamespace:
        connection = http.client.HTTPConnection(self.host, self.port, timeout=30)
        try:
            sent = None if body is None else json.dumps(body)
            connection.request(method, path, sent, {"Content-Type": "application/json"})
            answer = connection.getresponse()
            return SimpleNamespace(status_code=answer.status, body=as_json(answer.read()))
        finally:
            connection.close()

    def is_up(self) -> bool:
        try:
            return self.send("GET", "/orders").status_code == 200
        except (OSError, http.client.HTTPException):
            return False
