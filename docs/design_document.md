# Algorithm Design Document: Range Sum Query Engine

## 1. Problem Definition
A utility-meter analysis system stores a sequence of $N$ daily meter readings `arr[0..N-1]`. Users and automated reports need to:
1. **Range-Sum Query `query(l, r)`**: Find the total consumption between day `l` and day `r` (inclusive, 0-based).
2. **Point Update `update(idx, val)`**: Correct or update the reading on day `idx` to `val`.

We want to compare four approaches:
1. **Brute Force** (naive array scan)
2. **Prefix Sum** (static baseline, rebuilds on update)
3. **Fenwick Tree / Binary Indexed Tree** (dynamic, compact)
4. **Segment Tree** (dynamic, general-purpose)

---

## 2. Input / Output Specification
- **Initialization**: An integer/float list `arr` of length $N \ge 0$.
- **`query(l, r)`**:
  - Input: `0 <= l <= r < N`
  - Output: $\sum_{i=l}^{r} \text{arr}[i]$
  - Raises `IndexError` if the range is invalid or `N == 0`.
- **`update(idx, val)`**:
  - Input: `0 <= idx < N`, numeric `val`
  - Output: None (updates `arr[idx] = val` in-place).
  - Raises `IndexError` if `idx` is out of bounds.

### Assumptions & Constraints
- Readings are 0-indexed in the public API.
- Values can be positive, zero, or negative (e.g., net-metering / solar feedback).
- All operations are synchronous and single-threaded.

### Success Criteria
- All 4 engines must return identical results on hand-worked examples, edge cases (empty, single element, negative values, repeated updates), and randomized differential tests against Brute Force.

---

## 3. Pseudocode & Correctness

### 3.1 Brute Force
```text
init(arr):
    A = copy(arr)

update(idx, val):
    A[idx] = val

query(l, r):
    sum = 0
    for i from l to r:
        sum = sum + A[i]
    return sum
```
**Correctness**: Directly sums the exact elements in `[l, r]`, so it is trivially correct and serves as our reference oracle.

### 3.2 Prefix Sum (Static Baseline)
```text
init(arr):
    A = copy(arr)
    pref = array of size N + 1, pref[0] = 0
    for i from 0 to N - 1:
        pref[i + 1] = pref[i] + A[i]

update(idx, val):
    A[idx] = val
    for i from idx to N - 1:
        pref[i + 1] = pref[i] + A[i]

query(l, r):
    return pref[r + 1] - pref[l]
```
**Correctness**: By induction, `pref[k]` holds $\sum_{i=0}^{k-1} A[i]$. Thus `pref[r + 1] - pref[l]` cancels out `0..l-1` and leaves `l..r`. Recomputing from `idx` onward restores this invariant after any update.

### 3.3 Fenwick Tree (Binary Indexed Tree)
Uses **1-based internal indexing** (`tree[1..N]`), where `tree[i]` stores the sum of a range of length `i & (-i)` ending at `i`.
```text
add(idx, delta):
    i = idx + 1
    while i <= N:
        tree[i] += delta
        i += (i & -i)

update(idx, val):
    delta = val - A[idx]
    A[idx] = val
    add(idx, delta)

prefix_sum(idx):
    res = 0, i = idx + 1
    while i > 0:
        res += tree[i]
        i -= (i & -i)
    return res

query(l, r):
    if l == 0: return prefix_sum(r)
    return prefix_sum(r) - prefix_sum(l - 1)
```
**Correctness**: Every integer $i$ can be decomposed into powers of 2. Clearing the lowest set bit (`i -= i & -i`) jumps to the previous disjoint block, so `prefix_sum(idx)` visits at most $\lfloor \log_2 N \rfloor + 1$ nodes and covers `[0..idx]` exactly once.

### 3.4 Segment Tree
Uses a binary tree stored in an array of size `4 * N` (1-based root at node `1`).
```text
build(node, start, end):
    if start == end:
        tree[node] = A[start]
        return
    mid = (start + end) // 2
    build(2*node, start, mid)
    build(2*node + 1, mid + 1, end)
    tree[node] = tree[2*node] + tree[2*node + 1]

query(node, start, end, l, r):
    if r < start or end < l: return 0
    if l <= start and end <= r: return tree[node]
    mid = (start + end) // 2
    return query(2*node, start, mid, l, r) + query(2*node + 1, mid + 1, end, l, r)
```
**Correctness**: Each node represents `[start, end]`. Leaves hold single elements; internal nodes hold the sum of their two children. Any `[l, r]` is partitioned into at most $O(\log N)$ disjoint covered segments.

---

## 4. Theoretical Complexity Comparison

| Approach | Preprocessing | Query | Update | Auxiliary Space |
|---|---|---|---|---|
| **Brute Force** | $O(N)$ (copy) | $O(N)$ | $O(1)$ | $O(N)$ |
| **Prefix Sum** | $O(N)$ | $O(1)$ | $O(N)$ | $O(N)$ |
| **Fenwick Tree** | $O(N \log N)$ (via `add`) | $O(\log N)$ | $O(\log N)$ | $O(N)$ |
| **Segment Tree** | $O(N)$ | $O(\log N)$ | $O(\log N)$ | $O(4N)$ |
