"""Flood-It: absorb the whole grid from the top-left corner."""
import random
from collections import deque

COLOURS = "RGBYP"

class FloodGame:
    def __init__(self, size=8, colours=4, seed=7, max_moves=20):
        rng = random.Random(seed)
        self.size, self.colours = size, colours
        self.grid = [[rng.randrange(colours) for _ in range(size)]
                     for _ in range(size)]
        self.moves, self.max_moves = 0, max_moves

    def region(self):
        """Cells connected to (0,0) sharing its colour."""
        target, seen = self.grid[0][0], {(0, 0)}
        queue = deque([(0, 0)])
        while queue:
            r, c = queue.popleft()
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r + dr, c + dc
                if (0 <= nr < self.size and 0 <= nc < self.size
                        and (nr, nc) not in seen
                        and self.grid[nr][nc] == target):
                    seen.add((nr, nc)); queue.append((nr, nc))
        return seen

    def flood(self, colour):
        if colour == self.grid[0][0]:
            return False
        for r, c in self.region():
            self.grid[r][c] = colour
        self.moves += 1
        return True

    def won(self):
        return len(self.region()) == self.size * self.size

    def lost(self):
        return self.moves >= self.max_moves and not self.won()

    def render(self):
        return "\n".join(" ".join(COLOURS[c] for c in row)
                         for row in self.grid)

    def clone(self):
        other = FloodGame.__new__(FloodGame)
        other.size, other.colours = self.size, self.colours
        other.grid = [row[:] for row in self.grid]
        other.moves, other.max_moves = self.moves, self.max_moves
        return other

def greedy_solve(game):
    """Each turn pick the colour that grows the region most."""
    history = []
    while not game.won() and not game.lost():
        best_colour, best_size = None, -1
        for colour in range(game.colours):
            if colour == game.grid[0][0]:
                continue
            trial = game.clone(); trial.flood(colour)
            size = len(trial.region())
            if size > best_size:
                best_colour, best_size = colour, size
        game.flood(best_colour)
        history.append((COLOURS[best_colour], best_size))
    return history

def demo():
    game = FloodGame()
    print(game.render())
    print("Start region:", len(game.region()), "of", game.size ** 2)
    for step, (colour, size) in enumerate(greedy_solve(game), 1):
        print(f"Move {step}: flood {colour} -> region {size}")
    print(game.render())
    print("Won:", game.won(), "| moves:", game.moves,
          "| limit:", game.max_moves)

if __name__ == "__main__":
    demo()
