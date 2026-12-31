import http.client
import json
from types import SimpleNamespace

from ..flows.orders import Orders


class Shop(Orders):
    def __init__(self, host: str, port: int) -> None:
        self.host, self.port = host, port

    def send(self, method: str, path: str, body: object = None) -> SimpleNamespace:
        connection = http.client.HTTPConnection(self.host, self.port, timeout=30)
        try:
            connection.request(method, path, body=json.dumps(body))
            answer = connection.getresponse()
            return SimpleNamespace(status_code=answer.status, body=json.loads(answer.read()))
        finally:
            connection.close()

    def is_up(self) -> bool:
        try:
            return self.send("GET", "/orders").status_code == 200
        except (OSError, http.client.HTTPException):
            return False
