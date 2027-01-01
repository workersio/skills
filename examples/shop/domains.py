from typing import Annotated

from wio import domain

from .resources.orders import orders

Item = Annotated[str, domain("item", doc="what the shop sells", legal=["tea", "cup"])]
Quantity = Annotated[int, domain("quantity", doc="how many", legal=[3], edges=[1], invalid=[0])]
Number = Annotated[int, domain("number", ref=orders, take="id")]
