from test_data import TestData
from tabu_search import tabu_search
from plotter import SchedulePlotter
from neighbourhood_strategy import Switches
import matplotlib.pyplot as plt


def main():
    neighbourhood, industry = TestData.testdata_one_with_carrier()
    plotter = SchedulePlotter()

    neighbourhood_strategies = [
        Switches(max_step=5)
    ]

    best_neighbourhood = tabu_search(
        initial_neighbourhood=neighbourhood,
        tabu_tenure=7,
        max_iterations=200,
        plotter=plotter,
        gap_discount=0.0001,
        step_discount=0.00001,
        neighbourhood_strategies=neighbourhood_strategies,
    )

    print("\nOptimization completed!")
    plotter.plot_schedule(neighbourhood=best_neighbourhood)
    plt.show(block=True)

if __name__ == "__main__":
    main()

