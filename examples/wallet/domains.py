from typing import Annotated

from wio import domain

from .resources.accounts import accounts

Amount = Annotated[int, domain("amount", doc="cents", legal=[1, 50, 500], edges=[0])]
Account = Annotated[str, domain("account", ref=accounts, take="key", invalid=["nobody"])]
