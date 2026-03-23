from charge_recipe import ChargeRecipe


class Charge:
    def __init__(self, name, charge_recipe : ChargeRecipe, deadline : int):
        self.name = name
        self.charge_recipe = charge_recipe
        self.deadline = deadline

