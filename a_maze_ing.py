"""Main entry point for the A-Maze-ing maze generator application.

This module provides an interactive command-line interface for generating,
displaying, and navigating through mazes. Users can regenerate mazes, view
solutions, change colors, and watch animated pathfinding.
"""

from mazegen import MazeGenerator
from display import MazeDisplay
from mazegen import MazePath
from mazegen import Grid
from typing import List, Tuple, Optional
from parsing import pars
from maze_output import MazeOutput
from time import sleep
import sys
import os


def path_animation(
        maze: Grid,
        path: List[Tuple[int, int]],
        entry: Tuple[int, int],
        exit: Tuple[int, int],
        maze_color: int
) -> None:
    """Display an animated visualization of the path through the maze.

    Shows the path from entry to exit progressively, allowing the user to
    choose between fast and slow animation speeds. The maze is redrawn at
    each step to show the path growing.

    Args:
        maze: Grid object representing the maze.
        path: List of (x, y) coordinates representing the path to animate.
        entry: Tuple of (x, y) coordinates for the maze entry point.
        exit: Tuple of (x, y) coordinates for the maze exit point.
        maze_color: Integer (0-4) specifying the color scheme for the maze.
    """
    print('\033[?25l', end="")

    try:
        path_slices = []
        for i in range(len(path)):
            print('\033[H', end="")

            path_slices = path[:i]
            display = MazeDisplay(maze, path_slices)
            display.display(entry, exit, maze_color, 0)

            print()
            print("=== A_maze_ing ===")
            print("1. Re-generate a new maze")
            print("2. Show/Hide path from entry to exit")
            print("3. Rotate maze colors")
            print("4. Path animation")
            print("5. Quit")
            print()

            if maze.width < 9 or maze.height < 7:
                print("🟡 [WARNING] You can not draw [42] ")
                print("Maze will be created without it")
                print()

            if i == 0:
                print("=== Which speed? ===            ")
                print("1. Fast                         ")
                print("2. Slow")
                while True:
                    try:
                        speed = input("Which one: ")
                        if speed == "1" or speed == "2":
                            break
                        else:
                            raise Exception()
                    except (Exception, KeyboardInterrupt):
                        os.system('clear')

                        display.display(entry, exit, maze_color, 0)

                        print()
                        print("=== A_maze_ing ===")
                        print("1. Re-generate a new maze")
                        print("2. Show/Hide path from entry to exit")
                        print("3. Rotate maze colors")
                        print("4. Path animation")
                        print("5. Quit")
                        print()

                        if maze.width < 9 or maze.height < 7:
                            print("🟡 [WARNING] You can not draw [42] ")
                            print("Maze will be created without it")
                            print()

                        print("🔴 [FAILED] Try again")
                        print("=== Which speed? ===")
                        print("1. Fast")
                        print("2. Slow")

            if speed == "1":
                sleep(0.01)
            else:
                sleep(0.15)

        os.system('clear')

    except (Exception, KeyboardInterrupt) as e:
        print(f"ERROR: {e}")

    finally:
        print('\033[?25h', end="")


if __name__ == "__main__":
    """Main application entry point.

    Initializes the maze generator, loads configuration, and runs the
    interactive menu loop allowing users to generate and manipulate mazes.
    """
    # Parsing
    conf_dict = pars()
    if not conf_dict:
        sys.exit()

    # Generate [Maze] and its [Path]
    maze_gen = MazeGenerator(
        conf_dict["WIDTH"],
        conf_dict["HEIGHT"],
        conf_dict["ENTRY"],
        conf_dict["EXIT"],
        conf_dict["PERFECT"],
        conf_dict["SEED"]
        )
    maze = maze_gen.generate()

    output_file = conf_dict["OUTPUT_FILE"]
    width = maze_gen.width
    height = maze_gen.height
    entry = maze_gen.entry
    exit = maze_gen.exit
    seed = maze_gen.seed

    path_gen = MazePath(maze)
    path: Optional[List[Tuple[int, int]]] = path_gen.path(entry, exit)
    path_directions = path_gen.path_directions

    mazeoutput = MazeOutput()
    mazeoutput.save(maze, output_file, path_directions, entry, exit)

    # Display
    path = None
    choice = 0
    animation = 1
    maze_color = 0
    os.system('clear')

    while True:
        if choice == 2:
            os.system('clear')
        else:
            print('\033[H', end="")

        if not path:
            displayed = 0
        else:
            displayed = 1

        mazeoutput.save(maze, output_file, path_directions, entry, exit)
        display = MazeDisplay(maze, path)
        display.display(entry, exit, maze_color, animation)
        animation = 1

        print()
        print("=== A_maze_ing ===")
        print("1. Re-generate a new maze")
        print("2. Show/Hide path from entry to exit")
        print("3. Rotate maze colors")
        print("4. Path animation")
        print("5. Quit")
        print()

        if width < 9 or height < 7:
            print("🟡 [WARNING] You can not draw [42] ")
            print("Maze will be created without it")
            print()

        print("=== User input ===   ")

        while True:
            print('\033[?25l', end="")

            try:
                choice = int(input(" - Enter a number from 1 to 5: "))
                if choice in range(1, 6):
                    break
                raise Exception()

            except (Exception, KeyboardInterrupt):
                os.system('clear')

                display.display(entry, exit, maze_color, 0)

                print()
                print("=== A_maze_ing ===")
                print("1. Re-generate a new maze")
                print("2. Show/Hide path from entry to exit")
                print("3. Rotate maze colors")
                print("4. Path animation")
                print("5. Quit")
                print()

                if width < 9 or height < 7:
                    print("🟡 [WARNING] You can not draw [42] ")
                    print("Maze will be created without it")
                    print()

                print("🔴 [FAILED] Try again")

            finally:
                print('\033[?25h', end="")

        if choice == 1:  # Re-generate a new maze
            if not maze_gen.seed:
                maze = maze_gen.generate()
                path_gen = MazePath(maze)
                path = path_gen.path(entry, exit)
                path_directions = path_gen.path_directions
                path = None
        elif choice == 2:  # Show/Hide path from entry to exit
            path_gen = MazePath(maze)
            path = path_gen.path(entry, exit)
            path_directions = path_gen.path_directions
            if displayed == 1:
                path = None
            animation = 0
        elif choice == 3:  # Rotate maze colors
            if maze_color == 4:
                maze_color = 0
            else:
                maze_color += 1
        elif choice == 4:  # Path animation
            path_gen = MazePath(maze)
            path = path_gen.path(entry, exit)
            path_directions = path_gen.path_directions
            path_animation(maze, path, entry, exit, maze_color)
            animation = 0
        else:  # Quit
            os.system('clear')
            sys.exit()
