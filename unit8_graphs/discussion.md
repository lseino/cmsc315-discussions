# Unit 8 Discussion: Graph Traversal in a Streaming Platform

GitHub repository: https://github.com/lseino/cmsc315-discussions/tree/main/unit8_graphs

I implemented an undirected adjacency-list graph in Python for a streaming recommendation system. Content titles were vertices, while shared genre, cast, or viewer-preference relationships were edges. Each connection was stored in both directions. I implemented breadth-first search with a FIFO queue and depth-first search with recursion. Both traversals used a visited set to prevent cycles from repeatedly processing the same title.

Traversal begins at a selected vertex and follows its edges to reachable neighbors. BFS explores every immediate neighbor before moving farther away. For example, a streaming service could use BFS to recommend movies watched by a user's direct friends before considering content connected through friends-of-friends. BFS is preferred when the fewest edges or relationship levels matter because it discovers vertices in increasing distance from the start.

DFS follows one path as deeply as possible before backtracking. It is useful for exploring a complete genre cluster, following a chain of related niche content, or checking connectivity when the shortest relationship is unnecessary. DFS may also use less frontier storage on some narrow graphs, although recursive DFS can encounter recursion-depth limits on extremely deep graphs.

The hardest part was preventing duplicate work in an undirected graph, where every edge creates an immediate route back to the previous vertex. I marked vertices as visited before enqueueing or recursively visiting them. I also tested unknown titles, disconnected content, cycles, duplicate edges, and a valid self-path. These cases ensured that the implementation remained predictable and safe beyond the normal connected example.
