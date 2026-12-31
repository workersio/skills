from wio import setup

from ..client.client import Wallet


def back(handles, name, part):
    """After a fault the run waits until this answers True, and only then reads and judges."""
    return handles["wallet"].is_up


@setup(fault_targets={"process_killed": ["api"]}, fault_wait=back)
def wallet():
    yield {"wallet": Wallet("http://10.77.0.2:8080")}
