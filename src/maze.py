"""Small helpers for the assigned ``mazegenerator`` package."""

from mazegenerator import MazeGenerator

Position = tuple[int, int]


class Maze:
    """Thin helper around the assigned maze generator."""

    def __init__(self, width: int, height: int, seed: int = 0) -> None:
        """Generate the project's required imperfect maze."""
        self.generator = MazeGenerator(
            size=(width, height), perfect=False, seed=seed
        )

    def shortest_path(self, entry: Position, exit: Position) -> str:
        """Call the generator's BFS directly between two maze cells."""
        self.generator._entryx, self.generator._entryy = entry
        self.generator._exitx, self.generator._exity = exit
        self.generator._shortest_path = False
        self.generator._find_short_path()
        path = self.generator.shortest_path
        return path if isinstance(path, str) else ""

    def clamp_position(self, position: Position) -> Position:
        """Keep a position inside the generator's maze bounds."""
        x, y = position
        width = len(self.generator.maze[0])
        height = len(self.generator.maze)
        return max(0, min(x, width - 1)), max(0, min(y, height - 1))

    @staticmethod
    def step(position: Position, direction: str) -> Position:
        """Return the cell one step in a BFS direction from ``position``."""
        directions = {
            "N": (0, -1),
            "E": (1, 0),
            "S": (0, 1),
            "W": (-1, 0),
        }
        offset = directions.get(direction)
        if offset is None:
            return position
        return position[0] + offset[0], position[1] + offset[1]


def generate_maze(width: int, height: int, seed: int = 0) -> MazeGenerator:
    """Create the project's required imperfect maze."""
    return MazeGenerator(size=(width, height), perfect=False, seed=seed)
