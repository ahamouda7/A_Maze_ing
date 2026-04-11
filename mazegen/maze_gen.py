from typing import Dict, Tuple, List, Any
import random
import sys


class InvalidConf(Exception):
    """Exception raised for invalid configuration."""
    pass


def class_pars(conf_list: List[Any]) -> int:
    """Validate and parse maze configuration parameters.

    Validates the configuration list containing width, height, entry, exit,
    and perfect mode settings. Checks that all parameters meet requirements
    for maze generation.

    Args:
        conf_list: List containing [width, height, entry, exit, perfect, seed].

    Returns:
        1 if configuration is valid, 0 if invalid.
    """
    width = conf_list[0]
    height = conf_list[1]
    entry = conf_list[2]
    exit = conf_list[3]
    perfect = conf_list[4]

    try:
        width = conf_list[0] = int(width)
        height = conf_list[1] = int(height)

        if isinstance(entry, tuple) is False:
            raise InvalidConf(
                f"Invalid config {entry}, Entry and Exit must be tuples"
                )
        en1 = int(entry[0])
        en2 = int(entry[1])
        entry = conf_list[2] = (en1, en2)

        if isinstance(exit, tuple) is False:
            raise InvalidConf(
                f"Invalid config {exit}, Entry and Exit must be tuples"
                )
        ex1 = int(exit[0])
        ex2 = int(exit[1])
        exit = conf_list[3] = (ex1, ex2)

        if len(entry) != 2 or len(exit) != 2:
            raise InvalidConf(
                "Invalid config, Entry and Exit must include 2 coordinates"
                )

        if not isinstance(perfect, bool):
            raise InvalidConf(
                f"Invalid config {perfect}, perfect must be a boolean value"
                )

        if width <= 0 or height <= 0:
            raise InvalidConf(
                "Invalid config, width and height must be greater than '0'"
                )

        if (
            ((en1 < 0) or (en2 < 0))
            or ((ex1 < 0) or (ex2 < 0))
        ):
            raise InvalidConf(
                "Invalid config, coordinates must be positive"
                )

        if (
            ((en1 >= width) or (en2 >= height))
            or ((ex1 >= width) or (ex2 >= height))
        ):
            raise InvalidConf(
                "Invalid config, a coordinate is out of range"
                )

        if entry == exit:
            raise InvalidConf(
                "Invalid config, Entry and Exit must be different"
                )

        if width >= 9 and height >= 7:
            middle_x = width // 2
            middle_y = height // 2
            coordes = MazeGenerator.nbr_42coordes(
                middle_x, middle_y, width, height
                )
            if (entry in coordes) or (exit in coordes):
                raise InvalidConf(
                    "Invalid config, Entry and Exit must out of [42] range"
                    )

    except Exception as e:
        print(f"ERROR: {e}")
        return 0
    return 1


class Cell:
    """Represents a single cell in the maze grid.

    A cell contains four walls (north, south, east, west) that can be opened
    or closed to create passages between adjacent cells.
    """

    def __init__(self) -> None:
        """Initialize a cell with all four walls closed."""
        self.walls: Dict[str, bool] = {
            "north": True,
            "west": True,
            "south": True,
            "east": True
        }

    def open_wall(self, direction: str) -> None:
        """Open a wall in the specified direction.

        Args:
            direction: Cardinal direction ('north', 'south', 'east', 'west').
        """
        self.walls[direction] = False

    def has_wall(self, direction: str) -> bool:
        """Check if a wall exists in the specified direction.

        Args:
            direction: Cardinal direction ('north', 'south', 'east', 'west').

        Returns:
            True if wall exists, False otherwise.
        """
        return self.walls[direction]


class Direction:
    """Utility class for direction calculations and constants.

    Provides constants for cardinal directions and methods to calculate
    next positions and opposite directions.
    """

    NORTH = "north"
    EAST = "east"
    SOUTH = "south"
    WEST = "west"

    MOVEMENTS: Dict[str, Tuple[int, int]] = {
        NORTH: (0, -1),
        EAST: (1, 0),
        SOUTH: (0, 1),
        WEST: (-1, 0),
    }

    OPPOSITES: Dict[str, str] = {
        NORTH: SOUTH,
        EAST: WEST,
        SOUTH: NORTH,
        WEST: EAST,
    }

    @staticmethod
    def get_next_position(
        x: int,
        y: int,
        direction: str,
    ) -> Tuple[int, int]:
        """Calculate the next position in the given direction.

        Args:
            x: Current x coordinate.
            y: Current y coordinate.
            direction: Cardinal direction to move toward.

        Returns:
            Tuple of (next_x, next_y) coordinates.
        """
        nx, ny = Direction.MOVEMENTS[direction]
        return (x + nx, y + ny)

    @staticmethod
    def get_opposite(direction: str) -> str:
        """Get the opposite direction.

        Args:
            direction: Cardinal direction ('north', 'south', 'east', 'west').

        Returns:
            The opposite direction.
        """
        return Direction.OPPOSITES[direction]

    @staticmethod
    def get_all_directions() -> List[str]:
        """Get all cardinal directions.

        Returns:
            List of all four cardinal directions.
        """
        return [
            Direction.NORTH,
            Direction.EAST,
            Direction.SOUTH,
            Direction.WEST
            ]


class Grid:
    """Represents the maze grid containing cells.

    A 2D grid of cells where each cell can have walls opened or closed
    to create maze passages.
    """

    def __init__(self, width: int, height: int) -> None:
        """Initialize a grid with specified dimensions.

        Creates a grid of cells with all walls initially closed.

        Args:
            width: Number of columns in the grid.
            height: Number of rows in the grid.
        """
        self.width = width
        self.height = height
        self.cells: List[List[Cell]] = []
        for _ in range(height):
            row: List[Cell] = []
            for _ in range(width):
                row.append(Cell())
            self.cells.append(row)

    def is_in_bounds(self, x: int, y: int) -> bool:
        """Check if coordinates are within grid bounds.

        Args:
            x: X coordinate to check.
            y: Y coordinate to check.

        Returns:
            True if coordinates are valid, False otherwise.
        """
        return 0 <= x < self.width and 0 <= y < self.height

    def get_cell(self, x: int, y: int) -> Cell:
        """Get a cell at the specified coordinates.

        Args:
            x: X coordinate of the cell.
            y: Y coordinate of the cell.

        Returns:
            The Cell object at the specified position.
        """
        return self.cells[y][x]


class MazeGenerator:
    """Generates mazes using Depth-First Search (DFS) algorithm.

    Creates perfect (tree) or imperfect (with loops) mazes by carving passages
    through a grid using recursive backtracking. Supports the "42" pattern
    in the center of the maze.
    """

    def __init__(
        self,
        width: int,
        height: int,
        entry: Tuple[int, int],
        exit: Tuple[int, int],
        perfect: bool,
        seed: Any
    ) -> None:
        """Initialize maze generator with configuration.

        Args:
            width: Maze width in cells (minimum 9).
            height: Maze height in cells (minimum 7).
            entry: Tuple of (x, y) for maze entry point.
            exit: Tuple of (x, y) for maze exit point.
            perfect: If True, generates perfect maze (tree). If False,
                adds random loops.
            seed: Random seed for reproducible maze generation.

        Raises:
            SystemExit: If configuration is invalid.
        """
        self.width = width
        self.height = height
        self.entry = entry
        self.exit = exit

        try:
            booleen = ["True", "False"]
            perfect_str = str(perfect)

            if perfect_str in booleen:
                if perfect_str == "True":
                    self.perfect = True
                elif perfect_str == "False":
                    self.perfect = False
            elif int(perfect) == 1 or int(perfect) == 0:
                if int(perfect) == 1:
                    self.perfect = True
                else:
                    self.perfect = False
            else:
                self.perfect = perfect

        except Exception as e:
            print(f"ERROR: {e}")
            sys.exit()

        self.seed = seed

        # Parsing before generate
        conf_list = [
            self.width,
            self.height,
            self.entry,
            self.exit,
            self.perfect,
            self.seed
            ]
        if class_pars(conf_list) == 0:
            sys.exit()

        self.width = conf_list[0]
        self.height = conf_list[1]
        self.entry = conf_list[2]
        self.exit = conf_list[3]

        # Fixed the Seed
        random.seed(self.seed)

    def generate(self) -> Grid:
        """Generate the maze using DFS algorithm.

        Uses depth-first search with backtracking to carve passages through
        the grid. If perfect=False, adds random wall removals to create loops.

        Returns:
            Grid object containing the generated maze.
        """
        self.grid = Grid(self.width, self.height)
        self.visited: List[List[bool]] = []

        # Paint all cells
        for _ in range(self.height):
            row: List[bool] = []
            for _ in range(self.width):
                row.append(False)
            self.visited.append(row)

        self.visited[0][0] = True

        # Change the cells status of [42] to be visited
        if (self.width >= 9) and (self.height >= 7):
            middle_x = self.width // 2
            middle_y = self.height // 2
            self.coordes_42 = self.nbr_42coordes(
                middle_x, middle_y, self.width, self.height
                )
            for x, y in self.coordes_42:
                self.visited[y][x] = True

        # [DFS] Algorithm
        stack: List[Tuple[int, int]] = [(0, 0)]
        while stack:
            x, y = stack[-1]
            directions: List[str] = Direction.get_all_directions()
            random.shuffle(directions)

            find_unvisited = False
            for direction in directions:
                nx, ny = Direction.get_next_position(x, y, direction)

                if self.grid.is_in_bounds(nx, ny) is False:
                    continue
                if self.visited[ny][nx]:
                    continue

                self.destroy_wall(x, y, direction)
                stack.append((nx, ny))
                find_unvisited = True
                self.visited[ny][nx] = True
                break
            if find_unvisited is False:
                stack.pop()
        if not self.perfect:
            self.add_random_loops()
        return self.grid

    def add_random_loops(self) -> None:
        """Add random wall removals to create loops in the maze.

        Randomly removes walls between cells to create loops and multiple
        paths through the maze, making it imperfect. Avoids removing walls
        that would create excessively open areas.
        """
        num_loops = max(1, (self.width * self.height) // 15)
        removed = 0
        attempts = 0
        max_attempts = num_loops * 10

        while removed < num_loops and attempts < max_attempts:
            attempts += 1

            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            if self.width >= 9 and self.height >= 7:
                if (x, y) in self.coordes_42:
                    continue

            directions = Direction.get_all_directions()
            direction = random.choice(directions)
            nx, ny = Direction.get_next_position(x, y, direction)

            if not self.grid.is_in_bounds(nx, ny):
                continue
            if self.width >= 9 and self.height >= 7:
                if (nx, ny) in self.coordes_42:
                    continue
            cell = self.grid.get_cell(x, y)
            if cell.has_wall(direction):
                self.destroy_wall(x, y, direction)
                removed += 1

    def destroy_wall(self, x: int, y: int, direction: str) -> None:
        """Remove the wall between two adjacent cells.

        Opens a passage by removing the wall in the specified direction
        and also removes the opposite wall in the adjacent cell.

        Args:
            x: X coordinate of the current cell.
            y: Y coordinate of the current cell.
            direction: Direction of the wall to remove.
        """
        self.grid.cells[y][x].open_wall(direction)
        opposite = Direction.get_opposite(direction)
        nx, ny = Direction.get_next_position(x, y, direction)
        self.grid.cells[ny][nx].open_wall(opposite)

    @staticmethod
    def nbr_42coordes(
        x: int, y: int, width: int, height: int
    ) -> List[Tuple[int, int]]:
        """Generate coordinates for the "42" pattern in the maze center.

        Creates the "42" logo pattern (School 42 Easter egg) at the center
        of the maze. The pattern adapts based on maze dimensions.

        Args:
            x: X coordinate of the pattern center.
            y: Y coordinate of the pattern center.
            width: Total width of the maze.
            height: Total height of the maze.

        Returns:
            List of (x, y) coordinates making up the "42" pattern.
        """
        coordes = []

        # Common "4" part
        coordes.append((x - 1, y))
        coordes.append((x - 2, y))
        coordes.append((x - 3, y))
        coordes.append((x - 1, y + 1))
        coordes.append((x - 1, y + 2))
        coordes.append((x - 1, y - 1))

        # Common "2" part
        coordes.append((x + 1, y))
        coordes.append((x + 2, y))
        coordes.append((x + 3, y))
        coordes.append((x + 1, y + 1))
        coordes.append((x + 1, y + 2))
        coordes.append((x + 2, y + 2))
        coordes.append((x + 3, y + 2))
        coordes.append((x + 3, y - 1))
        coordes.append((x + 3, y - 2))

        # Even Width
        if width % 2 == 0:
            # Number "4"
            coordes.append((x - 4, y))
            coordes.append((x - 4, y - 1))
            coordes.append((x - 4, y - 2))

        # Odd Width
        else:
            # Number "4"
            coordes.append((x - 3, y - 1))
            coordes.append((x - 3, y - 2))

        # Even Height
        if height % 2 == 0:

            # Number "4"
            if width % 2 == 0:
                coordes.append((x - 4, y - 3))
            else:
                coordes.append((x - 3, y - 3))

            # Number "2"
            coordes.append((x + 1, y - 3))
            coordes.append((x + 2, y - 3))
            coordes.append((x + 3, y - 3))
            coordes.append((x - 1, y - 2))

        # Odd Height
        else:
            # Number "2"
            coordes.append((x + 1, y - 2))
            coordes.append((x + 2, y - 2))

        return coordes
