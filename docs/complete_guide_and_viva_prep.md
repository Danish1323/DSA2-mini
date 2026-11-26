# Complete In-Depth Study Guide, Line-by-Line Code Walkthrough & Chart Mastery

This guide covers **every single concept** from the problem statement (`DSA MINI PROJECT PS.jpeg`), **every line of code** across all files in the repository, and **how to read and defend the Matplotlib charts** in a viva.

---

## Part 1: Every Concept in the Problem Statement (From Basics to Advanced)

### 1.1 The Real-World Scenario: Utility-Meter Analysis System
Imagine an electricity smart meter recording how many kilowatt-hours (kWh) a house used each day for $N$ days:
- Day 0: `10` kWh, Day 1: `20` kWh, Day 2: `30` kWh, Day 3: `40` kWh, Day 4: `50` kWh.
- **Range-Sum Query `query(l, r)`**: "How much total electricity was used from Day `l` to Day `r` inclusive?" (e.g., monthly bill from day 0 to day 29).
- **Point Update `update(idx, val)`**: "Wait—Day `idx` had a sensor glitch (or a solar net-metering adjustment); change Day `idx`'s reading to `val`."

> **Crucial PS Note**: The problem statement says *"Treat this as an algorithmic investigation rather than a product-development assignment"*. That means we are not building a web app or database—we are testing how different **data structures** scale as $N$ grows and as the **update-to-query ratio** changes.

### 1.2 Theoretical Complexity vs. Measured Performance
The PS asks us to *"Explain theoretical complexity and measured performance separately."*
- **Theoretical Complexity (Big-O)**: Counts abstract growth rate as $N \to \infty$, ignoring constant factors, hardware, and language overhead.
  - Example: Both Fenwick Tree and Segment Tree are $O(\log N)$ per operation theoretically.
- **Measured Performance (Wall-Clock Time & Memory)**: Real milliseconds (`perf_counter_ns`) and kilobytes (`tracemalloc`) on your actual Mac running Python 3.12.
  - Why do they differ? In Python, **recursion**, **function calls**, **array indexing**, and **allocating new Python `int` objects** add huge constant factors. That's why Fenwick Tree ($O(\log N)$ iterative bitwise loop) is **4–5× faster** than Segment Tree ($O(\log N)$ recursive calls) even though both have the *same* Big-O!

### 1.3 Indexing Conventions & Update Logic (Explicitly Asked in PS)
One of the trickiest parts of range-sum structures is how indices line up:

1. **Public API (All 4 engines)**: **0-based inclusive** `[0 .. N-1]`.
   - `query(0, 4)` means elements at indices `0, 1, 2, 3, 4`.
2. **Prefix Sum**: `arr` is `0..N-1`, `pref` is size `N + 1` (`0..N`).
   - `pref[0] = 0` (dummy sentinel so `query(0, r)` doesn't need an `if l == 0` special case!).
   - `pref[k]` = sum of the first `k` elements (`arr[0 .. k-1]`).
   - **Update logic**: Overwrite `arr[idx] = val`, then recompute `pref[idx+1 .. N]` sequentially.
3. **Fenwick Tree (BIT)**: Public API is 0-based, **internal `tree` is 1-based** (`1..N`).
   - Why 1-based? Because bitwise trick `i & (-i)` **fails at `i = 0`** (`0 & 0 = 0`, causing an infinite loop!). So we shift `i = idx + 1`.
   - **Update logic (Delta vs. Overwrite)**: A Fenwick Tree only supports **adding a difference (`delta`)**, NOT directly setting a new value! So to implement `update(idx, val)` (which *overwrites* day `idx`), we compute `diff = val - self.arr[idx]`, store `self.arr[idx] = val`, and add `diff` along the BIT path.
4. **Segment Tree**: Public `arr` is `0..N-1`, **internal `tree` is 1-based binary heap layout** (`node = 1` is root covering `[0, N-1]`).
   - Left child of `node` is `2 * node` covering `[start, mid]`.
   - Right child of `node` is `2 * node + 1` covering `[mid + 1, end]`.
   - **Why size `4 * N`?** If $N$ is not a power of 2 (e.g., $N = 5$), the tree isn't completely full at the bottom level. Padding to the next power of 2 ($2^{\lceil \log_2 N \rceil + 1}$) can take up to $4N - 1$ slots in the worst case ($N = 2^k + 1$). Allocating `4 * N` guarantees we never go out of bounds.
   - **Update logic**: Go down to the leaf for `idx`, overwrite `tree[node] = val`, and on the way back up recursion, recompute `tree[node] = tree[2*node] + tree[2*node+1]`.

### 1.4 The Bitwise Magic Behind Fenwick Tree (`i & (-i)`)
This is the #1 viva question for Fenwick Trees!

- **What is `-i` in binary?** Computers use **Two's Complement** to represent negative numbers: flip all bits of `i` and add `1`.
- **Example with `i = 6` (`0110` in binary)**:
  - Flip bits: `1001`
  - Add 1: `1010` (this is `-6`)
  - Now compute `i & (-i)`:
    ```text
      0110  (6)
    & 1010  (-6)
    ------
      0010  (2)  <-- Isolates the LOWEST SET BIT (LSB) of 6!
    ```
- **Analogy**: Think of Fenwick Tree like **currency denominations / nested folders**:
  - `tree[1]` (1 = `0001`, LSB = 1) stores 1 element: `[1..1]`
  - `tree[2]` (2 = `0010`, LSB = 2) stores 2 elements: `[1..2]`
  - `tree[3]` (3 = `0011`, LSB = 1) stores 1 element: `[3..3]`
  - `tree[4]` (4 = `0100`, LSB = 4) stores 4 elements: `[1..4]`
  - `tree[6]` (6 = `0110`, LSB = 2) stores 2 elements: `[5..6]`
  - `tree[8]` (8 = `1000`, LSB = 8) stores 8 elements: `[1..8]`
- **When querying `_prefix_sum(idx)` (`i -= i & (-i)`)**:
  - Want sum of `1..6`?
  - `res += tree[6]` (gives `[5..6]`), then `i = 6 - 2 = 4`.
  - `res += tree[4]` (gives `[1..4]`), then `i = 4 - 4 = 0` (stop!).
  - Result = `[5..6] + [1..4] = [1..6]` in just **2 additions**!
- **When updating `_add(idx, delta)` (`i += i & (-i)`)**:
  - Which folders contain index `5` (`0101`)?
  - `i = 5` (`0101`, LSB = 1) -> `tree[5]` (`[5..5]`), next `5 + 1 = 6`
  - `i = 6` (`0110`, LSB = 2) -> `tree[6]` (`[5..6]`), next `6 + 2 = 8`
  - `i = 8` (`1000`, LSB = 8) -> `tree[8]` (`[1..8]`), next `8 + 8 = 16` (stop if $N < 16$).
  - Every `tree[i]` that covers index 5 gets updated in at most $\lfloor \log_2 N \rfloor + 1$ steps!

---

## Part 2: Line-by-Line Code Walkthrough

### 2.1 `src/brute_force.py`
```python
1: class BruteForce:
2:     def __init__(self, arr):
3:         # keep a copy of the original array
4:         self.arr = list(arr)
5:         self.n = len(self.arr)
```
- **Lines 1–5**: Defines `BruteForce`. `list(arr)` makes a shallow copy so calling `update()` doesn't mutate the caller's input list (crucial when benchmarking 4 engines on the same input!). `self.n` caches length so we don't call `len()` repeatedly.

```python
7:     def update(self, idx, val):
8:         if idx < 0 or idx >= self.n:
9:             raise IndexError("Index out of range")
10:         self.arr[idx] = val
```
- **Lines 7–10**: Bounds check (`0 <= idx < n`). Notice Python normally allows negative indices like `arr[-1]`; we explicitly reject `idx < 0` so invalid inputs fail consistently across all 4 engines. Line 10 is an $O(1)$ array overwrite.

```python
12:     def query(self, l, r):
13:         if l < 0 or r >= self.n or l > r:
14:             raise IndexError("Invalid query range")
15:         total = 0
16:         for i in range(l, r + 1):
17:             total += self.arr[i]
18:         return total
```
- **Lines 12–18**: Validates `0 <= l <= r < n` (this also catches empty arrays since `self.n == 0` makes `r >= 0` always true). Loops from `l` to `r` inclusive (`r + 1` in Python's `range`) and sums each element: $O(r - l + 1)$, worst case $O(N)$.

---

### 2.2 `src/prefix_sum.py`
```python
1: class PrefixSum:
2:     def __init__(self, arr):
3:         self.arr = list(arr)
4:         self.n = len(self.arr)
5:         self.pref = [0] * (self.n + 1)
6:         self._build()
```
- **Lines 1–6**: Copies `arr`, creates `self.pref` of length `n + 1` initialized to zeros (`pref[0]` acts as the empty-prefix sum = `0`), and builds the prefix array in `_build()`.

```python
8:     def _build(self):
9:         # pref[i] stores sum of arr[0..i-1]
10:         self.pref[0] = 0
11:         for i in range(self.n):
12:             self.pref[i + 1] = self.pref[i] + self.arr[i]
```
- **Lines 8–12**: Runs in $O(N)$. For `arr = [10, 20, 30]`, `pref = [0, 10, 30, 60]`.

```python
14:     def update(self, idx, val):
15:         if idx < 0 or idx >= self.n:
16:             raise IndexError("Index out of range")
17:         self.arr[idx] = val
18:         # static prefix sum has to rebuild from idx onwards (or full array)
19:         for i in range(idx, self.n):
20:             self.pref[i + 1] = self.pref[i] + self.arr[i]
```
- **Lines 14–20**: Validates `idx`, updates `self.arr[idx]`, and rebuilds `pref` from `idx` to `n - 1`. Indices `0..idx` in `pref` didn't change, so starting at `idx` avoids redundant work, though worst case (`idx = 0`) is still $O(N)$.

```python
22:     def query(self, l, r):
23:         if l < 0 or r >= self.n or l > r:
24:             raise IndexError("Invalid query range")
25:         return self.pref[r + 1] - self.pref[l]
```
- **Lines 22–25**: Validates range and returns `pref[r + 1] - pref[l]` in $O(1)$ time (just 1 subtraction!). Example: `query(1, 3)` on `[10, 20, 30, 40, 50]` -> `pref[4] - pref[1] = 100 - 10 = 90`.

---

### 2.3 `src/fenwick_tree.py`
```python
1: class FenwickTree:
2:     def __init__(self, arr):
3:         self.arr = list(arr)
4:         self.n = len(self.arr)
5:         # 1-based indexing for the BIT array
6:         self.tree = [0] * (self.n + 1)
7:         for i in range(self.n):
8:             self._add(i, self.arr[i])
```
- **Lines 1–8**: Copies `arr`, allocates `self.tree` of size `n + 1` (index `0` is unused; indices `1..n` hold BIT buckets). Calls `_add(i, arr[i])` for each element. Since each `_add` is $O(\log N)$, this constructor takes **$O(N \log N)$** (note: this explains why build time in the benchmarks is slower than SegmentTree!).

```python
10:     def _add(self, idx, delta):
11:         i = idx + 1
12:         while i <= self.n:
13:             self.tree[i] += delta
14:             i += i & (-i)
```
- **Lines 10–14**: Converts 0-based `idx` to 1-based `i = idx + 1`. Adds `delta` to `tree[i]`, then jumps to the next responsible parent bucket via `i += i & (-i)` until `i > self.n`. Takes $O(\log N)$.

```python
16:     def update(self, idx, val):
17:         if idx < 0 or idx >= self.n:
18:             raise IndexError("Index out of range")
19:         diff = val - self.arr[idx]
20:         self.arr[idx] = val
21:         self._add(idx, diff)
```
- **Lines 16–21**: Validates `idx`. Computes `diff = val - self.arr[idx]` (e.g., changing `30` to `35` gives `diff = +5`; changing `30` to `10` gives `diff = -20`). Updates `self.arr[idx]` so future updates know the current value, then propagates `diff` via `_add`.

```python
23:     def _prefix_sum(self, idx):
24:         # sum from 0 to idx (inclusive)
25:         res = 0
26:         i = idx + 1
27:         while i > 0:
28:             res += self.tree[i]
29:             i -= i & (-i)
30:         return res
```
- **Lines 23–30**: Computes $\sum_{k=0}^{\text{idx}} \text{arr}[k]$ by converting `idx` to 1-based `i`, accumulating `tree[i]`, and stripping the lowest set bit `i -= i & (-i)` until `i == 0`. Takes $O(\log N)$.

```python
32:     def query(self, l, r):
33:         if l < 0 or r >= self.n or l > r:
34:             raise IndexError("Invalid query range")
35:         if l == 0:
36:             return self._prefix_sum(r)
37:         return self._prefix_sum(r) - self._prefix_sum(l - 1)
```
- **Lines 32–37**: Validates `[l, r]`. If `l == 0`, returns `_prefix_sum(r)` directly (1 traversal). Otherwise subtracts `_prefix_sum(l - 1)` from `_prefix_sum(r)` (2 traversals).

---

### 2.4 `src/segment_tree.py`
```python
1: class SegmentTree:
2:     def __init__(self, arr):
3:         self.arr = list(arr)
4:         self.n = len(self.arr)
5:         if self.n > 0:
6:             self.tree = [0] * (4 * self.n)
7:             self._build(1, 0, self.n - 1)
8:         else:
9:             self.tree = []
```
- **Lines 1–9**: Guards against empty array `n == 0` (otherwise `_build(1, 0, -1)` would infinitely recurse!). When `n > 0`, allocates `4 * n` slots and builds from root `node = 1` covering `[0, n - 1]`. Takes **$O(N)$** because each of the $\le 2N - 1$ tree nodes is visited once.

```python
11:     def _build(self, node, start, end):
12:         if start == end:
13:             self.tree[node] = self.arr[start]
14:             return
15:         mid = (start + end) // 2
16:         self._build(2 * node, start, mid)
17:         self._build(2 * node + 1, mid + 1, end)
18:         self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]
```
- **Lines 11–18**: Divide-and-conquer construction.
  - **Base case (Line 12–14)**: `start == end` means a single-element leaf; store `arr[start]`.
  - **Recursive step (Lines 15–18)**: Split `[start, end]` at `mid`, build left child (`2*node`) and right child (`2*node+1`), then combine their sums into `tree[node]`.

```python
20:     def update(self, idx, val):
21:         if idx < 0 or idx >= self.n:
22:             raise IndexError("Index out of range")
23:         self.arr[idx] = val
24:         self._update(1, 0, self.n - 1, idx, val)
25: 
26:     def _update(self, node, start, end, idx, val):
27:         if start == end:
28:             self.tree[node] = val
29:             return
30:         mid = (start + end) // 2
31:         if idx <= mid:
32:             self._update(2 * node, start, mid, idx, val)
33:         else:
34:             self._update(2 * node + 1, mid + 1, end, idx, val)
35:         self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]
```
- **Lines 20–35**: Validates `idx`, updates `self.arr[idx]`, and recurses down **only one branch** (`idx <= mid` -> left, else right). At the leaf (`start == end`), sets `tree[node] = val`. On the way back up, line 35 refreshes every ancestor node along that single root-to-leaf path. Path length is $\lceil \log_2 N \rceil + 1$, so $O(\log N)$.

```python
37:     def query(self, l, r):
38:         if l < 0 or r >= self.n or l > r:
39:             raise IndexError("Invalid query range")
40:         return self._query(1, 0, self.n - 1, l, r)
41: 
42:     def _query(self, node, start, end, l, r):
43:         if r < start or end < l:
44:             return 0
45:         if l <= start and end <= r:
46:             return self.tree[node]
47:         mid = (start + end) // 2
48:         left_sum = self._query(2 * node, start, mid, l, r)
49:         right_sum = self._query(2 * node + 1, mid + 1, end, l, r)
50:         return left_sum + right_sum
```
- **Lines 42–50**: Three cases for node segment `[start, end]` vs query `[l, r]`:
  1. **No overlap (`r < start or end < l`)**: Return identity `0` (does not affect sum).
  2. **Total overlap (`l <= start and end <= r`)**: Node's entire interval sits inside `[l, r]`, so return `self.tree[node]` immediately without going deeper!
  3. **Partial overlap**: Split at `mid`, query left and right children, and add their answers. At each tree level, at most 2 nodes partially overlap, so total visited nodes $\le 4 \log_2 N \implies O(\log N)$.

---

### 2.5 Full Hand-Worked Dry-Run Traces (`arr = [10, 20, 30, 40, 50]`)

#### A. Fenwick Tree Dry Run (`n = 5`, `tree = [0, 0, 0, 0, 0, 0]`)
1. **Build (`_add(i, arr[i])` for `i = 0..4`)**:
   - `idx=0` (`i=1`, bin `001`): adds `10` to `tree[1]` (`1+1=2`), `tree[2]` (`2+2=4`), `tree[4]` (`4+4=8 > 5` stop).
   - `idx=1` (`i=2`, bin `010`): adds `20` to `tree[2]`, `tree[4]`.
   - `idx=2` (`i=3`, bin `011`): adds `30` to `tree[3]` (`3+1=4`), `tree[4]`.
   - `idx=3` (`i=4`, bin `100`): adds `40` to `tree[4]`.
   - `idx=4` (`i=5`, bin `101`): adds `50` to `tree[5]` (`5+1=6 > 5` stop).
   - Final `tree`: `[_, 10, 30, 30, 100, 50]`
     - `tree[1]` = `[0..0]` = `10`
     - `tree[2]` = `[0..1]` = `30`
     - `tree[3]` = `[2..2]` = `30`
     - `tree[4]` = `[0..3]` = `100`
     - `tree[5]` = `[4..4]` = `50`
2. **Query `query(1, 3)`**:
   - `_prefix_sum(3)` (`i=4`, `100`): `res += tree[4]` (`100`), `4 - 4 = 0` stop $\to 100$.
   - `_prefix_sum(0)` (`i=1`, `001`): `res += tree[1]` (`10`), `1 - 1 = 0` stop $\to 10$.
   - Result: `100 - 10 = 90` (`20 + 30 + 40`).
3. **Update `update(2, 35)`**:
   - `diff = 35 - 30 = +5`, `arr[2] = 35`.
   - `_add(2, +5)` (`i=3`): `tree[3] += 5` (`35`), `3 + 1 = 4`, `tree[4] += 5` (`105`), `4 + 4 = 8 > 5` stop.

#### B. Segment Tree Dry Run (`n = 5`)
```text
                  node 1 [0..4] = 150
                 /                   \
      node 2 [0..2] = 60          node 3 [3..4] = 90
       /             \             /              \
  node 4 [0..1]=30  node 5 [2]=30  node 6 [3]=40  node 7 [4]=50
   /          \
node 8 [0]=10  node 9 [1]=20
```
- **Query `query(1, 3)`**:
  - `node 1 [0..4]`: partial overlap $\to$ split into `node 2` + `node 3`.
  - `node 2 [0..2]`: partial overlap $\to$ split into `node 4` + `node 5`.
    - `node 4 [0..1]`: partial $\to$ `node 8 [0]` (disjoint $\to 0$) + `node 9 [1]` (inside `[1..3]` $\to 20$) = `20`.
    - `node 5 [2..2]`: completely inside `[1..3]` $\to 30$.
    - `node 2` returns `20 + 30 = 50`.
  - `node 3 [3..4]`: partial $\to$ `node 6 [3]` (inside `[1..3]` $\to 40$) + `node 7 [4]` (disjoint $\to 0$) = `40`.
  - Total = `50 + 40 = 90`.

---

### 2.6 `tests/test_all.py` (Line-by-Line)
```python
1: import random
2: import unittest
3: 
4: from src.brute_force import BruteForce
5: from src.prefix_sum import PrefixSum
6: from src.fenwick_tree import FenwickTree
7: from src.segment_tree import SegmentTree
8: 
9: ENGINES = [BruteForce, PrefixSum, FenwickTree, SegmentTree]
```
- **Lines 1–9**: Imports Python's built-in `unittest` and `random`, imports all 4 engine classes, and puts them in `ENGINES` so every test automatically checks all 4 implementations identically.

```python
12: class TestRangeSumEngines(unittest.TestCase):
13:     def test_hand_worked_example(self):
14:         # Daily meter readings: [10, 20, 30, 40, 50]
15:         data = [10, 20, 30, 40, 50]
16:         for Engine in ENGINES:
17:             eng = Engine(data)
18:             self.assertEqual(eng.query(0, 4), 150)
19:             self.assertEqual(eng.query(1, 3), 90)
20:             self.assertEqual(eng.query(2, 2), 30)
21: 
22:             # Update index 2 from 30 -> 35
23:             eng.update(2, 35)
24:             self.assertEqual(eng.query(0, 4), 155)
25:             self.assertEqual(eng.query(1, 3), 95)
26: 
27:             # Update index 0 from 10 -> 0
28:             eng.update(0, 0)
29:             self.assertEqual(eng.query(0, 1), 20)
```
- **Lines 12–29**: Tests full range `(0, 4)`, middle subrange `(1, 3)`, single-element range `(2, 2)`, and checks that both middle update (`idx=2`) and boundary update (`idx=0`) reflect immediately.

```python
31:     def test_single_element(self):
32:         for Engine in ENGINES:
33:             eng = Engine([42])
34:             self.assertEqual(eng.query(0, 0), 42)
35:             eng.update(0, -7)
36:             self.assertEqual(eng.query(0, 0), -7)
37: 
38:     def test_empty_array(self):
39:         for Engine in ENGINES:
40:             eng = Engine([])
41:             with self.assertRaises(IndexError):
42:                 eng.query(0, 0)
43:             with self.assertRaises(IndexError):
44:                 eng.update(0, 10)
```
- **Lines 31–44**: Minimal & empty boundary tests ($N = 1$ and $N = 0$). Verifies `[]` safely raises `IndexError` instead of crashing.

```python
46:     def test_negative_values_and_repeated_updates(self):
47:         data = [-5, 10, -3, 0, 8, -2]
48:         for Engine in ENGINES:
49:             eng = Engine(data)
50:             self.assertEqual(eng.query(0, 5), 8)
51:             self.assertEqual(eng.query(0, 2), 2)
52: 
53:             # Repeated updates on same index
54:             eng.update(1, -10)
55:             eng.update(1, 25)
56:             eng.update(1, 5)
57:             self.assertEqual(eng.query(0, 2), -3)
58:             self.assertEqual(eng.query(0, 5), 3)
```
- **Lines 46–58**: Checks negative numbers (e.g., solar export credits) and 3 consecutive updates on index 1 (`10 -> -10 -> 25 -> 5`) to verify `FenwickTree`'s delta logic never drifts.

```python
60:     def test_invalid_ranges(self):
61:         for Engine in ENGINES:
62:             eng = Engine([1, 2, 3])
63:             with self.assertRaises(IndexError):
64:                 eng.query(-1, 2)
65:             with self.assertRaises(IndexError):
66:                 eng.query(0, 3)
67:             with self.assertRaises(IndexError):
68:                 eng.query(2, 1)
69:             with self.assertRaises(IndexError):
70:                 eng.update(3, 5)
```
- **Lines 60–70**: Tests negative `l`, `r >= n`, inverted `l > r`, and out-of-bounds `update`.

```python
72:     def test_random_differential(self):
73:         # Compare PrefixSum, FenwickTree, SegmentTree against BruteForce
74:         random.seed(42)
75:         n = 100
76:         arr = [random.randint(-1000, 1000) for _ in range(n)]
77: 
78:         bf = BruteForce(arr)
79:         others = [PrefixSum(arr), FenwickTree(arr), SegmentTree(arr)]
80: 
81:         for _ in range(500):
82:             if random.random() < 0.4:
83:                 idx = random.randint(0, n - 1)
84:                 val = random.randint(-1000, 1000)
85:                 bf.update(idx, val)
86:                 for eng in others:
87:                     eng.update(idx, val)
88:             else:
89:                 l = random.randint(0, n - 1)
90:                 r = random.randint(l, n - 1)
91:                 expected = bf.query(l, r)
92:                 for eng in others:
93:                     self.assertEqual(eng.query(l, r), expected)
```
- **Lines 72–93**: **Differential testing (oracle testing)**. Seeds RNG (`42`) for reproducibility, runs 500 mixed random operations (~40% updates, ~60% queries), and verifies every optimized structure matches `BruteForce` on every query.

---

### 2.7 `benchmarks/run_benchmarks.py` (Line-by-Line)
- **Lines 1–17**: Imports `csv`, `os`, `random`, `time`, `tracemalloc`, and the 4 engines as `(name, class)` tuples.
- **Lines 20–32 (`generate_ops`)**: Uses an isolated `random.Random(seed)` instance to generate `num_ops` tuples: `("U", idx, val)` with probability `update_ratio`, else `("Q", l, r)`. Because it's pre-generated with a fixed seed, all 4 engines receive the **exact same workload**.
- **Lines 35–45 (`measure_engine` — build + memory)**:
  - Starts `tracemalloc` right before `EngineClass(arr)` and stops immediately after, recording `peak_bytes / 1024.0` (`peak_kb`).
  - Uses `time.perf_counter_ns()` (nanosecond monotonic timer) to compute `build_ms = (t1 - t0) / 1_000_000.0`.
- **Lines 47–57 (`measure_engine` — operations)**: Loops through `ops`, calling `eng.update(...)` or `eng.query(...)`, and records `ops_ms = (t3 - t2) / 1_000_000.0` separately from build time.
- **Lines 60–110 (`main`)**: Tests `sizes = [500, 1000, 5000, 10000, 25000]` across `("static", 0.0)`, `("balanced", 0.5)`, `("update_heavy", 0.9)`. Each `(n, workload, engine)` runs `repeats = 3` times and averages `build_ms`, `ops_ms`, and `peak_kb`.
- **Lines 111–119**: Writes all 60 averaged rows (`5 sizes × 3 workloads × 4 engines`) to `benchmarks/results.csv`.

---

### 2.8 `benchmarks/plot_results.py` (Line-by-Line)
- **Lines 6–20 (`load_results`)**: Reads `benchmarks/results.csv` with `csv.DictReader` and casts `n` to `int` and numeric columns to `float`.
- **Lines 23–51 (`plot_workloads`)**:
  - **Line 32**: `plt.subplots(1, 3, figsize=(16, 5), sharey=False)` creates 3 side-by-side plots with independent Y-axes so `static` (~230 ms max) isn't squashed by `update_heavy` (~750 ms max).
  - **Lines 34–39**: Filters rows per `(workload, engine)`, sorts by `n`, and plots `n` (X) vs `ops_ms` (Y) with circle markers (`marker="o"`).
  - **Lines 41–50**: Adds subplot titles, axis labels, dashed grid, legend, `tight_layout()`, and saves `benchmarks/workload_comparison.png` at 150 DPI.
- **Lines 54–73 (`plot_memory`)**: Plots `n` vs `peak_kb` using the `balanced` workload rows (memory at init is identical across workloads for a given $N$) with square markers (`marker="s"`), saving `benchmarks/memory_comparison.png`.

---

## Part 3: How to Read & Explain the Matplotlib Charts

### Chart 1: `benchmarks/workload_comparison.png`
Look closely at the 3 side-by-side panels. Notice **two crucial visual details** before interpreting:
1. **X-axis**: Array Size $N$ (`500` to `25,000`). Note that `num_ops` is fixed at `2,000` operations at every $N$! So the slope tells you how the cost of 2,000 operations grows as $N$ grows.
2. **Y-axis (`sharey=False`)**: The Y-axis scale is **different on each subplot**!
   - Left (`Static`): goes up to ~`230 ms`
   - Middle (`Balanced`): goes up to ~`430 ms`
   - Right (`Update-Heavy`): goes up to ~`750 ms`
   *(Always point this out in a viva—if someone doesn't check the Y-axis numbers, they might misread the heights!)*

#### Panel 1 (Left): Static Workload (0% Updates, 100% Queries)
- **Blue line (`BruteForce`) shoots up diagonally in a straight line** from `4.29 ms` ($N=500$) to `226.98 ms` ($N=25,000$).
  - *Why straight line?* Average random query spans $\approx N/3$ elements, so 2,000 queries do $\propto N$ work ($O(N)$ per query). When $N$ goes $50\times$ ($500 \to 25,000$), time goes $\approx 53\times$ (`4.29 -> 226.98 ms`)!
- **Orange (`PrefixSum`), Green (`FenwickTree`), Red (`SegmentTree`) stay flat hugging the bottom**:
  - `PrefixSum` is virtually constant (`0.134 ms -> 0.162 ms`) — true $O(1)$ per query.
  - `FenwickTree` (`0.88 ms -> 1.40 ms`) and `SegmentTree` (`3.21 ms -> 6.51 ms`) grow logarithmically ($O(\log N)$): as $N$ multiplies by $50\times$, $\log_2(25000)/\log_2(500) \approx 14.6 / 9.0 \approx 1.6\times$, and indeed `FenwickTree` only grows `1.6×`!

#### Panel 2 (Middle): Balanced Workload (50% Updates, 50% Queries)
- **Role reversal!** Now **Orange (`PrefixSum`)** shoots up steepest to **`421.71 ms`** at $N=25,000$, overtaking `BruteForce` (**`114.11 ms`**)!
  - *Why did `PrefixSum` explode?* Because 1,000 of the 2,000 operations are updates, and each update rebuilds from `idx` to `N-1` (average $N/2$ elements).
  - *Why did `BruteForce` drop in half (`227 ms -> 114 ms`)?* Because half the operations became $O(1)$ updates (`arr[idx] = val`), leaving only half as many $O(N)$ queries!
- **Green (`FenwickTree`: `1.40 ms`) and Red (`SegmentTree`: `5.88 ms`) remain almost flat at the bottom** — both handle updates and queries in $O(\log N)$.

#### Panel 3 (Right): Update-Heavy Workload (90% Updates, 10% Queries)
- **Orange (`PrefixSum`) climbs even steeper** to **`741.45 ms`** at $N=25,000$ (1,800 $O(N)$ rebuilds!).
- **Blue (`BruteForce`) drops way down** to `22.93 ms` at $N=25,000$ because 90% of ops are $O(1)$ writes and only 200 ops are $O(N)$ scans.
  - **Tiny-$N$ crossover**: At $N=500$, `BruteForce` (`0.415 ms`) actually beats `FenwickTree` (`0.618 ms`)!
- **Green (`FenwickTree`: `1.13 ms`) and Red (`SegmentTree`: `4.37 ms`)** are still flat at the bottom and win easily for $N \ge 1,000$.

---

### Chart 2: `benchmarks/memory_comparison.png`
- **All 4 lines are straight lines**, which proves all 4 engines have **$O(N)$ linear space complexity** (none are $O(N^2)$).
- **The 3 tiers of slope**:
  1. **Blue (`BruteForce`) — lowest (`195.5 KB` at $N=25,000$)**: Only copies pointers (`list(arr)`) to the existing Python `int` objects.
  2. **Green (`FenwickTree`: `1162.6 KB`) & Orange (`PrefixSum`: `1172.2 KB`) — overlapping in the middle**:
     - *Why do they overlap?* Both keep `self.arr` (`~200 KB`) + one extra array of size `N + 1` (`self.tree` or `self.pref`) containing **newly computed Python `int` sum objects** (~28 bytes per object + 8-byte list pointer $\approx 960$ KB). `200 + 960 ≈ 1,160 KB`!
     - *Why is `BruteForce` 6× smaller instead of 2× smaller?* Because `list(arr)` reuses existing integer objects in memory, whereas computing prefix/BIT sums allocates $N$ brand-new `int` objects on the heap that `tracemalloc` counts!
  3. **Red (`SegmentTree`) — highest (`1758.7 KB` at $N=25,000$)**: Allocates `4 * N` list slots (`100,000` pointers $\approx 800$ KB) plus up to `~2N` new internal sum `int` objects plus `self.arr`.

---

## Part 4: Rapid-Fire Viva Q&A Cheat Sheet

1. **Q: Why didn't `FenwickTree` beat `SegmentTree` if you look at `total_ms` (`build + ops`)?**
   - A: At $N=25,000$, our `FenwickTree.__init__` runs `self._add(i, arr[i])` $N$ times, which is $O(N \log N)$ (`127.6 ms`), whereas `SegmentTree._build` is $O(N)$ (`66.0 ms`). For 2,000 ops, `SegmentTree` finishes in `71.8 ms` total vs `FenwickTree`'s `129.0 ms`. Over 100,000+ ops (or if we switch Fenwick to the $O(N)$ linear-time construction `j = i + (i & -i); tree[j] += tree[i]`), Fenwick wins both build and ops.
2. **Q: When would you pick `SegmentTree` over `FenwickTree` even if Fenwick is faster?**
   - A: Whenever the query operation has **no inverse** (like `range_min`, `range_max`, `range_gcd`) or when we need **range updates** (lazy propagation). Fenwick needs subtraction (`pref(r) - pref(l-1)`), which doesn't work for `min`/`max`.
3. **Q: Why use `pref` of size `N + 1` and `tree` of size `N + 1`?**
   - A: In `PrefixSum`, `pref[0] = 0` avoids `if l == 0` checks. In `FenwickTree`, 1-based indexing avoids an infinite loop at `0 & (-0) == 0`.
4. **Q: What happens if readings arrive every day forever (streaming / growing $N$)?**
   - A: Our fixed-size `SegmentTree` (`4N`) and `FenwickTree` (`N+1`) would run out of space and need rebuilding/resizing (e.g., doubling capacity like a dynamic array).
