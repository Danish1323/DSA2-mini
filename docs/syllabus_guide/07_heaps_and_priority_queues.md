# 07. Heaps & Priority Queues (DSA 2 — Module III)

## 1. What Is a Heap? (Mental Model & Two Properties)
A **Binary Heap** is NOT a Binary Search Tree! It is a **Complete Binary Tree** stored inside a plain array (zero pointer overhead!) satisfying two rules:
1. **Shape Property**: Every level is completely full except possibly the bottom level, which fills strictly **left to right**.
2. **Heap Order Property**:
   - **Min-Heap**: Every parent $\le$ both its children (minimum is at index `0`!).
   - **Max-Heap**: Every parent $\ge$ both its children (maximum is at index `0`!).

> **Important Distinction**: Unlike a BST, siblings have **no ordering rule** between left and right! In a Min-Heap, the largest element can be in *any* leaf.

### Array Index Formulas (0-Based)
For a node at index `i`:
- **Parent**: `(i - 1) // 2`
- **Left Child**: `2 * i + 1`
- **Right Child**: `2 * i + 2`
- **Last non-leaf node**: `(n // 2) - 1` (indices `n // 2 .. n - 1` are all leaves!)

---

## 2. Core Operations (`heapify_up` & `heapify_down`)

### 2.1 Insert / Push ($O(\log n)$)
1. Append new element at the end of the array (`idx = n - 1`) to keep the Complete Tree shape.
2. **Percolate Up (`sift_up`)**: Compare with `parent`. While `heap[idx] < heap[parent]` (Min-Heap), swap and move up.

### 2.2 Extract Min / Max — Pop ($O(\log n)$)
1. Save `root = heap[0]`.
2. Move the **last element** `heap[-1]` into `heap[0]` and shrink size by 1 (again preserving the Complete Tree shape!).
3. **Percolate Down (`sift_down`)**: Compare with both children; swap with the **smaller child** (for Min-Heap) / **larger child** (for Max-Heap) until heap property is restored.

### 2.3 Peek Min / Max ($O(1)$)
Simply read `heap[0]`.

---

## 3. Building a Heap: Why Bottom-Up Heapify Is $O(n)$ (Not $O(n \log n)$!)
- **Naive Top-Down Build**: Call `push()` $n$ times $\implies$ elements at the bottom travel up $\log n$ levels $\implies \Theta(n \log n)$.
- **Floyd's Bottom-Up `heapify()`**: Start at the last non-leaf `(n // 2) - 1` down to `0`, calling `sift_down(i)` on each!
  - **Why is this $O(n)$?**
    - $\frac{n}{2}$ nodes are **leaves** $\to$ do **0** swaps!
    - $\frac{n}{4}$ nodes at height 1 $\to$ at most **1** swap!
    - $\frac{n}{8}$ nodes at height 2 $\to$ at most **2** swaps!
    - Total work $\le \sum_{h=0}^{\log n} \frac{n}{2^{h+1}} \cdot h = \frac{n}{2} \sum_{h=0}^{\infty} \frac{h}{2^h} = \frac{n}{2} \cdot 2 = \mathbf{O(n)}$!
    *(Most nodes are near the bottom and barely move; only the 1 root can move $\log n$ steps!)*

---

## 4. Heap Sort
1. Build a **Max-Heap** in-place using bottom-up `heapify` ($O(n)$).
2. Repeat $n - 1$ times: swap `arr[0]` (current max) with the end of the unsorted prefix `arr[end]`, shrink heap size by 1, and `sift_down(0)` ($O(\log n)$).
- **Complexity**: Best = Average = Worst = **$\Theta(n \log n)$**, Auxiliary Space = **$O(1)$** (In-Place!).
- **Cons**: **NOT Stable** and worse CPU cache locality than QuickSort (jumps `i -> 2i+1`).

*(Tip for Python's `heapq`)*: Python's built-in `heapq` ONLY provides a **Min-Heap**. To simulate a **Max-Heap**, push negated numbers `-x` (and negate back on pop)!

---

## 5. Top Priority Queue Patterns & Classic Problems

| Pattern | How It Works | Complexity | Classic Problems |
|---|---|---|---|
| **Top-K Largest** | Maintain a **Min-Heap of size $K$**! Push items; if `len(h) > K`, `heappop()` the smallest. The $K$ survivors are the $K$ largest! | $O(n \log k)$ time, $O(k)$ space | *Kth Largest Element*, *Top K Frequent Elements* |
| **K-Way Merge** | Push the first element of each of the $K$ sorted lists into a Min-Heap `(val, list_idx, elem_idx)`. Pop min, push next from that same list! | $O(N \log k)$ | *Merge K Sorted Lists*, *Smallest Range Covering K Lists* |
| **Two Heaps (Median)** | Keep a **Max-Heap** (`low` half) and a **Min-Heap** (`high` half), balanced within size diff $\le 1$. Median is top of `low` (or average of both tops)! | $O(\log n)$ insert, $O(1)$ median | *Find Median from Data Stream* |
| **Greedy Scheduling** | Always pick earliest-ending / highest-frequency / shortest-job using a heap. | $O(n \log n)$ | *Task Scheduler*, *Meeting Rooms II*, *Connect Ropes with Min Cost* |

---

## 6. Viva Questions
1. **Q: Search for an arbitrary value `x` in a Min-Heap?**
   - **A**: Takes **$O(n)$** worst case! A heap is only partially ordered (parent $\le$ child), so you cannot eliminate halves like a BST.
2. **Q: To find the `K` LARGEST elements in a stream of 1 billion numbers, should you use a Max-Heap or a Min-Heap?**
   - **A**: A **Min-Heap of size $K$**! Because it lets you kick out anything smaller than the $K$-th largest in $O(\log K)$ while storing only $K$ elements in RAM instead of 1 billion!
3. **Q: Compare AVL Tree vs. Heap.**
   - **A**: AVL supports $O(\log n)$ arbitrary search, delete, predecessor/successor, and sorted iteration. Heap only supports $O(1)$ peek-min and $O(\log n)$ push/pop-min, **but** uses $O(n)$ array space with zero pointers and builds in $O(n)$!
