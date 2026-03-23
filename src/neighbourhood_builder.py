from move import Move
from neighbourhood import Neighbourhood
from neighbourhood_strategy import NeighbourhoodStrategy

class NeighbourhoodBuilder:
    def __init__(self, strategies: list[NeighbourhoodStrategy]):
        self.strategies = strategies

    def build_neighbours(self, current: Neighbourhood) -> list[Move]:
        candidate_moves = []
        for strategy in self.strategies:
            moves = strategy.generate_moves(current)
            candidate_moves.extend(moves)
        return candidate_moves