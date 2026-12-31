import requests
from wio import flow

from ..domains import Account, Amount, Withdrawal


class Accounts:
    @flow
    def deposit(self, account: Account, amount: Amount) -> requests.Response:
        """Put AMOUNT into ACCOUNT."""
        return self.post("/deposit", json={"account": account, "amount": amount})

    @flow
    def withdraw(self, account: Account, amount: Withdrawal) -> requests.Response:
        """Take AMOUNT out of ACCOUNT."""
        return self.post("/withdraw", json={"account": account, "amount": amount})
