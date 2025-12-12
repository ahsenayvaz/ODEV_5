"""
Support module to implement a basline TSP optimization infrastrutur for the 4th practical
assignment of Intelligente Systeme
"""

import numpy as np
import networkx as nx
from jupyterplot import ProgressPlot


class BaseTSPOpt:
    """
    Abstract Baseclass for Traveling Salesman Problem Optimizers
    """
    def __init__(self, distances):
        self.distances = distances

    def render(self):
        """
        Render the TSP as a graph
        """
        graph = nx.Graph()

        for i, _ in enumerate(self.distances):
            graph.add_node(i)

        for i, _ in enumerate(self.distances):
            for j, _ in enumerate(self.distances):
                if i != j:
                    weight = self.distances[i][j]
                    graph.add_edge(i, j, weight=weight)

        pos = nx.circular_layout(graph)
        edge_labels = {(i, j): self.distances[i][j] for i, j in graph.edges()}

        nx.draw(graph, pos, with_labels=True, node_size=700, node_color='lightblue',
                font_size=8, font_color='black', font_weight='bold')
        nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_labels, label_pos=0.2,
                                     font_color='red')

    def run(self, n, seed=None, plot=True):
        """
        Start the optimization for n iterations. Seed may be used to enable determinstic execution.
        Plot selects if jupyterplot-based live visualization of optimization goal is activated.
        """
        if plot:
            pp = ProgressPlot()
        rng = np.random.default_rng(seed)
        x = self.generate_initial_solution(rng)
        f_x = self.evaluate(x)
        for _ in range(n):
            temp = self.generate_close_solution(x, rng)
            f_temp = self.evaluate(temp)
            if self.compare_solutions(f_x, f_temp):
                x = temp
                f_x = f_temp
            if plot:
                pp.update(float(f_x))
        if plot:
            pp.finalize()
        return x, f_x

    def generate_initial_solution(self, rng):
        """
        Generate a random intial solution for the TSP problem using numpy random number
        generator rng.
        """
        raise NotImplementedError()

    def generate_close_solution(self, x, rng):
        """
        Gneerate a close solution for the solution x of the TSP using numpy random number
        generator rng.
        """
        raise NotImplementedError()

    def evaluate(self, x):
        """
        Evaluate a solution x of the TSP.
        """
        raise NotImplementedError()

    def compare_solutions(self, f_x, f_temp):
        """
        Compare two solutions based on the fitness. Returns true if f_temp is besser then f_x.
        """
        raise NotImplementedError()

    def __str__(self):
        return f" on TSP of Size {len(self.distances)}"

    def __repr__(self):
        return str(self)
