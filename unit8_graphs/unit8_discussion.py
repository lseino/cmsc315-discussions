"""
===========================================================
UNIT 8 DISCUSSION: IMPLEMENTING GRAPHS IN PYTHON
===========================================================

This program models relationships among streaming content with an
undirected adjacency-list graph. It demonstrates breadth-first search
(BFS), depth-first search (DFS), route checking, and edge cases.
"""

from collections import deque


class RecommendationGraph:
    """Store content titles and their relationships in an adjacency list."""

    def __init__(self):
        # TODO (Student): Create an empty adjacency-list graph.
        self.graph = {}

    def add_content(self, title):
        """Add one title without replacing any relationships it already has."""
        # TODO (Student): Add a vertex with an empty neighbor list.
        if title is not None:
            self.graph.setdefault(title, [])

    def add_connection(self, first, second):
        """Add one undirected relationship between two content titles."""
        # TODO (Student): Ensure both vertices exist and connect both directions.
        if first is None or second is None:
            return

        self.add_content(first)
        self.add_content(second)

        # Lists preserve deterministic traversal order for readable output.
        # Membership checks prevent repeated edges from creating duplicates.
        if second not in self.graph[first]:
            self.graph[first].append(second)
        if first not in self.graph[second]:
            self.graph[second].append(first)

    def breadth_first_search(self, start):
        """Return vertices in BFS order, or an empty list for an unknown start."""
        # TODO (Student): Implement BFS with a queue and visited set.
        if start not in self.graph:
            return []

        traversal = []
        visited = {start}
        queue = deque([start])

        while queue:
            current = queue.popleft()
            traversal.append(current)

            # Mark a neighbor when it is queued so cycles cannot enqueue it again.
            for neighbor in self.graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return traversal

    def depth_first_search(self, start):
        """Return vertices in recursive DFS order, or [] for an unknown start."""
        # TODO (Student): Implement DFS with recursion and a visited set.
        if start not in self.graph:
            return []

        traversal = []
        visited = set()

        def visit(current):
            visited.add(current)
            traversal.append(current)

            # DFS follows one unvisited recommendation chain before backtracking.
            for neighbor in self.graph[current]:
                if neighbor not in visited:
                    visit(neighbor)

        visit(start)
        return traversal

    def has_path_bfs(self, start, goal):
        """Use BFS to report whether goal is reachable from start."""
        # TODO (Student): Handle unknown vertices and search for the goal.
        if start not in self.graph or goal not in self.graph:
            return False

        visited = {start}
        queue = deque([start])

        while queue:
            current = queue.popleft()
            if current == goal:
                return True

            for neighbor in self.graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return False


def main():
    """Build the example graph and demonstrate both traversal strategies."""
    recommendations = RecommendationGraph()

    # TODO (Student): Build a real-world graph with several relationships.
    recommendations.add_connection("Space Frontier", "Mars Colony")
    recommendations.add_connection("Space Frontier", "Orbital Rescue")
    recommendations.add_connection("Mars Colony", "Red Planet Mystery")
    recommendations.add_connection("Orbital Rescue", "Deep Sea Rescue")
    recommendations.add_connection("Red Planet Mystery", "Indie Cosmos")

    print("=== UNIT 8: STREAMING RECOMMENDATION GRAPH ===")
    print("Adjacency list:")
    for title, neighbors in recommendations.graph.items():
        print(f"  {title}: {neighbors}")

    # TODO (Student): Display and compare BFS and DFS traversal results.
    start = "Space Frontier"
    print(f"\nBFS from {start}: {recommendations.breadth_first_search(start)}")
    print(f"DFS from {start}: {recommendations.depth_first_search(start)}")
    print(
        "Route to Indie Cosmos: "
        f"{recommendations.has_path_bfs(start, 'Indie Cosmos')}"
    )

    # TODO (Student): Demonstrate important graph edge cases.
    recommendations.add_content("Standalone Documentary")
    print(
        "Self-path for Library-style edge case: "
        f"{recommendations.has_path_bfs(start, start)}"
    )
    print(
        "Path to disconnected title: "
        f"{recommendations.has_path_bfs(start, 'Standalone Documentary')}"
    )
    print(
        "Traversal from unknown title: "
        f"{recommendations.breadth_first_search('Unknown Title')}"
    )


if __name__ == "__main__":
    main()
