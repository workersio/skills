from wio import resource


@resource(entity="account", key="name")
def accounts(wallet) -> list[dict]:
    """Every account, with its balance."""
    answer = wallet.get("/accounts")
    answer.raise_for_status()
    return answer.json()


@accounts.number("balance", unit="cents", bands=[0])
def balance(account) -> int:
    """What the account holds. A new size of it is a new state, and so is below 0; the search also pushes it up."""
    return account["balance"]
