from charge import Charge
from machine import Machine


class Industry:
    def __init__(self, machines : list[list[Machine]], charges : list[Charge]):
        self.machines = machines
        self.charges = charges