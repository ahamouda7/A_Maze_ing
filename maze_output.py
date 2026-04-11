"""Maze output and serialization module.

Provides functionality to save maze grids to files in a hexadecimal format,
along with entry/exit coordinates and directional path information.
"""

from mazegen import Cell, Grid
from typing import Tuple
import sys


class MazeOutput:
    """Handles saving maze data to output files.

    Converts maze grid cells to hexadecimal representation and writes
    the maze data along with entry/exit points and path directions to a file.
    """

    @staticmethod
    def cell_to_hex(cell: Cell) -> int:
        """Convert a cell's wall configuration to a hexadecimal value.

        Encodes the four walls of a cell into a single hex digit where each
        bit represents a wall direction:
        - Bit 0 (1): North wall
        - Bit 1 (2): East wall
        - Bit 2 (4): South wall
        - Bit 3 (8): West wall

        Args:
            cell: Cell object with wall configuration.

        Returns:
            Integer (0-15) representing
            the hexadecimal value of the cell's walls.

        Example:
            A cell with north and east walls would return 3 (binary 0011).
        """
        value = 0

        if cell.has_wall("north"):
            value += 1
        if cell.has_wall("east"):
            value += 2
        if cell.has_wall("south"):
            value += 4
        if cell.has_wall("west"):
            value += 8

        return value

    def save(
        self,
        grid: Grid,
        filename: str,
        path_directions: str,
        entry: Tuple[int, int],
        exit: Tuple[int, int]
    ) -> None:
        """Save the maze to a file in hexadecimal format.

        Writes the maze grid as hexadecimal characters (one per cell),
        followed by entry/exit coordinates and the path directions.
        File format:
            Line 1-N: Hexadecimal maze grid (one line per row)
            Empty line
            Entry coordinates (x,y)
            Exit coordinates (x,y)
            Path directions (sequence of N/S/E/W characters)

        Args:
            grid: Grid object containing the maze.
            filename: Path to the output file to write to.
            path_directions: String of cardinal directions (N, S, E, W)
                representing the path from entry to exit.
            entry: Tuple of (x, y) coordinates for the maze entry point.
            exit: Tuple of (x, y) coordinates for the maze exit point.

        Raises:
            SystemExit: If file writing fails, prints error and exits.
        """
        try:
            with open(filename, "w") as f:
                for y in range(grid.height):
                    line = ""
                    for x in range(grid.width):
                        cell = grid.get_cell(x, y)
                        hex_value = self.cell_to_hex(cell)
                        line += format(hex_value, "X")
                    f.write(line + "\n")

                f.write("\n")
                f.write(f"{entry[0]},{entry[1]}\n")
                f.write(f"{exit[0]},{exit[1]}\n")
                f.write(path_directions + "\n")
        except Exception as e:
            print(f"OUTPUT FILE ERROR: {e}")
            sys.exit()
