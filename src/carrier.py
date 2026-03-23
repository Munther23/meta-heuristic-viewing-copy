from occupied import Occupied
from operation import Operation



class Carrier:
    def __init__(self, name: str):
        self.name = name
        self.occupied: list[Occupied] = []

    def add_occupied(self, load_op: 'Operation', unload_op: 'Operation') -> 'Carrier':
        self.occupied.append(Occupied(load_op, unload_op))
        return self