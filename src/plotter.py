import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
plt.ion()


class SchedulePlotter:
    def __init__(self):
        self.color_palette = [
            "#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd",
            "#8c564b", "#e377c2", "#7f7f7f", "#bcbd22", "#17becf",
            "#aec7e8", "#ffbb78", "#98df8a", "#ff9896", "#c5b0d5",
            "#c49c94", "#f7b6d3", "#c7c7c7", "#dbdb8d", "#9edae5"
        ]

        # Dynamic mappings - will be set in plot_schedule
        self.machine_y = {}
        self.carrier_y = {}
        self.colors = {}

        self.fig, self.ax = plt.subplots(figsize=(12, 8))

    def plot_schedule(self, neighbourhood, iteration=0, save=True, custom_title=None):
        self.ax.cla()

        operations = neighbourhood.operations

        self._build_dynamic_mappings(neighbourhood)

        min_start = min(op.start for op in operations)
        max_end = max(op.start + op.machine.time for op in operations)

        for op in operations:
            start = op.start
            duration = op.machine.time
            y = self.machine_y[op.machine.name]

            self.ax.barh(
                y=y,
                width=duration,
                left=start,
                height=0.35,
                color=self.colors[op.charge.name],
                edgecolor="black"
            )

            self.ax.text(
                start + duration / 2,
                y,
                op.charge.name,
                ha="center",
                va="center",
                fontsize=9,
                color="white"
            )

        for carrier in neighbourhood.carriers:
            for occupied in carrier.occupied:
                start = occupied.start()
                end = occupied.end()
                duration = end - start
                y = self.carrier_y[carrier.name]

                self.ax.barh(
                    y=y,
                    width=duration,
                    left=start,
                    height=0.35,
                    color="gray",
                    edgecolor="black",
                    alpha=0.7
                )

                self.ax.text(
                    start + duration / 2,
                    y,
                    f"{occupied.load_op.charge.name}",
                    ha="center",
                    va="center",
                    fontsize=8,
                    color="black"
                )

        all_y_values = list(self.machine_y.values()) + list(self.carrier_y.values())
        all_labels = list(self.machine_y.keys()) + list(self.carrier_y.keys())
        self.ax.set_yticks(all_y_values)
        self.ax.set_yticklabels(all_labels)
        self.ax.set_xlim(min_start - 2, max_end + 2)
        self.ax.set_xlabel("Tid")

        title = custom_title if custom_title else f"Gantt-schema – iteration {iteration}"
        self.ax.set_title(title)
        self.ax.grid(True)

        self.fig.tight_layout()


        if iteration == 0:
            save = True

        if save:
            self.fig.savefig(f"schedule_{custom_title}.png")
        else:
            self.fig.canvas.draw()
            plt.pause(0.1)

    def plot_initial(self, neighbourhood):
        self.plot_schedule(neighbourhood, 0, save=True, custom_title="Initial State")

    def plot_iteration(self, neighbourhood, iteration, objective, improved=False):

        title_suffix = " (IMPROVED)" if improved else ""
        title = f"Iteration {iteration} - Objective: {objective}{title_suffix}"
        self.plot_schedule(neighbourhood, iteration, save=False, custom_title=title)

    def _build_dynamic_mappings(self, neighbourhood):
        """Build dynamic y-position and color mappings based on neighbourhood data"""
        # Get unique machines and carriers
        machines = sorted(set(op.machine.name for op in neighbourhood.operations))
        carriers = sorted(set(carrier.name for carrier in neighbourhood.carriers))
        charges = sorted(set(op.charge.name for op in neighbourhood.operations))

        current_y = len(machines) + len(carriers) - 1
        self.machine_y = {}
        for machine in machines:
            self.machine_y[machine] = current_y
            current_y -= 1

        self.carrier_y = {}
        for carrier in carriers:
            self.carrier_y[carrier] = current_y
            current_y -= 1

        self.colors = {}
        for i, charge in enumerate(charges):
            self.colors[charge] = self.color_palette[i % len(self.color_palette)]