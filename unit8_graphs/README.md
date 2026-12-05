# Unit 8 Discussion: Implementing Graphs in Python

## Overview

I implemented an undirected recommendation graph using a Python dictionary of adjacency lists. Content titles were vertices, and shared genre, cast, or viewer-preference relationships were edges. I preserved the TODO prompts and added comments explaining vertex creation, two-way edges, traversal order, queues, recursion, and visited sets.

## Implementation

I created `RecommendationGraph` with methods for adding content, adding undirected connections, traversing with breadth-first search, traversing with depth-first search, and checking reachability with BFS. Duplicate edges were ignored, and traversal methods returned an empty list for an unknown starting title. The path method returned false when either endpoint was unknown and returned true when a valid start and goal were identical.

## Traversal Analysis

BFS used a FIFO `deque`, so it explored all immediate connections before moving to the next relationship level. DFS used recursion to follow one recommendation chain deeply before backtracking. Both methods used a visited set to avoid repeated work and infinite traversal around cycles. With V vertices and E edges, each traversal used O(V + E) time and O(V) auxiliary space in the worst case.

BFS was preferable for finding content through the fewest relationship levels, such as movies enjoyed by direct friends before friends-of-friends. DFS was useful for exploring a complete niche chain or determining structural connectivity when the shallowest relationship was not required.

## Edge Cases

I demonstrated a valid self-path, a disconnected title, an unknown starting title, cycles, and repeated connection prevention. These cases verified safe boundaries and predictable results.

## Discussion Reflection

I learned that BFS and DFS can visit the same connected component while producing different orders because they manage pending work differently. BFS's queue keeps earlier, shallower discoveries ahead of later ones, which makes it useful when relationship distance matters. DFS follows a branch until it cannot continue, which can reveal a narrow recommendation chain quickly and maps naturally to recursion. For a streaming platform, I would use BFS to recommend titles connected by the fewest preference relationships because those nearby results are likely to be more relevant. I would use DFS to analyze an entire genre cluster or find deeply connected niche content when the shortest path was not required. The visited set was essential in both implementations because an undirected graph immediately creates cycles: traveling from one title to a neighbor exposes a link back to the original title. Marking titles before enqueueing or recursing prevented duplicate processing. The most challenging part was maintaining deterministic traversal output while preventing duplicate edges, so I used ordered neighbor lists with membership checks. Testing unknown, disconnected, self-path, and cyclic cases showed that correct edge-case handling was as important as the normal traversal.

## Running the Program

```bash
python3 unit8_graphs/unit8_discussion.py
```

No external packages were required.
