from typing import Annotated

from wio import domain

from .resources.orders import orders

Item = Annotated[str, domain("item", doc="what the shop sells", legal=["tea", "cup"])]
Quantity = Annotated[int, domain("quantity", doc="how many", legal=[1, 3], edges=[0])]
Number = Annotated[int, domain("number", ref=orders, take="id")]
