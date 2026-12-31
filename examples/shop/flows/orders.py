from collections.abc import Callable
from typing import Any

from wio import flow

from ..domains import Item, Number, Quantity


class Orders:
    send: Callable[..., Any]

    @flow
    def place(self, item: Item, quantity: Quantity) -> Any:
        """Order QUANTITY of ITEM."""
        return self.send("POST", "/orders", {"item": item, "quantity": quantity})

    @flow
    def look_up(self, number: Number) -> Any:
        """Read the order NUMBER, through the cache."""
        return self.send("GET", f"/orders/{number}")
