from wio import resource


@resource(entity="answer", key="call")
def answers(shop) -> list[dict]:
    """Whether the shop answers at all. The orders can't tell: without an answer there are no rows to judge."""
    return [{"call": "GET /orders", "is_up": shop.is_up()}]
