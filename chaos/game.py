"""The chaos game, as a class."""
import numpy as np
from .rules import Rule


class ChaosGame:
    """One chaos game: the vertices, the fraction f, a rule, and a random
    generator of its own.

    vertices: a (k, 2) array, one vertex per row (or a list of pairs)
    f:        each move goes this fraction of the way toward a vertex
    rule:     a Rule (or subclass): which vertices the next move may go to.
              None means Rule(), any vertex.
    seed:     the same seed plays the same game, move for move
    """

    def __init__(self, vertices, f=0.5, rule=None, seed=None):
        self.vertices = np.asarray(vertices, dtype=float)
        self.f = f
        self.rule = Rule() if rule is None else rule
        self.rng = np.random.default_rng(seed)
    
    def __repr__(self):
        return (f"ChaosGame({len(self.vertices)} vertices, f={self.f:.3g}, "
                f"rule={self.rule!r})")
    
    def play(self, n):
        """Play the game for n moves, returning an (n, 2) array of points."""
        points = np.zeros((n, 2))
        p = self.vertices.mean(axis=0)
        k = len(self.vertices)
        current = 0
        for i in range(n):
            allowed = self.rule.choices(k, current)

            current = self.rng.choice(allowed)

            v = self.vertices[current]
            p = p + self.f * (v - p)

            points[i] = p
        return points
