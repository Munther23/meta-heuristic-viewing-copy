from operation import Operation
from neighbourhood import Neighbourhood, GAP

class Constraints:

    @staticmethod
    def respects_recipe_order(operation: Operation, new_start: int, neighbourhood: Neighbourhood) -> bool:
        charge = operation.charge
        recipe_machines = charge.charge_recipe.machines
        current_index = None

        for i, machine_group in enumerate(recipe_machines):
            if operation.machine in machine_group:
                current_index = i
                break

        if current_index is None:
            return True

        charge_ops = [op for op in neighbourhood.operations if op.charge.name == charge.name]

        for other_op in charge_ops:
            if other_op == operation:
                continue

            other_index = None
            for i, machine_group in enumerate(recipe_machines):
                if other_op.machine in machine_group:
                    other_index = i
                    break

            if other_index is None:
                continue

            if other_index < current_index and other_op.start > new_start:
                return False
            if other_index > current_index and other_op.start < new_start:
                return False

        return True

    @staticmethod
    def _machine_overlapping_time(ops: list[Operation]) -> int:
        time_in_conflict = 0
        for i in range(len(ops)):
            for j in range(i + 1, len(ops)):
                a_end = ops[i].start + ops[i].machine.time + GAP
                b_end = ops[j].start + ops[j].machine.time + GAP
                overlap = min(a_end, b_end) - max(ops[i].start, ops[j].start)
                if overlap > 0:
                    time_in_conflict += overlap
        return time_in_conflict

    @staticmethod
    def _charge_overlapping_time(ops: list[Operation]) -> int:
        time_in_conflict = 0
        for i in range(len(ops)):
            for j in range(i + 1, len(ops)):
                a_end = ops[i].start + ops[i].machine.time
                b_end = ops[j].start + ops[j].machine.time
                overlap = min(a_end, b_end) - max(ops[i].start, ops[j].start)
                if overlap > 0:
                    time_in_conflict += overlap
        return time_in_conflict

    @staticmethod
    def _carrier_overlapping_time(occupied_periods) -> int:
        time_in_conflict = 0
        for i in range(len(occupied_periods)):
            for j in range(i + 1, len(occupied_periods)):
                a_start = occupied_periods[i].start()
                a_end = occupied_periods[i].end()
                b_start = occupied_periods[j].start()
                b_end = occupied_periods[j].end()
                overlap = min(a_end, b_end) - max(a_start, b_start)
                if overlap > 0:
                    time_in_conflict += overlap
        return time_in_conflict

    @staticmethod
    def calculate_total_conflict(neighbourhood: Neighbourhood) -> int:
        total_conflict = 0

        ops_by_machine = {}
        for op in neighbourhood.operations:
            ops_by_machine.setdefault(op.machine.name, []).append(op)

        ops_by_charge = {}
        for op in neighbourhood.operations:
            ops_by_charge.setdefault(op.charge.name, []).append(op)

        for ops in ops_by_machine.values():
            total_conflict += Constraints._machine_overlapping_time(ops)

        for ops in ops_by_charge.values():
            total_conflict += Constraints._charge_overlapping_time(ops)

        for carrier in neighbourhood.carriers:
            total_conflict += Constraints._carrier_overlapping_time(carrier.occupied)

        return total_conflict

    @staticmethod
    def calculate_total_gap_time(neighbourhood: Neighbourhood) -> int:
        total_gap_time = 0

        ops_by_machine = {}
        for op in neighbourhood.operations:
            ops_by_machine.setdefault(op.machine.name, []).append(op)

        for machine_ops in ops_by_machine.values():
            sorted_ops = sorted(machine_ops, key=lambda op: op.start)
            for i in range(len(sorted_ops) - 1):
                current_end = sorted_ops[i].start + sorted_ops[i].machine.time
                next_start = sorted_ops[i + 1].start
                gap = next_start - current_end
                if gap > 0:
                    total_gap_time += gap

        return total_gap_time

    @staticmethod
    def calculate_objective(neighbourhood: Neighbourhood, move=None, gap_discount: float = 0.1, step_discount : float = 0.1 ) -> float:
        conflict = Constraints.calculate_total_conflict(neighbourhood)
        gap = Constraints.calculate_total_gap_time(neighbourhood)
        step_size = abs(move.new_start - move.old_start) if move else 1
        return conflict - gap_discount * gap - step_discount * step_size

    @staticmethod
    def calculate_local_conflict_time(op: Operation, new_start: int, current: Neighbourhood) -> float:
        local_conflict = 0.0
        new_end = new_start + op.machine.time + GAP

        for other_op in current.operations:
            if other_op == op:
                continue

            if other_op.machine == op.machine:
                other_start = other_op.start
                other_end = other_op.end() + GAP

                overlap_start = max(new_start, other_start)
                overlap_end = min(new_end, other_end)

                if overlap_start < overlap_end:
                    local_conflict += overlap_end - overlap_start

            if other_op.charge == op.charge:
                other_start = other_op.start
                other_end = other_op.end() + GAP

                overlap_start = max(new_start, other_start)
                overlap_end = min(new_end, other_end)

                if overlap_start < overlap_end:
                    local_conflict += overlap_end - overlap_start

        return local_conflict

    @staticmethod
    def is_valid(operation: Operation, new_start: int, neighbourhood: Neighbourhood) -> bool:
        return all([
            Constraints.respects_recipe_order(operation, new_start, neighbourhood),
            Constraints.respects_deadline(operation, new_start),
        ])

    @classmethod
    def respects_deadline(cls, operation, new_start):
        if operation.charge.deadline >= new_start + operation.machine.time:
            return True
        return False