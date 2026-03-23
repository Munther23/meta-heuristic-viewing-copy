from constraints import Constraints
from move import Move, MoveType
from neighbourhood import Neighbourhood


class NeighbourhoodStrategy:
    def generate_moves(self, current: Neighbourhood) -> list[Move]:
        pass


class Switches(NeighbourhoodStrategy):
    def __init__(self, max_step: int):
        self.max_step = max_step


    def generate_moves(self, current: Neighbourhood) -> list[Move]:
        moves = []
        conflicting_ops = current.get_conflicting_operations()

        for op in conflicting_ops:
            best_backward_move = None
            best_forward_move = None
            best_backward_conflict = float('inf')
            best_forward_conflict = float('inf')

            for delta in range(-self.max_step, self.max_step + 1):
                if delta == 0:
                    continue
                new_start = op.start + delta

                if new_start < 0:
                    continue

                if Constraints.is_valid(op, new_start, current):
                    local_conflict = Constraints.calculate_local_conflict_time(op, new_start, current)

                    move = Move(
                        move_type=MoveType.A,
                        operation=op,
                        from_machine=op.machine,
                        to_machine=op.machine,
                        new_start=new_start,
                        old_start=op.start
                    )

                    if delta < 0:
                        if local_conflict < best_backward_conflict:
                            best_backward_conflict = local_conflict
                            best_backward_move = move
                    else:
                        if local_conflict < best_forward_conflict:
                            best_forward_conflict = local_conflict
                            best_forward_move = move

            if best_backward_move:
                moves.append(best_backward_move)
            if best_forward_move:
                moves.append(best_forward_move)

        return moves

class Swaps(NeighbourhoodStrategy):

    def generate_moves(self, current: Neighbourhood) -> list[Move]:
        moves = []
        conflicting_ops = list(current.get_conflicting_operations_on_machine())

        for i, op_a in enumerate(conflicting_ops):
            for op_b in conflicting_ops[i + 1:]:
                if op_a.machine.name != op_b.machine.name:
                    continue
                a_start = op_a.start
                b_start = op_b.start
                if Constraints.is_valid(op_a, b_start, current) and Constraints.is_valid(op_b, a_start, current):
                    move_b = Move(
                        move_type=MoveType.B,
                        operation=op_b,
                        from_machine=op_b.machine,
                        to_machine=op_b.machine,
                        new_start=a_start,
                        old_start=b_start
                    )
                    move_a = Move(
                        move_type=MoveType.B,
                        secondary_move = move_b,
                        operation=op_a,
                        from_machine=op_a.machine,
                        to_machine=op_a.machine,
                        new_start=b_start,
                        old_start=a_start
                    )
                    moves.append(move_a)



        return moves
