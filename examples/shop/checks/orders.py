from wio import Action, History, Resource, check, expect, skip_unless


@check(promise="P-QTY-1")
def nothing_is_ordered_for_zero(place: Action) -> None:
    """An order for zero answers 400."""
    skip_unless(place.inputs["quantity"] < 1 and place.status is not None, "one or more, or no answer")
    expect(place.status == 400, f"answered {place.status}")


@check(promise="P-READ-1")
def an_order_is_found(look_up: Action) -> None:
    """An order that the database held before the call does not answer 404."""
    skip_unless(look_up.status is not None, "no answer")
    expect(look_up.status != 404, f"order {look_up.inputs['number']} answered 404")


@check(promise="P-BACK-1", at="end")
def the_shop_is_back(answers: Resource) -> None:
    """At the end the shop answers. If it doesn't, no other check can say what is lost."""
    expect(answers.now[0]["is_up"], "the shop does not answer")


@check(promise="P-KEPT-1", at="end")
def confirmed_orders_are_kept(orders: Resource, place: History) -> None:
    """At the end the database holds each order that was answered with 201."""
    held = {order["id"] for order in orders.now}
    for call in place:
        if call.status == 201:
            number = call.answer.body["id"]
            expect(number in held, f"order {number} was confirmed and is gone")
