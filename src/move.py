from dataclasses import dataclass
from enum import Enum

from machine import Machine
from operation import Operation

class MoveType(Enum):
    A = "Switch"
    B = "Swap"

@dataclass
class Move:
    move_type: MoveType
    operation: Operation
    from_machine: Machine
    to_machine: Machine
    new_start: int
    old_start: int
    secondary_move: 'Move' = None

    def apply(self, neighbourhood):
        self.old_start = self.operation.start

        for op in neighbourhood.operations:
            if op.charge.name == self.operation.charge.name and op.machine.name == self.operation.machine.name:
                op.start = self.new_start
                break

        if self.secondary_move:
            self.secondary_move.apply(neighbourhood)

    def undo(self, neighbourhood):
        if self.secondary_move:
            self.secondary_move.undo(neighbourhood)

        for op in neighbourhood.operations:
            if op.charge.name == self.operation.charge.name and op.machine.name == self.operation.machine.name:
                op.start = self.old_start
                break
