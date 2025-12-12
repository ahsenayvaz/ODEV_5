"""
Support module to implement testing routines for the 4th practical assignment
of Intelligente Systeme
"""

from copy import deepcopy as copy
import numpy as np


def random_tsp(size, seed=None):
    """
    Generate a random distance matrix to generate a TSP of dimension size.
    """
    rng = np.random.default_rng(seed)
    distances = rng.integers(1, 100, (size, size))
    distances = (np.tril(distances) + np.tril(distances, -1).T)//2
    distances[np.diag_indices(size)] = 0
    return distances


class BaseTest:
    """
    Abstract Test Base Class
    """

    def __init__(self, opt, n, i, name, seed):
        self.opt = copy(opt)
        self.name = name
        self.i = i
        self.n = n
        self.rng = np.random.default_rng(seed)

    def __str__(self):
        return f"Testcase {self.i:02d}: {self.name}, {self.opt}"

    def __call__(self, debug=True):
        if debug:
            print(self, end="")
        result = sum(map(lambda i: 1 if not self.check(i, debug) else 0, range(self.n)))
        if debug:
            print("\n" if result else "", "->", "True" if result == 0 else "False")
        return result == 0

    def check(self, i, debug=True):
        """
        Execute the implemented check for instance i. Debug output may be
        suppressed by debug=False
        """
        raise NotImplementedError


class EvalTest(BaseTest):
    """
    Test class to test correct evaluation of TSP instances to fitness values
    """
    def __init__(self, opt, n, i=0, seed=None):
        super().__init__(opt, n, i, "Evaluation", seed)
        self.x = [opt.generate_initial_solution(self.rng) for _ in range(self.n)]

    def check(self, i, debug=True):
        x = self.x[i]
        f_x = self.opt.evaluate(x)
        correct_f_x = np.sum(self.opt.distances[x, [*x[1:], x[0]]])
        if debug and f_x != correct_f_x:
            print(f"\n\tFitness not correct {self.x[i]}: {f_x} <-> {correct_f_x}", end="")
        return f_x == correct_f_x

class InitTest(BaseTest):
    """
    Test class to test correct generation of initial solutions
    """

    def __init__(self, opt, n, i=0, seed=None):
        super().__init__(opt, n, i, "Initialization", seed)
        self.x = set(range(len(self.opt.distances)))

    def check(self, _, debug=True):
        gen_x = set(self.opt.generate_initial_solution(self.rng))
        if debug and gen_x != self.x:
            print(f"\n\tInitialization not correct: {gen_x}", end="")
        return gen_x == self.x

class CloseTest(BaseTest):
    """
    Test class to test correct generation of close solutions
    """
    def __init__(self, opt, n, delta, i=0, seed=None):
        super().__init__(opt, n, i, "Closeness", seed)
        self.delta = delta
        self.x = [self.opt.generate_initial_solution(self.rng) for _ in range(self.n)]
        self.ref = set(range(len(self.opt.distances)))

    def check(self, i, debug=True):
        x = self.x[i]
        temp = self.opt.generate_close_solution(x, self.rng)

        result = sum(map(lambda x: 1 if x[0] != x[1] else 0, zip(temp, x)))/len(temp)
        correct = set(temp) == self.ref
        too_close = (temp == x).all()

        if debug and too_close:
            print(f"\n\tClose solution is the same: {x} -> {temp}", end="")

        if debug and not correct:
            print(f"\n\tClose solution is not a solution: {x} -> {temp}", end="")

        if debug and result > self.delta:
            print(f"\n\tClose solution is not close enough (>{100*self.delta}% Change): {x} -> {temp}", end="")

        return not too_close and correct and result <= self.delta

class CompareTATest(BaseTest):
    """
    Test class to test correct implementation of comparision of solutions for thresold acceptance
    """
    def __init__(self, opt, n, m, theta, i=0, seed=None):
        super().__init__(opt, n, i, "Compare", seed)
        self.f_x = [self.opt.evaluate(opt.generate_initial_solution(self.rng)) for _ in range(self.n)]
        self.m = m
        self.theta = theta

    def check(self, i, debug=True):
        opt = copy(self.opt)
        f_x = self.f_x[i]
        f_temp = f_x + self.rng.random()*self.theta
        result0 = opt.compare_solutions(f_x, f_temp)
        if debug and not result0:
            print(f"\n\t{f_temp} vs {f_x} not accepted in first iteration by {opt}", end="")
        for _ in range(self.m-1):
            result_end = opt.compare_solutions(f_x, f_temp)
        if debug and result_end:
            print(f"\n\t{f_temp} vs {f_x} erroneusly accepted in {self.m} iteration by {opt}", end="")
        return result0 and not result_end


class OptTest(BaseTest):
    """
    Test class to test correct optimization of example instances
    """
    def __init__(self, opt, best, m, i=0, seed=None):
        super().__init__(opt, 1, i, "Optimization", seed)
        self.best = best
        self.m = m

    def check(self, _, debug=True):
        _, f_x = self.opt.run(self.m, plot=False)
        if debug and f_x != self.best:
            print(f"\n\tOptimum was not found in {self.n} tries of {self.n} iterations:" +
                  f"{f_x} <-> {self.best}", end="")
        return f_x == self.best
