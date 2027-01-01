import requests

from ..actions.accounts import Accounts


class Wallet(requests.Session, Accounts):
    def __init__(self, url):
        super().__init__()
        self.url = url

    def request(self, method, path, **options):
        return super().request(method, self.url + path, timeout=30, **options)

    def is_up(self):
        try:
            return self.get("/accounts").ok
        except requests.ConnectionError:
            return False
