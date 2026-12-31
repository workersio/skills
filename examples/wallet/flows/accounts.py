import requests
from wio import flow

from ..domains import Account, Amount


class Accounts:
    @flow
    def deposit(self, account: Account, amount: Amount) -> requests.Response:
        """Put AMOUNT into ACCOUNT."""
        return self.post("/deposit", json={"account": account, "amount": amount})
