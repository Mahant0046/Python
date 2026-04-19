"""
Graphs Data Structures
=======================

Non-linear data structures consisting of nodes (vertices) and edges.
Used to represent relationships between objects.
"""

class Graph:
    """Graph implementation using adjacency list."""
    
    def __init__(self, directed=False):
        self.graph = {}
        self.directed = directed
    
    def add_vertex(self, vertex):
        """Add a vertex to the graph."""
        if vertex not in self.graph:
            self.graph[vertex] = []
            print(f"Added vertex: {vertex}")
    
    def add_edge(self, vertex1, vertex2):
        """Add an edge between two vertices."""
        if vertex1 not in self.graph:
            self.add_vertex(vertex1)
        if vertex2 not in self.graph:
            self.add_vertex(vertex2)
        
        self.graph[vertex1].append(vertex2)
        if not self.directed:
            self.graph[vertex2].append(vertex1)
        
        edge_type = "directed" if self.directed else "undirected"
        print(f"Added {edge_type} edge: {vertex1} -> {vertex2}")
    
    def display(self):
        """Display the graph."""
        print("\nGraph structure:")
        for vertex, edges in self.graph.items():
            print(f"  {vertex}: {edges}")
    
    def bfs(self, start_vertex):
        """Breadth-First Search traversal."""
        visited = set()
        queue = [start_vertex]
        result = []
        
        while queue:
            vertex = queue.pop(0)
            if vertex not in visited:
                visited.add(vertex)
                result.append(vertex)
                queue.extend([v for v in self.graph[vertex] if v not in visited])
        
        return result
    
    def dfs(self, start_vertex):
        """Depth-First Search traversal."""
        visited = set()
        result = []
        
        def dfs_recursive(vertex):
            if vertex not in visited:
                visited.add(vertex)
                result.append(vertex)
                for neighbor in self.graph[vertex]:
                    dfs_recursive(neighbor)
        
        dfs_recursive(start_vertex)
        return result

# Real-world example: Social network
def social_network_demo():
    """Demonstrate social network graph."""
    print("=== Social Network Demo ===")
    social_graph = Graph(directed=False)
    
    # Add people as vertices
    people = ["Alice", "Bob", "Charlie", "David", "Eve"]
    for person in people:
        social_graph.add_vertex(person)
    
    # Add friendships as edges
    social_graph.add_edge("Alice", "Bob")
    social_graph.add_edge("Alice", "Charlie")
    social_graph.add_edge("Bob", "David")
    social_graph.add_edge("Charlie", "David")
    social_graph.add_edge("David", "Eve")
    
    social_graph.display()
    
    # Find friends reachable from Alice
    print(f"BFS from Alice: {social_graph.bfs('Alice')}")
    print(f"DFS from Alice: {social_graph.dfs('Alice')}")

# Real-world example: Route planning
def route_planning_demo():
    """Demonstrate route planning using graph."""
    print("\n=== Route Planning Demo ===")
    city_graph = Graph(directed=True)
    
    # Add cities
    cities = ["New York", "Boston", "Chicago", "Denver", "Los Angeles"]
    for city in cities:
        city_graph.add_vertex(city)
    
    # Add routes (directed edges)
    city_graph.add_edge("New York", "Boston")
    city_graph.add_edge("New York", "Chicago")
    city_graph.add_edge("Boston", "Chicago")
    city_graph.add_edge("Chicago", "Denver")
    city_graph.add_edge("Denver", "Los Angeles")
    
    city_graph.display()
    
    # Find reachable cities from New York
    print(f"Cities reachable from New York: {city_graph.bfs('New York')}")

if __name__ == "__main__":
    social_network_demo()
    route_planning_demo()
