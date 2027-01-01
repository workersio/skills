import requests
from wio import action

from ..domains import Account, Amount, Withdrawal


class Accounts:
    @action
    def deposit(self, account: Account, amount: Amount) -> requests.Response:
        """Put AMOUNT into ACCOUNT."""
        return self.post("/deposit", json={"account": account, "amount": amount})

    @action
    def withdraw(self, account: Account, amount: Withdrawal) -> requests.Response:
        """Take AMOUNT out of ACCOUNT."""
        return self.post("/withdraw", json={"account": account, "amount": amount})
