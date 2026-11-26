# 09. Graphs: Representations & Algorithms (DSA 1 Module 5 + DSA 2 Modules IV & V)

## 1. Graph Terminology & Representations (DSA 2 — Module IV)
A graph $G = (V, E)$ consists of $V$ vertices (nodes) and $E$ edges (connections).
- **Directed (Digraph)** vs. **Undirected** (two-way edge).
- **Weighted** vs. **Unweighted**.
- **Sparse Graph** ($|E| \approx |V|$) vs. **Dense Graph** ($|E| \approx |V|^2$).
- **DAG**: Directed Acyclic Graph (directed with zero cycles—used for dependencies/scheduling).

### Adjacency Matrix vs. Adjacency List vs. Edge List
| Metric | Adjacency Matrix (`V x V`) | Adjacency List (`V` lists) | Edge List (`(u, v, w)`) |
|---|---|---|---|
| **Space** | $\Theta(V^2)$ | $\Theta(V + E)$ | $\Theta(E)$ |
| **Check if edge `(u, v)` exists** | **$O(1)$** | $O(\text{deg}(u))$ | $O(E)$ |
| **Iterate all neighbors of `u`** | $\Theta(V)$ (even if `u` has 1 neighbor!) | **$O(\text{deg}(u))$** | $O(E)$ |
| **Best when** | Dense graphs ($E \approx V^2$), Floyd-Warshall | Sparse real-world graphs, BFS/DFS/Dijkstra | Kruskal's MST, Bellman-Ford |

---

## 2. Graph Traversals: BFS & DFS (DSA 1 Module 5 + DSA 2 Module V)

### 2.1 Breadth-First Search (BFS) — Uses a **Queue**
- **Mental Model**: Ripples expanding outward in a pond—visits distance `1` neighbors, then distance `2`, then distance `3`...
- **Time**: $O(V + E)$ (with Adjacency List), **Space**: $O(V)$.
- **Superpower**: Automatically finds the **Shortest Path (fewest edges)** in any **Unweighted Graph**!
- **Crucial Bug to Avoid**: Mark `visited.add(nxt)` **WHEN ENQUEUING** (not when popping!), otherwise the same node gets pushed into the queue multiple times!

### 2.2 Depth-First Search (DFS) — Uses a **Stack / Recursion**
- **Mental Model**: Exploring a maze by following one hallway as deep as possible until hitting a dead end, then backtracking.
- **Time**: $O(V + E)$, **Space**: $O(V)$ recursion stack.
- **Superpowers**:
  1. **Connected Components**: Loop over every vertex `v`; if unvisited, launch BFS/DFS and increment `components += 1`.
  2. **Cycle Detection**:
     - *Undirected Graph*: A cycle exists if DFS sees an already-visited neighbor that is **NOT** its immediate `parent`!
     - *Directed Graph*: Need **3 states** (`0 = unvisited`, `1 = visiting / in current recursion path`, `2 = completely finished`)! Seeing a `1` (back-edge) proves a cycle. *(A `2` is just a cross/forward edge—NOT a cycle!)*
  3. **Topological Sort (Only on a DAG!)**:
     - **Kahn's Algorithm (BFS + In-Degrees)**: Enqueue all vertices with `in_degree == 0`; pop `u`, decrement neighbors' `in_degree`, enqueue if `0`. *(Bonus: if count of popped nodes $< V$, the graph has a cycle!)*
     - **DFS Post-Order**: Push `u` onto a stack *after* all its neighbors finish, then reverse the stack!

---

## 3. Shortest Path Algorithms

### 3.1 Dijkstra's Algorithm (Greedy + Min-Heap)
**Goal**: Single-Source Shortest Path for graphs with **non-negative edge weights ($w \ge 0$)**.
- **How it works**:
  1. `dist[src] = 0`, all others `= inf`. Push `(0, src)` into a Min-Heap.
  2. Pop `(d, u)` with minimum distance. **Lazy Deletion Check**: `if d > dist[u]: continue` (stale heap entry!).
  3. **Relax** all outgoing edges `(u, v, w)`: if `dist[u] + w < dist[v]`, update `dist[v]` and push `(dist[v], v)`.
- **Complexity**: $O((V + E) \log V)$ with Min-Heap ($O(V^2)$ with array on dense graphs).
- **Why does Dijkstra FAIL with negative edge weights?**
  - Dijkstra greedily locks in `dist[u]` as final the moment `u` is popped, assuming future paths can only *add* $\ge 0$ weight. A negative edge downstream can later make an already-popped node shorter!

### 3.2 Bellman-Ford Algorithm (Dynamic Programming / Edge Relaxation)
**Goal**: Single-Source Shortest Path that **handles negative edge weights AND detects negative weight cycles**!
- **How it works**:
  1. `dist[src] = 0`, all others `= inf`.
  2. Repeat **$V - 1$ times**: loop over **every** edge `(u, v, w)` and relax (`if dist[u] != inf and dist[u] + w < dist[v]: dist[v] = dist[u] + w`).
     - *Why $V - 1$ passes?* Any simple shortest path has at most $V - 1$ edges! Iteration $k$ guarantees shortest paths using $\le k$ edges are finalized.
  3. **Negative Cycle Detection (Pass $V$)**: Loop over all edges one more time! If *any* edge can **still** relax (`dist[u] + w < dist[v]`), a **Negative Weight Cycle** exists (reachable from `src`), so shortest path is $-\infty$!
- **Complexity**: Time **$O(V \cdot E)$**, Space $O(V)$.

| Feature | BFS | Dijkstra | Bellman-Ford |
|---|---|---|---|
| **Edge weights** | Unweighted ($w=1$) | Non-negative ($w \ge 0$) | Any (including negative!) |
| **Detects negative cycles?** | N/A | No (wrong answers!) | **Yes!** |
| **Time complexity** | $O(V + E)$ | $O((V + E) \log V)$ | $O(V \cdot E)$ |

---

## 4. Minimum Spanning Tree (MST) — Undirected Weighted Connected Graphs
A **Spanning Tree** connects all $V$ vertices with exactly **$V - 1$ edges** and **no cycles**. An **MST** has the minimum possible sum of edge weights.

### 4.1 Prim's Algorithm (Vertex-Centric, Like Dijkstra!)
- **Mental Model**: Grow one connected tree like an oil spill starting from any vertex!
- **How it works**: Min-heap stores `(edge_weight, vertex)`. Pop cheapest vertex not yet in MST, add its weight, push edges to unvisited neighbors.
- **Complexity**: $O((V + E) \log V)$ with Min-Heap ($O(V^2)$ array for dense graphs).
- **Crucial Difference vs. Dijkstra**: Dijkstra puts **total distance from `src`** (`dist[u] + w`) into the heap; Prim puts **only the single connecting edge weight `w`** into the heap!

### 4.2 Kruskal's Algorithm (Edge-Centric + Disjoint Set / Union-Find!)
- **How it works**:
  1. Sort **all edges** in ascending order of weight: $O(E \log E)$.
  2. Iterate through edges `(u, v, w)`: if `find(u) != find(v)` (they aren't connected yet, so adding `(u, v)` won't form a cycle!), `union(u, v)` and add `w` to MST!
  3. Stop once $V - 1$ edges are added.
- **Disjoint Set Union (DSU / Union-Find)**:
  - **Path Compression** in `find(x)`: points every visited node directly to the root (`parent[x] = find(parent[x])`).
  - **Union by Rank/Size**: always attach the shorter/smaller tree under the taller/larger root.
  - Combined time per DSU op = **$O(\alpha(V)) \approx O(1)$** (Inverse Ackermann function, $\le 4$ for any realistic $V$!).
- **Kruskal Total Complexity**: $O(E \log E)$.

### Prim's vs. Kruskal's vs. Shortest Path
- **Kruskal's vs Prim's**: Kruskal shines on **sparse** graphs (or pre-sorted edge lists); Prim shines on **dense** graphs ($O(V^2)$ with matrix).
- **MST $\ne$ Shortest Path Tree!** Connecting all cities with the cheapest total fiber cable (MST) does *not* guarantee the shortest route from City A to City B (SPT). *(Classic example: triangle `A-B=5, B-C=5, A-C=8` — MST picks `A-B` + `B-C` = `10` total, so `A->C` through MST costs `10`, whereas shortest path `A->C` directly is `8`!)*

---

## 5. Classic Graph Problems
1. **Number of Islands**: Grid DFS/BFS counting connected components of `'1'`s.
2. **Course Schedule I & II**: Directed cycle detection + Topological Sort (Kahn's).
3. **Network Delay Time**: Standard Dijkstra's from `k`; answer = `max(dist.values())`.
4. **Cheapest Flights Within $K$ Stops**: Bellman-Ford stopped after $K + 1$ passes (using a snapshot `prev_dist` per pass)!
5. **Redundant Connection**: Union-Find—the first edge where `find(u) == find(v)` creates the cycle!

---

## 6. Viva Questions
1. **Q: Why does a spanning tree of $V$ vertices always have $V - 1$ edges?**
   - **A**: $< V - 1$ edges leaves it disconnected; $> V - 1$ edges forces at least one cycle.
2. **Q: Can Dijkstra run on a graph with a negative cycle?**
   - **A**: No! Even a single negative edge (without a cycle) can make Dijkstra give wrong answers. Use Bellman-Ford.
3. **Q: What is the difference between a Tree and a Graph?**
   - **A**: Every tree is a special graph: **connected and acyclic** (with $E = V - 1$).
