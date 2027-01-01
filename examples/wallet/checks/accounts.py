from wio import Action, History, Resource, check, expect, skip_unless


@check(promise="P-AMT-1")
def zero_is_refused(deposit: Action) -> None:
    """A deposit of zero answers 400."""
    skip_unless(deposit.inputs["amount"] <= 0 and deposit.status is not None, "above zero, or no answer")
    expect(deposit.status == 400, f"answered {deposit.status}")


@check(promise="P-BAL-1")   # its row says: "No balance is below zero."
def never_negative(accounts: Resource) -> None:
    expect(all(a["balance"] >= 0 for a in accounts.now), f"{accounts.now}")


def _alone(call: Action, history: History) -> bool:
    """No other call ran since the read before CALL, so `before` is what CALL met."""
    others = [c for c in history if c.n != call.n and (c.t1 is None or c.t1 > call.before_began)]
    sending = [s for s in history.sending if s["n"] != call.n]
    return not (others or sending or call.together)


@check(promise="P-WD-1")
def overdraw_answers_409(withdraw: Action, accounts: Resource, history: History) -> None:
    """A withdrawal of more than the account holds answers 409."""
    held = {a["name"]: a["balance"] for a in accounts.before}.get(withdraw.inputs["account"])
    amount = withdraw.inputs["amount"]
    skip_unless(withdraw.status is not None and held is not None, "no answer, or no such account")
    skip_unless(amount > held, "the balance covers it")
    skip_unless(_alone(withdraw, history), "another call beside it")
    expect(withdraw.status == 409, f"asked for {amount}, held {held}, answered {withdraw.status}")


@check(promise="P-KEPT-1", at="end")
def answered_moves_are_kept(accounts: Resource, history: History) -> None:
    """At the end each balance is the sum of the moves that were answered with 200."""
    sign = {"deposit": 1, "withdraw": -1}
    for account in accounts.now:
        moves = [c for c in history if c.inputs["account"] == account["name"]]
        if all(c.status is not None for c in moves):          # without an answer it may be in or not
            kept = sum(sign[c.action] * c.inputs["amount"] for c in moves if c.status == 200)
            expect(account["balance"] == kept, f"{account}, and the answered moves make {kept}")
