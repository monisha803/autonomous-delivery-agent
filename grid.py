class Grid:
    """
    Represents the 2D grid city environment.
    Handles loading map data, storing obstacles, and providing neighbor information.
    """
    def __init__(self, filename):
        """
        Initializes the grid by loading a map from a file.
        
        Map format:
        . - Normal terrain (cost 1)
        # - Static obstacle (impassable)
        S - Start position (cost 1)
        G - Goal position (cost 1)
        2-9 - High-cost terrain
        """
        self.static_obstacles = set()
        self.dynamic_obstacles = set()
        self.costs = {}
        with open(filename, 'r') as f:
            lines = f.readlines()
        
        self.height = len(lines)
        self.width = len(lines[0].strip())

        for y, line in enumerate(lines):
            for x, char in enumerate(line.strip()):
                pos = (x, y)
                if char == '#':
                    self.static_obstacles.add(pos)
                    self.costs[pos] = float('inf')
                elif char.isdigit():
                    self.costs[pos] = int(char)
                else: # '.', 'S', 'G'
                    self.costs[pos] = 1

    def is_valid(self, x, y):
        """Check if a cell is within bounds and not an obstacle."""
        pos = (x, y)
        return (0 <= x < self.width and
                0 <= y < self.height and
                pos not in self.static_obstacles and
                pos not in self.dynamic_obstacles)

    def get_cost(self, x, y):
        """Get the movement cost of a cell."""
        return self.costs.get((x, y), 1)

    def get_neighbors(self, x, y):
        """
        Get valid 4-connected neighbors for a given cell.
        """
        neighbors = []
        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]: # Up, Down, Right, Left
            nx, ny = x + dx, y + dy
            if self.is_valid(nx, ny):
                neighbors.append((nx, ny))
        return neighbors
        
    def add_dynamic_obstacle(self, pos):
        """Adds a temporary, dynamic obstacle to the grid."""
        self.dynamic_obstacles.add(pos)
        print(f"DEBUG: Added dynamic obstacle at {pos}. Current dynamic set: {self.dynamic_obstacles}")

    def display(self):
        """Prints a text representation of the grid."""
        print("-" * (self.width + 2))
        for y in range(self.height):
            row = "|"
            for x in range(self.width):
                pos = (x, y)
                if pos in self.static_obstacles:
                    row += '#'
                elif pos in self.dynamic_obstacles:
                    row += 'X' # Mark for dynamic obstacle
                else:
                    cost = self.get_cost(x, y)
                    if cost > 1:
                        row += str(cost)
                    else:
                        row += '.'
            row += "|"
            print(row)
        print("-" * (self.width + 2))