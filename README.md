_This project has been created as part of the 42 curriculum by ahamouda, aouchaou_

# A-Maze-ing

## Description

A-Maze-ing is a comprehensive maze generator and solver written in Python 3.10+. This project implements a procedural maze generation system that creates perfect or imperfect mazes with customizable parameters. The program features an interactive terminal-based interface for visualization, pathfinding, and maze manipulation.

The core functionality includes:

- Random maze generation using Depth-First Search algorithm
- Perfect maze mode (single path between entry and exit) or imperfect mode (with loops)
- Terminal-based ASCII visualization with customizable colors
- Interactive pathfinding with animated solution display
- Hexadecimal output format for maze data
- Reproducible generation via random seeds
- Built-in "42" pattern (School 42 logo) in the maze center

## Instructions

### Prerequisites

- Python 3.10 or later
- Terminal supporting ANSI escape codes

### Tools Installation

1. Navigate to the project directory
2. Install dependencies: `make install`

### Configuration

Create a configuration file (e.g., `config.txt`) with the following format:

```
WIDTH=20
HEIGHT=15
ENTRY=0,0
EXIT=19,14
OUTPUT_FILE=maze.txt
PERFECT=True
SEED=42
```

### Usage

Run the program with: `python3 a_maze_ing.py config.txt`

### Interactive Controls

- 1: Re-generate maze
- 2: Show/Hide solution path
- 3: Rotate wall colors
- 4: Animate pathfinding
- 5: Quit

### Build Commands

- `make install`: Install dependencies
- `make run`: Execute the program
- `make debug`: Run in debug mode
- `make clean`: Remove cache files
- `make lint`: Check code style and types
- `make lint-strict`: Check code style and types with --strict mode

## Resources

### Technical References

- [Maze Generation Algorithms](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
- [Depth-First Search](https://en.wikipedia.org/wiki/Depth-first_search)
- [Breadth-First Search for Pathfinding](https://en.wikipedia.org/wiki/Breadth-first_search)
- [Python Type Hints Documentation](https://docs.python.org/3/library/typing.html)
- [PEP 257 - Docstring Conventions](https://peps.python.org/pep-0257/)

### AI Usage

AI tools were used extensively throughout development for:

- Algorithm implementation assistance
- Debugging complex logic issues
- Documentation writing and formatting
- Code review and optimization suggestions

All AI-generated content was thoroughly reviewed, tested, and modified to ensure correctness and adherence to project requirements.

## Configuration File Format

The configuration file uses a simple KEY=VALUE format with one pair per line. Lines starting with # are treated as comments and ignored.

### Required Keys

- `WIDTH`: Integer ≥ 9, maze width in cells
- `HEIGHT`: Integer ≥ 7, maze height in cells
- `ENTRY`: Two comma-separated integers (x,y), entry coordinates
- `EXIT`: Two comma-separated integers (x,y), exit coordinates
- `OUTPUT_FILE`: String, filename for maze output
- `PERFECT`: Boolean (True/False or 1/0), perfect maze mode

### Optional Keys

- `SEED`: Integer or string for reproducible generation (omit for random)

### Example Configuration

```
# Maze configuration for a 20x15 perfect maze
WIDTH=20
HEIGHT=15
ENTRY=0,0
EXIT=19,14
OUTPUT_FILE=output.txt
PERFECT=True
SEED=1337
```

## Maze Generation Algorithm

### Algorithm Chosen: Depth-First Search (DFS) with Recursive Backtracking

The project implements maze generation using the Depth-First Search algorithm with recursive backtracking. This is a classic and efficient method for creating perfect mazes.

### Why This Algorithm?

1. **Guaranteed Perfect Mazes**: DFS creates spanning trees, ensuring exactly one path between any two points
2. **Simple Implementation**: Easy to understand and implement recursively
3. **Natural Wall Carving**: Creates organic, branching maze structures
4. **Backtracking Support**: Naturally handles dead ends and path exploration

### Algorithm Overview

1. Start at the top-left cell
2. Mark current cell as visited
3. Randomly select an unvisited neighbor
4. Carve a passage to that neighbor and recurse
5. If no unvisited neighbors, backtrack to previous cell
6. Repeat until all cells are visited

## Code Reusability

### Reusable Component: mazegen Package

The `mazegen/` directory contains a complete, standalone Python package that can be reused in other projects. The package provides modular maze generation and pathfinding functionality.

### Package Structure

```
mazegen/
├── __init__.py          # Package exports
├── maze_gen.py          # Core generation classes (MazeGenerator, Grid, Cell)
└── maze_path.py         # Pathfinding implementation (MazePath)
```

### Installation

The package can be built and installed using:

```bash
python -m build
pip install mazgen-1.0.0.tar.gz
```

### Usage Example

```python
from mazegen import MazeGenerator, MazePath

# Create generator
gen = MazeGenerator(width=20, height=15, entry=(0,0), exit=(19,14), perfect=True, seed=42)
maze = gen.generate()

# Find path
pathfinder = MazePath(maze)
path = pathfinder.path((0,0), (19,14))
directions = pathfinder.path_Directions

print(f"Path: {path}")
print(f"Directions: {directions}")
```

### Key Features

- **MazeGenerator**: Configurable maze creation with seed support
- **Grid/Cell**: Data structures for maze representation
- **MazePath**: BFS-based shortest path finding
- **Type Hints**: Full type annotation for IDE support
- **Documentation**: Complete docstrings following PEP 257

## Bonuses

The project implements several advanced features beyond the mandatory requirements:

### Pathfinding Animation
- **Real-time Animation**: The shortest path from entry to exit is displayed with smooth step-by-step animation
- **Speed Control**: Users can choose between fast and slow animation speeds

### Interactive Color Schemes
- **Dynamic Color Rotation**: Four different color schemes for maze walls (default, green, orange, yellow, blue)
- **Live Updates**: Colors can be changed instantly without regenerating the maze
- **Accessibility**: Different colors help with visual navigation and debugging

### Imperfect Maze Generation
- **Loop Creation**: When PERFECT=False, random wall removals create multiple paths

## Team and Project Management

### Team Roles

- **ahamouda**: parsing, pathfinding algorithm (BFS), Display 42 pattern, pathfinding animation and other bonuses
- **aouchaou**: Maze generation algorithm (DFS), display system, output file, code reusability

### What Worked Well

- Early focus on type hints improved code quality
- Regular code reviews caught issues early
- Comprehensive testing prevented runtime errors

### Tools Used

- **Version Control**: Git for source control
- **Code Quality**: flake8 for style, mypy for type checking
- **Build System**: Makefile for automation
- **Packaging**: Python build tools for distribution
- **Testing**: Manual testing with various configurations
- **Documentation**: Markdown for README, docstrings for code
