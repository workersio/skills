from wio import resource


@resource(entity="order", key="id")
def orders(shop) -> list[dict]:
    """Every order that the database holds. An error raises: an empty list would say that every order is gone."""
    answer = shop.send("GET", "/orders")
    if answer.status_code != 200:
        raise RuntimeError(f"GET /orders answered {answer.status_code}")
    return answer.body
