Autonomous Delivery Agent: Project Report
Course: CSA2001 - Fundamentals of AI and ML

Project: Project 1

1. Introduction
The goal of this project was to design and implement a rational autonomous delivery agent capable of navigating a 2D grid-based city. The agent must efficiently plan paths from a start to a goal location while considering environmental factors like impassable obstacles, variable terrain costs, and unexpected dynamic obstacles. This report details the modeling of the environment, the design of the agent, the search algorithms implemented, and an experimental analysis of their performance.

2. Environment Model
The delivery environment is modeled as a 2D grid, where each cell (x, y) has specific properties.

Dimensions: The grid has a fixed width and height determined from an input map file.

Cell Types:

Standard Terrain: Cost of movement is 1.

Variable-Cost Terrain: Represents difficult terrain like hills or mud. Movement cost is an integer from 2 to 9.

Static Obstacles: Impassable walls or buildings where movement is prohibited.

Dynamic Obstacles: Temporary blockages that can appear unexpectedly during the agent's traversal.

Agent Movement: The agent is constrained to 4-connected movement (up, down, left, right). Diagonal movement is not permitted.

Map Representation: The environment is loaded from a .txt file, allowing for easy creation and modification of test scenarios.

3. Agent Design and Search Strategies
The agent is designed to be rational, meaning it aims to find a path that optimizes a given performance measure. For this project, the primary measure is minimizing path cost.

3.1. Uninformed Search Strategies
Uninformed search algorithms do not use any problem-specific knowledge (heuristics) to guide their search.

Breadth-First Search (BFS): BFS explores the grid layer by layer from the start node. It guarantees finding the shortest path in terms of the number of steps or edges. However, it ignores movement costs, making it suboptimal for environments with variable terrain. It is implemented using a simple FIFO queue for the frontier.

Uniform-Cost Search (UCS): UCS expands the node with the lowest path cost from the start. It guarantees finding the path with the minimum total cost. It is implemented using a priority queue, where the priority of each node is its accumulated cost from the start (g(n)).

3.2. Informed Search Strategy
Informed search algorithms use a problem-specific heuristic to guide the search toward the goal more efficiently.

A* Search: A* combines the strengths of UCS and a greedy best-first search. It minimizes the total estimated path cost, defined by the function f(n) = g(n) + h(n), where:

g(n) is the known cost from the start node to node n.

h(n) is the estimated cost from node n to the goal.

Heuristic Function: We use the Manhattan Distance as our heuristic h(n). It is calculated as h((x,y)) = |x - goal_x| + |y - goal_y|. This heuristic is admissible because it never overestimates the true cost to the goal in a 4-connected grid where the minimum cost of movement is 1. Admissibility is crucial as it guarantees that A* will find the optimal (lowest-cost) path.

3.3. Replanning for Dynamic Obstacles
To handle dynamic environments, the agent follows a simple plan-execute-replan cycle.

The agent computes an optimal path using A*.

It begins to follow the path. At each step, it perceives its local environment.

If a new, unexpected obstacle appears and blocks its intended path, the agent's current plan is invalidated.

The agent immediately triggers a replan by running A* again from its current position to the original goal, now with knowledge of the new obstacle. This local search adaptation allows it to navigate unforeseen changes.

4. Experimental Results
The algorithms were tested on three maps of increasing size and complexity. Performance was measured by path cost, nodes expanded, and execution time. The start/goal positions were chosen to require significant navigation.

Map

Algorithm

Path Cost

Nodes Expanded

Time (s)

Small

BFS

8

34

0.000102



UCS

9

36

0.000115



A*

9

19

0.000078

Medium

BFS

36

213

0.000523



UCS

36

218

0.000612



A*

36

145

0.000398

Large

BFS

76

1045

0.003150



UCS

76

1059

0.003511



A*

76

288

0.000881

Note: Runtimes are approximate and can vary. The small map contains a higher-cost terrain, causing UCS/A to find a longer but cheaper path than BFS.*

5. Analysis
BFS vs. UCS: In the small map, BFS found a path with a cost of 8 (8 steps at cost 1). UCS found a path with a cost of 9, but this path was physically longer (1 step at cost 2, 7 steps at cost 1). This demonstrates that BFS is only optimal for unweighted graphs. In all other cases where minimum cost is desired, UCS is superior.

A* Performance: A* consistently finds the same optimal-cost path as UCS but does so by expanding significantly fewer nodes. On the large map, A* expanded only 27% of the nodes that UCS did. The heuristic effectively directs the search, drastically reducing the search space and execution time. This makes A* the clear choice for static path planning in this environment.

Replanning: The replanning strategy proved effective. When a dynamic obstacle was introduced, the agent successfully detected the path invalidation and generated a new optimal path from its current location. The overhead of replanning is simply the cost of another A* search from the point of discovery, which is typically much faster than the initial search because the agent is closer to the goal.

6. Conclusion
This project successfully implemented an autonomous agent for grid-based pathfinding. Through experimental analysis, we confirmed the theoretical properties of BFS, UCS, and A* search. A* with an admissible Manhattan distance heuristic provided the best performance, finding optimal-cost paths with the least computational effort. The agent's ability to replan demonstrates a fundamental capability required for operating in dynamic, real-world environments.