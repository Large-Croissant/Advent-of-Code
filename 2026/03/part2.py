import pathlib
import sys
from dataclasses import dataclass, field

THIS_FOLDER = pathlib.Path(__file__).parent
LOGGING_LEVEL = 2 # 0 = no logs, 1 = progress, 2 = full

def log(s, lvl:int=1):
    if lvl<=LOGGING_LEVEL:
        print(s, file=sys.stderr, flush=True)

@dataclass
class Grid:
    """A dataclass to hold the representation of a 2D grid and related attributes"""

    grid: list[list[int]]
    """The grid"""

    n: int = field(init=False)
    """The length of the sides, n*n"""

    def __post_init__(self):
        self.n = len(self.grid)

def count_squares(grid: Grid, r: int, c: int) -> int:
    # count down and right at incresing numbers
    squares: int = 0
    for i in range(1, min(grid.n - r, grid.n - c)):
        if (grid.grid[r+i][c+i] == "#"
            and grid.grid[r][c+i] == "#"
            and grid.grid[r+i][c] == "#"
        ):
            squares += 1
    return squares


def main():
    with open(THIS_FOLDER / "input.txt") as file:
        grid: list[list[int]] = []
        for line in file:
            grid.append(list(line))
        grid = Grid(grid)

    total_squares: int = 0
    for r, row in enumerate(grid.grid):
        for c, item in enumerate(row):
            if item == "#":
                total_squares += count_squares(grid, r, c)
    print(f"Total squares: {total_squares}")

if __name__ == "__main__":
    main()