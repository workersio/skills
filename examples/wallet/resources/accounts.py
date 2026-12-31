from wio import resource


@resource(entity="account", key="name")
def accounts(wallet) -> list[dict]:
    """Every account, with its balance."""
    answer = wallet.get("/accounts")
    answer.raise_for_status()
    return answer.json()
