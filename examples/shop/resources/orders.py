from wio import resource


@resource(entity="order", key="id")
def orders(shop) -> list[dict]:
    """Every order that the database holds."""
    return shop.send("GET", "/orders").body
