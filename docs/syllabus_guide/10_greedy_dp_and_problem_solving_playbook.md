# 10. Greedy, Dynamic Programming & Problem-Solving Playbook (DSA 1 — Module 6)

## 1. Greedy Algorithms

### Mental Model
At every step, make the **locally optimal choice** (grab what looks best *right now*) and **never backtrack or reconsider**.

### When Does Greedy Actually Work? (Two Required Proofs)
1. **Greedy Choice Property**: Choosing the best local option leads to *some* globally optimal solution.
2. **Optimal Substructure**: An optimal solution contains optimal solutions to its remaining subproblems.

> **Warning**: Greedy is **fast** ($O(n \log n)$ or $O(n)$), **but easily wrong**! Always try to build a **small counterexample** before trusting Greedy!

### Classic Greedy Works vs. Greedy Fails
- **Works — Activity Selection / Non-Overlapping Intervals**: Pick the meeting that **ends earliest** (`sort by end_time`)! Why? Finishing earliest leaves the maximum remaining time for future meetings. *(Sorting by start time or shortest duration FAILS!)*
- **Works — Fractional Knapsack**: Allowed to break items into fractions $\implies$ sort by **`value / weight` ratio** descending and greedily fill the bag!
- **Works — Huffman Coding**: Repeatedly merge the two lowest-frequency characters using a **Min-Heap** to build optimal prefix-free compression codes!
- **FAILS — 0/1 Knapsack**: Can't take fractions! Example: capacity `10`; items `(w=6, v=60)`, `(w=5, v=45)`, `(w=5, v=45)`. Greedy picks `6` (`v=60`), leaving 4 space unused; optimal takes both `5`s (`v=90`)! $\implies$ Needs **Dynamic Programming**.
- **FAILS — Coin Change (Arbitrary Coins)**: Coins `{1, 3, 4}`, target `6`. Greedy picks `4 + 1 + 1` (3 coins); optimal is `3 + 3` (2 coins)! $\implies$ Needs **Dynamic Programming**.

---

## 2. Dynamic Programming (DP)

### Mental Model: "Careful Brute Force + Caching"
If a recursive problem has:
1. **Optimal Substructure** (optimal answer built from subproblem answers), AND
2. **Overlapping Subproblems** (the recursion tree solves the exact same states over and over—like `fib(3)` inside `fib(5)`),
save every subproblem result so each state is computed **only once**!

### Top-Down (Memoization) vs. Bottom-Up (Tabulation)
| Feature | Top-Down (Memoization) | Bottom-Up (Tabulation) |
|---|---|---|
| **How written** | Recursion + `@lru_cache` / `memo` dict | Iterative `for` loops filling `dp[]` table |
| **Order** | Starts at target `n`, recurses down | Starts at base cases `0, 1...`, builds up to `n` |
| **Pros** | Only computes reachable states; easier to write | No recursion stack overflow; easy to space-optimize ($O(n) \to O(1)$)! |

### The 4-Step Framework to Solve ANY DP Problem
1. **Define State**: What does `dp[i]` (or `dp[i][j]`) mean in plain English?
2. **Write Transition (Recurrence)**: How does `dp[state]` depend on smaller states?
3. **Set Base Cases**: Smallest trivial states (`dp[0]`, empty string, 0 capacity).
4. **Check Iteration Order & Space Optimization**: Can `dp[i]` drop from a 2D/1D table down to 2 rows or 2 variables?

---

### Four Must-Know DP Families

#### Family 1: Linear 1D DP (Fibonacci / Climbing Stairs / House Robber)
- **House Robber**: Cannot rob two adjacent houses.
  - State: `dp[i]` = max money from houses `0..i`.
  - Transition: `dp[i] = max(dp[i-1], nums[i] + dp[i-2])` (skip `i` vs rob `i`).
  - Space-optimized to **2 variables** (`prev2, prev1`) in $O(n)$ time, $O(1)$ space!

#### Family 2: 0/1 Knapsack vs. Unbounded Knapsack
- **0/1 Knapsack** (each item used **at most once**):
  - `dp[i][w]` = max value using first `i` items with capacity `w`:
    `dp[i][w] = max(dp[i-1][w], val[i] + dp[i-1][w - wt[i]])`.
  - **Space-optimized 1D trap**: Loop `w` **BACKWARDS** (`W` down to `wt[i]`) so you don't reuse item `i` twice in the same round!
- **Unbounded Knapsack / Coin Change** (each coin used **unlimited times**):
  - Loop `w` **FORWARDS** (`coin` up to `amount`): `dp[a] = min(dp[a], 1 + dp[a - coin])`!

#### Family 3: Two-Sequence 2D DP (LCS & Edit Distance)
- **Longest Common Subsequence (LCS)** of `s1`, `s2`:
  - If `s1[i-1] == s2[j-1]`: `dp[i][j] = 1 + dp[i-1][j-1]`
  - Else: `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`
  - Time & Space: $O(m \cdot n)$ (space reducible to $O(\min(m, n))$).
- **Edit Distance (Levenshtein)**: Minimum insert/delete/replace operations to turn `s1` into `s2`:
  - Same char: `dp[i-1][j-1]`
  - Different char: `1 + min(dp[i-1][j] (delete), dp[i][j-1] (insert), dp[i-1][j-1] (replace))`.

#### Family 4: Subsequence DP — Longest Increasing Subsequence (LIS)
- $O(n^2)$ DP: `dp[i] = 1 + max(dp[j] for j < i if nums[j] < nums[i])`.
- $O(n \log n)$ Patience Sorting optimization: Maintain `tails` array + Binary Search (`bisect_left`).

---

## 3. Master Problem-Solving Playbook ("Which Tool Do I Pick?")

When you see an unseen problem in an exam or coding round, look for these signals:

| If the problem mentions... | Reach for... | Complexity Target |
|---|---|---|
| Sorted array / pairs / "in-place remove" | **Two Pointers** or **Binary Search** | $O(n)$ / $O(\log n)$ |
| "Minimize the maximum..." / "Maximize the minimum..." | **Binary Search on Answer** | $O(n \log(\text{range}))$ |
| Contiguous subarray/substring (fixed `k` or non-negative) | **Sliding Window** | $O(n)$ |
| Static range sums (`l..r`) | **Prefix Sum** | $O(1)$ query |
| Range updates (`[l..r] += v`) then final array | **Difference Array** | $O(Q + N)$ |
| Dynamic range sums + point updates | **Fenwick Tree** (or Segment Tree) | $O(\log n)$ |
| Dynamic range min/max/gcd OR range updates + queries | **Segment Tree** (with Lazy Prop) | $O(\log n)$ |
| Subarray sum = `K` (with negatives!) | **Prefix Sum + HashMap** | $O(n)$ |
| Maximum subarray sum | **Kadane's Algorithm** | $O(n)$ |
| Linked list cycle, middle, or `k`-th from end | **Fast & Slow Pointers** | $O(n)$ time, $O(1)$ space |
| "Next greater/smaller element", brackets, RPN | **Monotonic Stack / Stack** | $O(n)$ |
| Sliding window maximum / level-order | **Monotonic Deque / Queue** | $O(n)$ |
| "Top K", "Kth largest", "Merge K sorted", "Running median" | **Heap (Priority Queue)** | $O(n \log k)$ |
| Frequency count, fast pair lookup, grouping | **HashMap / HashSet** | $O(n)$ avg |
| Shortest path (unweighted graph) | **BFS** | $O(V + E)$ |
| Dependencies / ordering tasks (DAG) | **Topological Sort (Kahn's/DFS)** | $O(V + E)$ |
| Shortest path (non-negative weights) | **Dijkstra's** | $O((V + E) \log V)$ |
| Shortest path (negative weights / cycle check) | **Bellman-Ford** | $O(V \cdot E)$ |
| Connect all nodes with minimum total cost | **Kruskal's (DSU)** or **Prim's** | $O(E \log E)$ |
| Dynamic connectivity / merging groups | **Disjoint Set (Union-Find)** | $O(\alpha(n)) \approx O(1)$ |
| Optimal choice with overlapping subproblems | **Dynamic Programming** | Polynomial vs $O(2^n)$ |
| Disk / Database index with range queries | **B+ Tree** | $O(\log_m n)$ disk seeks |

---

## 4. Final Viva Questions (Greedy & DP)
1. **Q: Difference between Divide & Conquer and Dynamic Programming?**
   - **A**: Both split into subproblems, **but** Divide & Conquer solves *independent, non-overlapping* subproblems (like Merge Sort's two halves), whereas DP solves *overlapping* subproblems and caches them so they aren't recomputed!
2. **Q: Difference between Greedy and Dynamic Programming?**
   - **A**: Greedy makes *one* irrevocable choice per step without solving all subproblems; DP evaluates *all* valid choices via subproblem results and picks the global optimum.
3. **Q: Why does a recursive Fibonacci take $O(2^n)$, while memoized Fibonacci takes $O(n)$?**
   - **A**: Naive recursion recomputes `fib(k)` exponentially many times in a binary call tree. Memoization reduces distinct states to just `0..n` (each computed once in $O(1)$) $\implies O(n)$ time and space!
