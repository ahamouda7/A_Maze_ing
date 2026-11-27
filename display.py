"""Maze visualization and rendering module.

Provides the MazeDisplay class for rendering ASCII-art representations of mazes
with customizable colors, paths, and the School 42 logo pattern.
"""

from mazegen import Grid, MazeGenerator
from typing import Tuple, List
from time import sleep


class MazeDisplay:
    """Handles the visual rendering of a maze grid.

    Converts a maze Grid object into ASCII art representation with support
    for colored walls, path visualization, and animated display. Includes
    the "42" logo pattern in the center of the maze.
    """

    def __init__(self, maze: Grid, path: List[Tuple[int, int]] | None) -> None:
        """Initialize the maze display with a maze grid and optional path.

        Sets up color schemes, emoji symbols, and stores the maze and path
        for rendering.

        Args:
            maze: Grid object representing the maze to display.
            path: Optional list of (x, y) coordinate tuples representing the
                path to highlight. If None, no path is displayed.
        """
        self.maze = maze
        self.path = path

        # colors
        self.green = '\033[32m'
        self.red = '\033[31m'
        self.yellow = '\033[93m'
        self.blue = '\033[94m'
        self.orange = '\033[38;5;208m'
        self.reset = '\033[0m'

        # Emojies
        self.wall = "██"
        self.passage = "  "
        # Entry & Exit emojies for Mac
        # self.exit = f"{self.yellow}꩜ {self.reset}"
        # self.entry = f"{self.yellow}Ⓐ {self.reset}"
        # Entry & Exit emojies for Windows
        # self.exit = "🚩"
        # self.entry = f"{self.yellow}⚽︎{self.reset}" 
        # Entry & Exit emojies for Linux
        self.exit = f"{self.yellow}🕳 {self.reset}"
        self.entry = f"{self.yellow}⚽︎ {self.reset}"
        self.number_42 = f"{self.red}██{self.reset}"

    def set_color(self, choosen_color: int) -> None:
        """Change the wall color scheme.

        Updates the wall character color based on the chosen color scheme.

        Args:
            choosen_color: Integer (1-4) specifying the color:
                1 = Green
                2 = Orange
                3 = Yellow
                4 = Blue
        """
        if choosen_color == 1:
            self.wall = f"{self.green}██{self.reset}"
        elif choosen_color == 2:
            self.wall = f"{self.orange}██{self.reset}"
        elif choosen_color == 3:
            self.wall = f"{self.yellow}██{self.reset}"
        elif choosen_color == 4:
            self.wall = f"{self.blue}██{self.reset}"

    def display(
        self,
        entry: Tuple[int, int],
        exit: Tuple[int, int],
        choosen_color: int,
        animation: int
    ) -> None:
        """Render the maze to the console with optional animation.

        Converts the maze grid to ASCII art and prints it to the console.
        Displays walls, passages, paths, entry/exit points, and the "42" logo.
        Can optionally animate the display with delays between lines.

        Args:
            entry: Tuple of (x, y) coordinates for the maze entry point.
            exit: Tuple of (x, y) coordinates for the maze exit point.
            choosen_color: Integer (0-4) specifying the color scheme.
                0 = Default (white), 1-4 = Custom colors.
            animation: Boolean-like integer. If 1, adds delays between
                rendering each line. If 0, renders instantly.
        """
        if choosen_color:
            self.set_color(choosen_color)

        WIDTH = self.maze.width
        HEIGHT = self.maze.height
        PASSAGE = self.passage
        ENTRY = self.entry
        EXIT = self.exit
        WALL = self.wall
        NUMBER_42 = self.number_42

        maze = []
        for _ in range(HEIGHT * 2 + 1):
            row = []
            for _ in range(WIDTH * 2 + 1):
                row.append(WALL)
            maze.append(row)

        for y in range(HEIGHT):
            for x in range(WIDTH):
                cell = self.maze.get_cell(x, y)

                cx = x * 2 + 1
                cy = y * 2 + 1

                maze[cy][cx] = PASSAGE

                # Open road
                if not cell.has_wall("north"):
                    maze[cy - 1][cx] = PASSAGE
                if not cell.has_wall("south"):
                    maze[cy + 1][cx] = PASSAGE
                if not cell.has_wall("west"):
                    maze[cy][cx - 1] = PASSAGE
                if not cell.has_wall("east"):
                    maze[cy][cx + 1] = PASSAGE

                # Draw [42]
                if (self.maze.width >= 9) and (self.maze.height >= 7):
                    middle_x = self.maze.width // 2
                    middle_y = self.maze.height // 2
                    coordes = MazeGenerator.nbr_42coordes(
                        middle_x, middle_y, self.maze.width, self.maze.height
                        )
                    if (x, y) in coordes:
                        maze[cy][cx] = WALL

                        maze[cy - 1][cx - 1] = NUMBER_42
                        maze[cy - 1][cx] = NUMBER_42
                        maze[cy - 1][cx + 1] = NUMBER_42
                        maze[cy][cx + 1] = NUMBER_42
                        maze[cy + 1][cx + 1] = NUMBER_42
                        maze[cy + 1][cx] = NUMBER_42
                        maze[cy + 1][cx - 1] = NUMBER_42
                        maze[cy][cx - 1] = NUMBER_42

                # Display Path
                if self.path and ((x, y) in self.path):
                    # For Mac
                    # maze[cy][cx] = f"{self.red}Ⓐ {self.reset}"
                    # For Windows
                    # maze[cy][cx] = f"{self.red}⚽︎{self.reset}"
                    # For Linux
                    maze[cy][cx] = f"{self.red}⚽︎ {self.reset}"

        x, y = entry
        maze[y * 2 + 1][x * 2 + 1] = ENTRY

        x, y = exit
        maze[y * 2 + 1][x * 2 + 1] = EXIT

        for row in maze:
            line = ""
            try:
                for c in row:
                    line += c
                print(line)

                if animation == 1:
                    if self.maze.width < 50 and self.maze.height < 50:
                        sleep(0.07)
                    else:
                        sleep(0.01)

            except (Exception, KeyboardInterrupt):
                pass
