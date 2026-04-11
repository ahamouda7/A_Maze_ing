from collections import deque
from .maze_gen import Grid, Direction
from typing import Tuple, List, Dict, Optional


class MazePath:
    """Finds the shortest path through a maze using BFS algorithm.

    Uses breadth-first search to find the shortest path from entry to exit
    in a maze. Also tracks the sequence of cardinal directions taken.
    """

    def __init__(self, maze: Grid) -> None:
        """Initialize the path finder with a maze grid.

        Args:
            maze: Grid object representing the maze to solve.
        """
        self.maze = maze
        self.path_directions = ""

    def path(
            self,
            entry: Tuple[int, int],
            exit: Tuple[int, int]
    ) -> List[Tuple[int, int]]:
        """Find the shortest path from entry to exit in the maze.

        Uses breadth-first search (BFS) to explore the maze and find the
        shortest path from the entry point to the exit point. Also calculates
        the sequence of cardinal directions (N, S, E, W) taken along the path,
        stored in self.path_directions.

        Args:
            entry: Tuple of (x, y) coordinates for the maze entry point.
            exit: Tuple of (x, y) coordinates for the maze exit point.

        Returns:
            List of (x, y) coordinate tuples representing the path from
            entry to exit, in order.
        """
        queue = deque([entry])
        visited = [entry]
        came_from: Dict[
            Tuple[int, int],
            Optional[Tuple[int, int]]
        ] = {entry: None}

        directions = Direction.get_all_directions()

        while True:
            x, y = queue.popleft()

            if (x, y) == exit:
                break

            cell = self.maze.get_cell(x, y)
            for direction in directions:
                nx, ny = Direction.get_next_position(x, y, direction)
                if (
                    (not cell.has_wall(direction))
                    and ((nx, ny) not in visited)
                ):
                    visited.append((nx, ny))
                    came_from[(nx, ny)] = (x, y)
                    queue.append((nx, ny))

        final_path = []
        self.path_directions = ""
        current: Optional[Tuple[int, int]] = exit
        while current:
            final_path.append(current)
            parent = came_from[current]

            # Add directions to the output file
            if parent:
                (x, y) = parent

                if current[1] == y:
                    if current[0] > x:
                        self.path_directions += "E"
                    else:
                        self.path_directions += "W"
                else:
                    if current[1] > y:
                        self.path_directions += "S"
                    else:
                        self.path_directions += "N"
            current = parent
        self.path_directions = self.path_directions[::-1]

        final_path.reverse()
        return final_path
