from wio import resource


@resource(entity="account", key="name")
def accounts(wallet) -> list[dict]:
    """Every account, with its balance."""
    answer = wallet.get("/accounts")
    answer.raise_for_status()
    return answer.json()


@accounts.number("balance", unit="cents", bands=[0])
def balance(account) -> int:
    """What the account holds: the search goes toward new lows and highs, and toward 0."""
    return account["balance"]
