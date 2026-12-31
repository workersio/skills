from wio import setup

from ..client.client import Wallet


def back(handles, name, part):
    """After a fault NAME is over only when this answers True: the product serves again."""
    return handles["wallet"].is_up


@setup(fault_targets={"process_killed": ["api"]}, fault_wait=back)
def wallet():
    yield {"wallet": Wallet("http://10.77.0.2:8080")}
