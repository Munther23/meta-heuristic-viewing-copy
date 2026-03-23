from carrier import Carrier
from operation import Operation

GAP = 1

class Neighbourhood:
    def __init__(self, operations: list[Operation], carriers: list[Carrier]):
        self.operations = operations
        self.carriers = carriers

    def get_machine_conflicts(self) -> set:
        conflicting_ops = set()
        ops_by_machine = {}

        for op in self.operations:
            ops_by_machine.setdefault(op.machine.name, []).append(op)

        for machine_ops in ops_by_machine.values():
            for i, op_a in enumerate(machine_ops):
                for op_b in machine_ops[i + 1:]:
                    a_end = op_a.start + op_a.machine.time + GAP
                    b_end = op_b.start + op_b.machine.time + GAP
                    if op_a.start < b_end and op_b.start < a_end:
                        conflicting_ops.add(op_a)
                        conflicting_ops.add(op_b)

        return conflicting_ops

    def get_charge_conflicts(self) -> set:
        conflicting_ops = set()
        ops_by_charge = {}

        for op in self.operations:
            ops_by_charge.setdefault(op.charge.name, []).append(op)

        for charge_ops in ops_by_charge.values():
            for i, op_a in enumerate(charge_ops):
                for op_b in charge_ops[i + 1:]:
                    a_end = op_a.start + op_a.machine.time
                    b_end = op_b.start + op_b.machine.time
                    if op_a.start < b_end and op_b.start < a_end:
                        conflicting_ops.add(op_a)
                        conflicting_ops.add(op_b)

        return conflicting_ops


    def get_carrier_conflicts(self) -> set:
        conflicting_ops = set()
        all_occupied = []
        for carrier in self.carriers:
            all_occupied.clear()
            all_occupied.extend(carrier.occupied)

            for i, occupied_a in enumerate(all_occupied):
                for occupied_b in all_occupied[i + 1:]:

                    a_start, a_end = occupied_a.start(), occupied_a.end()
                    b_start, b_end = occupied_b.start(), occupied_b.end()

                    if a_start < b_end and b_start < a_end:
                        if a_start <= b_start:
                            if occupied_a.unload_op:
                                conflicting_ops.add(occupied_a.unload_op)
                            if occupied_b.load_op:
                                conflicting_ops.add(occupied_b.load_op)
                        else:
                            if occupied_b.unload_op:
                                conflicting_ops.add(occupied_b.unload_op)
                            if occupied_a.load_op:
                                conflicting_ops.add(occupied_a.load_op)

        return conflicting_ops

    def _operation_overlaps_with_period(self, operation, period_start: int, period_end: int) -> bool:
        if not operation:
            return False
        op_start = operation.start
        op_end = operation.start + operation.machine.time
        return op_start < period_end and period_start < op_end

    def get_conflicting_operations(self) -> set:
        machine_conflicts = self.get_machine_conflicts()
        charge_conflicts = self.get_charge_conflicts()
        carrier_conflicts = self.get_carrier_conflicts()

        return machine_conflicts | charge_conflicts | carrier_conflicts

    def get_conflicting_operations_on_machine(self) -> set:
        return  self.get_machine_conflicts()
