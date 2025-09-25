import heapq

def solve(grid, start, goal, algorithm):
    """
    Dispatcher function to call the appropriate search algorithm.

    Args:
        grid (Grid): The map environment.
        start (tuple): The starting (x, y) coordinates.
        goal (tuple): The goal (x, y) coordinates.
        algorithm (str): The name of the algorithm to use ('bfs', 'ucs', 'astar').

    Returns:
        A tuple (path, cost, nodes_expanded) or (None, 0, nodes_expanded) if no path is found.
    """
    if algorithm == 'bfs':
        return breadth_first_search(grid, start, goal)
    elif algorithm == 'ucs':
        return uniform_cost_search(grid, start, goal)
    elif algorithm == 'astar':
        return a_star_search(grid, start, goal)
    else:
        raise ValueError("Unknown algorithm specified.")

def reconstruct_path(came_from, current):
    """
    Reconstructs the path from the goal back to the start.

    Args:
        came_from (dict): A dictionary mapping each node to the node it came from.
        current (tuple): The goal node.

    Returns:
        list: The path from start to goal as a list of coordinates.
    """
    path = []
    # Loop backwards from the goal to the start. The start node's predecessor is None.
    while current is not None:
        path.append(current)
        current = came_from.get(current)
    return path[::-1] # Reverse the path to get it from start -> goal

def breadth_first_search(grid, start, goal):
    """
    Breadth-First Search (BFS) algorithm.
    Finds the shortest path in terms of number of steps, ignoring costs.
    """
    frontier = [start]
    came_from = {start: None}
    nodes_expanded = 0

    while frontier:
        nodes_expanded += 1
        current = frontier.pop(0)

        if current == goal:
            path = reconstruct_path(came_from, current)
            # In BFS, cost is simply the number of edges (path length - 1)
            cost = len(path) - 1
            return path, cost, nodes_expanded

        for neighbor in grid.get_neighbors(current[0], current[1]):
            if neighbor not in came_from:
                frontier.append(neighbor)
                came_from[neighbor] = current

    return None, 0, nodes_expanded

def uniform_cost_search(grid, start, goal):
    """
    Uniform-Cost Search (UCS) algorithm.
    Finds the path with the lowest total movement cost.
    """
    # Priority queue stores (cost, node)
    frontier = [(0, start)]
    came_from = {start: None}
    cost_so_far = {start: 0}
    nodes_expanded = 0

    while frontier:
        nodes_expanded += 1
        current_cost, current = heapq.heappop(frontier)

        if current == goal:
            path = reconstruct_path(came_from, current)
            return path, cost_so_far[goal], nodes_expanded

        for neighbor in grid.get_neighbors(current[0], current[1]):
            new_cost = cost_so_far[current] + grid.get_cost(neighbor[0], neighbor[1])
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                priority = new_cost
                heapq.heappush(frontier, (priority, neighbor))
                came_from[neighbor] = current

    return None, 0, nodes_expanded

def manhattan_distance(a, b):
    """
    Calculate the Manhattan distance between two points (admissible heuristic).
    """
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_star_search(grid, start, goal):
    """
    A* Search algorithm.
    Uses a heuristic (Manhattan distance) to find the lowest cost path more efficiently.
    """
    # Priority queue stores (priority, node) where priority = cost + heuristic
    frontier = [(0, start)]
    came_from = {start: None}
    cost_so_far = {start: 0}
    nodes_expanded = 0

    while frontier:
        nodes_expanded += 1
        _, current = heapq.heappop(frontier)

        if current == goal:
            path = reconstruct_path(came_from, current)
            return path, cost_so_far[goal], nodes_expanded

        for neighbor in grid.get_neighbors(current[0], current[1]):
            new_cost = cost_so_far[current] + grid.get_cost(neighbor[0], neighbor[1])
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                priority = new_cost + manhattan_distance(neighbor, goal)
                heapq.heappush(frontier, (priority, neighbor))
                came_from[neighbor] = current

    return None, 0, nodes_expanded