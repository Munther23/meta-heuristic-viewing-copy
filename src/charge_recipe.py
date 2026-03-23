from machine import Machine


class ChargeRecipe:
    def __init__(self, name : str, machines : list[list[Machine]]):
        self.name = name
        self.machines = machines