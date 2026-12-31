from wio import setup

from ..client.client import Wallet


@setup(fault_targets={"process_killed": ["api"]})
def wallet():
    yield {"wallet": Wallet("http://10.77.0.2:8080")}
