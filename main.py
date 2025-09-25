import argparse
import time
import search
import grid

def main():
    """
    Main function to run the autonomous delivery agent simulation from the command line.
    Parses arguments for map file, algorithm, start/goal coordinates, and handles execution.
    """
    parser = argparse.ArgumentParser(description="Autonomous Delivery Agent Navigation")
    parser.add_argument("map_file", type=str, help="Path to the grid map file.")
    parser.add_argument("algorithm", type=str, choices=['bfs', 'ucs', 'astar'],
                        help="Search algorithm to use (bfs, ucs, astar).")
    parser.add_argument("start_x", type=int, help="Starting X coordinate.")
    parser.add_argument("start_y", type=int, help="Starting Y coordinate.")
    parser.add_argument("goal_x", type=int, help="Goal X coordinate.")
    parser.add_argument("goal_y", type=int, help="Goal Y coordinate.")
    parser.add_argument("--replanning", action='store_true',
                        help="Enable dynamic replanning simulation.")

    args = parser.parse_args()

    # --- Load Environment ---
    print(f"Loading map from {args.map_file}...")
    city_map = grid.Grid(args.map_file)
    start_node = (args.start_x, args.start_y)
    goal_node = (args.goal_x, args.goal_y)

    print(f"Agent starting at {start_node} with goal {goal_node}.")
    print(f"Using algorithm: {args.algorithm.upper()}")
    city_map.display()

    # --- Initial Plan ---
    start_time = time.time()
    path, cost, nodes_expanded = search.solve(city_map, start_node, goal_node, args.algorithm)
    end_time = time.time()

    if not path:
        print("\nNo path found to the destination!")
        return

    print("\n--- Initial Plan Results ---")
    print(f"Path: {path}")
    print(f"Total Cost: {cost}")
    print(f"Nodes Expanded: {nodes_expanded}")
    print(f"Time Taken: {end_time - start_time:.6f} seconds")

    # --- Dynamic Replanning Simulation ---
    if args.replanning:
        print("\n--- Simulating Agent Movement with Replanning ---")
        simulate_movement_with_replanning(city_map, path, goal_node, args.algorithm)


def simulate_movement_with_replanning(city_map, initial_path, goal_node, algorithm):
    """
    Simulates the agent moving along the path and introduces a dynamic obstacle.
    If the path is blocked, the agent replans from its current position.

    Args:
        city_map (Grid): The city environment.
        initial_path (list): The initially calculated path.
        goal_node (tuple): The final destination coordinates.
        algorithm (str): The search algorithm to use for replanning.
    """
    current_path = list(initial_path)
    current_pos_index = 0

    # Let the agent move a few steps before introducing an obstacle
    obstacle_intro_step = len(current_path) // 2
    if obstacle_intro_step < 2 and len(current_path) > 2:
        obstacle_intro_step = 2
    elif len(current_path) <= 2:
        print("Path too short to simulate dynamic obstacle. Simulation ends.")
        return


    while current_pos_index < len(current_path) - 1:
        current_node = current_path[current_pos_index]
        next_node = current_path[current_pos_index + 1]
        print(f"Step {current_pos_index + 1}: Agent moves from {current_node} to {next_node}")

        # Introduce the dynamic obstacle at the chosen step
        if current_pos_index == obstacle_intro_step - 1:
            obstacle_pos = current_path[current_pos_index + 1]
            # Ensure we don't block the goal itself
            if obstacle_pos != goal_node:
                print(f"\n! DYNAMIC OBSTACLE APPEARS at {obstacle_pos} !")
                city_map.add_dynamic_obstacle(obstacle_pos)
                city_map.display() # Show map with new obstacle

                # Check if the next step is now blocked
                if not city_map.is_valid(next_node[0], next_node[1]):
                    print(f"Path blocked at {next_node}. Agent needs to replan.")
                    
                    # --- Replanning ---
                    replanning_start_time = time.time()
                    new_path, new_cost, new_nodes_expanded = search.solve(
                        city_map, current_node, goal_node, algorithm
                    )
                    replanning_end_time = time.time()

                    if not new_path:
                        print("Replanning failed. No new path found.")
                        return

                    print("\n--- Replanning Results ---")
                    print(f"New Path from {current_node}: {new_path}")
                    print(f"New Path Cost: {new_cost}")
                    print(f"Nodes Expanded (Replanning): {new_nodes_expanded}")
                    print(f"Time Taken (Replanning): {replanning_end_time - replanning_start_time:.6f} seconds")

                    # Update the agent's path
                    # The new path starts from current_node, so we stitch it
                    # to the part of the old path that was already traversed.
                    current_path = current_path[:current_pos_index] + new_path
                    current_pos_index -= 1 # Decrement to re-evaluate from current_node
                else:
                    print("Dynamic obstacle did not block the immediate path. Continuing.")
            else:
                 print(f"Obstacle would block goal {obstacle_pos}, skipping.")


        current_pos_index += 1
        time.sleep(0.5)

    print("\nAgent has reached the destination.")


if __name__ == "__main__":
    main()