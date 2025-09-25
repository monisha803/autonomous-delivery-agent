Guide for Demo Screenshots
This guide provides a sequence of steps and terminal commands to generate screenshots for a short demo, focusing on the dynamic replanning capability.

Step 1: Run the Initial Plan
Execute the main.py script with the --replanning flag on the dynamic.txt map. This will compute the first plan and print it.

Command:

python main.py maps/dynamic.txt astar 1 1 13 7 --replanning

Screenshot 1: Initial Plan Computed
Capture the terminal output showing the loaded map and the "Initial Plan Results". This establishes the agent's original intended path.

Caption: The agent computes an optimal initial path from (1,1) to (13,7) using A search.*

Step 2: Obstacle Appears and Replanning is Triggered
The script will pause and then continue, simulating the agent's movement. It will then print a log that a dynamic obstacle has appeared and that the agent is replanning.

Screenshot 2: Replanning Log
Capture the terminal output at the moment it prints:
! DYNAMIC OBSTACLE APPEARS at (7, 4) !
... followed by the map visualization with the 'X' and the "Replanning Results".

Caption: Halfway through its journey, a dynamic obstacle (X) appears at (7,4), blocking the path. The agent detects this and initiates a replan from its current position (6,4).

Step 3: Following the New Path
The script will continue executing, showing the agent following the newly computed path to the destination.

Screenshot 3: Reaching the Goal
Capture the final output messages where the agent takes its last few steps along the new path and the final confirmation message is printed.

Caption: The agent successfully follows the new path, navigates around the obstacle, and reaches the goal at (13,7).

This sequence of three screenshots clearly and concisely demonstrates the agent's ability to adapt to a changing environment, fulfilling the demo requirement.