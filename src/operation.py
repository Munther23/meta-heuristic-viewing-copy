from charge import Charge
from machine import Machine


class Operation:
    def __init__(self, charge : Charge, machine : Machine, start : int):
        self.charge = charge
        self.machine = machine
        self.start = start

    def end(self) -> int:
        return self.start + self.machine.time


    def _get_previous_operation_in_recipe(self, all_operations: list['Operation']) -> 'Operation':
        recipe_machines = self.charge.charge_recipe.machines
        current_index = None

        for i, machine_group in enumerate(recipe_machines):
            if self.machine in machine_group:
                current_index = i
                break

        if current_index is None or current_index == 0:
            return None

        # Get previous machine group
        previous_machine_group = recipe_machines[current_index - 1]
        for op in all_operations:
            if op.charge == self.charge and op.machine in previous_machine_group:
                return op
        return None

    def _get_next_operation_in_recipe(self, all_operations: list['Operation']) -> 'Operation':
        recipe_machines = self.charge.charge_recipe.machines
        current_index = None

        for i, machine_group in enumerate(recipe_machines):
            if self.machine in machine_group:
                current_index = i
                break

        if current_index is None or current_index >= len(recipe_machines) - 1:
            return None

        next_machine_group = recipe_machines[current_index + 1]
        for op in all_operations:
            if op.charge == self.charge and op.machine in next_machine_group:
                return op
        return None