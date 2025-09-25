CSA2001 - Project 1: Autonomous Delivery Agent
This project implements an autonomous agent that navigates a 2D grid city to deliver packages using various search algorithms. It can handle static environments with varying terrain costs and demonstrates a proof-of-concept for replanning around dynamic obstacles.

File Structure
main.py: The main command-line interface (CLI) to run the simulation.

search.py: Contains the implementations of the search algorithms (BFS, UCS, A*).

grid.py: Defines the Grid class for loading and managing the city map.

maps/: A directory containing map files.

small.txt: A small, simple map.

medium.txt: A map with more complex obstacles.

large.txt: A large, maze-like map for performance testing.

dynamic.txt: A map designed for testing the replanning feature.

README.md: This file.

report.md: The project analysis report.

Map File Format
The grid maps are simple text files with the following characters:

S: Start position (cost = 1)

G: Goal position (cost = 1)

.: Normal terrain (cost = 1)

#: Static obstacle (wall), impassable.

2-9: High-cost terrain (e.g., mud, hills). Movement cost equals the digit.

X: Used during simulation to visualize a dynamic obstacle.

Dependencies
This project uses only the standard Python 3 library. No external packages are required.

Python 3.6+

How to Run
The program is run from the command line. You must provide the map file, the algorithm to use, and the start/goal coordinates.

Basic Syntax
python main.py <map_file> <algorithm> <start_x> <start_y> <goal_x> <goal_y> [--replanning]

Arguments
map_file: Path to the map file (e.g., maps/small.txt).

algorithm: The search algorithm to use. Choices: bfs, ucs, astar.

start_x, start_y: The starting coordinates of the agent.

goal_x, goal_y: The destination coordinates.

--replanning (optional): An optional flag to enable the dynamic obstacle and replanning simulation.

Examples
*1. Run A on the small map:**
(Start at (1,1), Goal at (8,4))

python main.py maps/small.txt astar 1 1 8 4

2. Run UCS on the medium map:
(Start at (1,1), Goal at (18,10))

python main.py maps/medium.txt ucs 1 1 18 10

3. Demonstrate Dynamic Replanning:
This command will run A*, find a path, and then simulate movement. Halfway through, a dynamic obstacle will appear on the agent's path, forcing it to replan.
(Start at (1,1), Goal at (13,7))

python main.py maps/dynamic.txt astar 1 1 13 7 --replanning

Expected Output
The program will first print the loaded map. Then, it will output the results of the initial plan, including the path found, its total cost, the number of nodes expanded by the search algorithm, and the time taken.

If --replanning is enabled, it will then simulate the agent's movement step-by-step and log when a dynamic obstacle appears and a replan is triggered.

Git and Reproducibility
It is highly encouraged to manage this source code using Git.

# Initialize a new git repository
git init
git add .
git commit -m "Initial commit of autonomous agent project"

The code is designed to be deterministic. Running the same command with the same inputs will always produce the identical output in terms of path, cost, and nodes expanded. Runtimes may vary slightly due to system load.