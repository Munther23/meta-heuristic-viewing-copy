"""
Based on the psuedocode by Kefalas et al. doi/10.1145/3319619.3326817
"""
import random
from copy import deepcopy
from constraints import Constraints
from move import MoveType
from neighbourhood import Neighbourhood
from neighbourhood_builder import NeighbourhoodBuilder
from neighbourhood_strategy import NeighbourhoodStrategy


def tabu_search(
    initial_neighbourhood: Neighbourhood,
    tabu_tenure: int = 10,
    max_iterations: int = 100,
    plotter=None,
    gap_discount: float = 0.1,
    step_discount: float = 0.1,
    neighbourhood_strategies: list[NeighbourhoodStrategy] = None,
):
    builder = NeighbourhoodBuilder(neighbourhood_strategies)
    best_neighbourhood = initial_neighbourhood
    current_neighbourhood = deepcopy(initial_neighbourhood)
    tabu_list = []

    best_objective = Constraints.calculate_objective(best_neighbourhood, gap_discount=gap_discount, step_discount=step_discount)
    for iteration in range(max_iterations):
        if best_objective <= 0:
            break

        if plotter:
            plotter.plot_initial(current_neighbourhood)

        candidate_moves = builder.build_neighbours(current_neighbourhood)
        if not candidate_moves:
            print("No valid moves")
            break

        valid_moves = []
        for move in candidate_moves:
            is_tabu = any(
                tabu_move.operation.charge.name == move.operation.charge.name and
                tabu_move.operation.machine.name == move.operation.machine.name and
                tabu_move.new_start == move.new_start
                for tabu_move in tabu_list
            )

            if not is_tabu:
                valid_moves.append(move)
            else:
                move.apply(current_neighbourhood)
                temp_objective = Constraints.calculate_objective(current_neighbourhood, gap_discount=gap_discount, step_discount=step_discount)
                move.undo(current_neighbourhood)

                if temp_objective < best_objective:
                    valid_moves.append(move)

        if not valid_moves:
            print("All moves are tabu")
            break

        best_move_list = []
        best_move_objective = float("inf")

        for move in valid_moves:
            move.apply(current_neighbourhood)
            objective_value = Constraints.calculate_objective(current_neighbourhood, move, gap_discount=gap_discount, step_discount=step_discount)
            move.undo(current_neighbourhood)

            if objective_value < best_move_objective:
                best_move_list.clear()
                best_move_objective = objective_value
                best_move_list.append(move)
            elif objective_value == best_move_objective:
                best_move_list.append(move)


        if best_move_list is None:
            break

        #best_move = random.choice(best_move_list)
        best_move = best_move_list[-1]
        tabu_list.append(best_move)
        if len(tabu_list) > tabu_tenure:
            tabu_list.pop(0)

        best_move.apply(current_neighbourhood)
        current_objective = Constraints.calculate_objective(current_neighbourhood, gap_discount=gap_discount, step_discount=step_discount)
        improved = False
        if current_objective < best_objective:
            best_neighbourhood = deepcopy(current_neighbourhood)
            best_objective = current_objective
            improved = True
            print(f"Iteration {iteration + 1}: New best objective = {best_objective} Move type = {best_move.move_type}" )

        if plotter:
            plotter.plot_iteration(current_neighbourhood, iteration + 1, current_objective, improved)

    return best_neighbourhood






