from typing import Annotated

from wio import domain

from .resources.accounts import accounts

Amount = Annotated[int, domain("amount", doc="cents", legal=[50, 500], edges=[1], invalid=[0])]
Account = Annotated[str, domain("account", ref=accounts, take="key", invalid=["nobody"])]

# A withdrawal is drawn around the balance of an account: at it, below it, and above it.
Balance = Annotated[int, domain("balance", ref=accounts, take="balance")]
Gap = Annotated[int, domain("gap", doc="cents above the balance", legal=[-50, -1, 0, 1, 50])]
Withdrawal = Annotated[int, domain("withdrawal", of=[Balance, Gap], make=lambda balance, gap: balance + gap)]
