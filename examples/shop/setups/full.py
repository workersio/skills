from wio import setup

from ..client.client import Shop


@setup(fault_targets={"process_killed": ["db"]})
def full():
    yield {"shop": Shop("10.77.0.4", 8000)}
