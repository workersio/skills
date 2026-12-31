from wio import setup

from ..client.client import Wallet


def back(handles, name, part):
    """What to ask after a fault: it is over only when `is_up` answers True."""
    return handles["wallet"].is_up


@setup(fault_targets={"process_killed": ["api"]}, fault_wait=back)
def wallet():
    yield {"wallet": Wallet("http://10.77.0.2:8080")}
