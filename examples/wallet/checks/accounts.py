from wio import Flow, Resource, check, expect, skip_unless


@check(promise="P-AMT-1")
def zero_is_refused(deposit: Flow) -> None:
    """A deposit of zero answers 400."""
    skip_unless(deposit.inputs["amount"] <= 0 and deposit.status is not None, "above zero, or no answer")
    expect(deposit.status == 400, f"answered {deposit.status}")


@check(promise="P-BAL-1")   # its row says: "No balance is below zero."
def never_negative(accounts: Resource) -> None:
    expect(all(a["balance"] >= 0 for a in accounts.now), f"{accounts.now}")
