# 06. Trees, Binary Trees, BST, AVL, Red-Black & B/B+ Trees (DSA 1 Module 4 + DSA 2 Module III)

## 1. Tree Terminology (DSA 1)
- **Root**: Top node with no parent. **Leaf**: Node with 0 children.
- **Depth** of node: Edges from root down to node (root has depth 0).
- **Height** of node: Longest edge path from node down to a leaf (leaf has height 0; empty tree = -1).
- **Binary Tree**: Every node has at most 2 children (`left`, `right`).

### Important Binary Tree Types
1. **Full (Strict) Binary Tree**: Every node has **0 or 2** children.
2. **Complete Binary Tree**: All levels completely filled except possibly the last, which is filled **left to right** (this is the exact shape of a **Heap**!).
3. **Perfect Binary Tree**: All internal nodes have 2 children, all leaves at same depth ($2^{h+1}-1$ nodes).
4. **Skewed / Degenerate Tree**: Every node has 1 child $\to$ behaves just like a Linked List (height $= n - 1 \implies O(n)$ operations!).

---

## 2. Binary Tree Traversals (DFS & BFS)

| Traversal | Order | Key Property / Use Case |
|---|---|---|
| **Preorder** | **Root**, Left, Right | Serialize/clone a tree; prefix notation |
| **Inorder** | Left, **Root**, Right | On a **BST**, outputs elements in **sorted ascending order**! |
| **Postorder** | Left, Right, **Root** | Delete/free tree bottom-up; compute subtree heights/sizes |
| **Level Order (BFS)** | Queue level-by-level | Shortest path from root; level averages; zig-zag order |

### Iterative Inorder Traversal (Very Common Coding Question!)
```python
res, stack = [], []
curr = root
while curr or stack:
    while curr:
        stack.append(curr)
        curr = curr.left
    curr = stack.pop()
    res.append(curr.val)
    curr = curr.right
```
*(Morris Traversal does this in $O(1)$ extra space by temporarily threading right pointers of inorder predecessors!)*

---

## 3. Binary Search Tree (BST)
**BST Invariant**: For *every* node `x`, ALL values in `x.left` are $< x.\text{val}$, and ALL values in `x.right` are $> x.\text{val}$.
- *(Trap: Checking only `node.left.val < node.val < node.right.val` is **WRONG** for Validate BST! You must pass down `(min_bound, max_bound)` ranges—or check that Inorder traversal is strictly increasing!)*

### Operations
- **Search / Insert**: Compare with `curr.val`, go left or right. Time: $O(h)$ where $h$ = tree height ($O(\log n)$ balanced, **$O(n)$ worst case if inserted in sorted order!**).
- **Delete (The 3 Cases!)**:
  1. **0 children (Leaf)**: Simply remove it.
  2. **1 child**: Bypass the node (`parent` points directly to its single child).
  3. **2 children**: Replace `node.val` with its **Inorder Successor** (smallest node in `node.right`, i.e., go right once then all the way left) — or Inorder Predecessor — then recursively delete that successor (which has at most 1 child!).

---

## 4. Balanced BSTs: AVL Trees & Red-Black Trees

### 4.1 AVL Trees (Strict Height Balance)
- **Balance Factor (BF)** = `height(left) - height(right)`.
- **AVL Invariant**: For every node, $\text{BF} \in \{-1, 0, +1\}$.
- Height is strictly guaranteed $h \le 1.44 \log_2(n + 2) = O(\log n)$, so Search, Insert, and Delete are **always $O(\log n)$ worst case**!

#### The 4 Rotations (Fix at first unbalanced ancestor `z` going bottom-up)
1. **LL Case** ($\text{BF}(z) = +2$, inserted in left child's left subtree) $\to$ **Single Right Rotation** on `z`.
2. **RR Case** ($\text{BF}(z) = -2$, inserted in right child's right subtree) $\to$ **Single Left Rotation** on `z`.
3. **LR Case** ($\text{BF}(z) = +2$, $\text{BF}(z.\text{left}) = -1$) $\to$ **Left Rotate** `z.left`, then **Right Rotate** `z`.
4. **RL Case** ($\text{BF}(z) = -2$, $\text{BF}(z.\text{right}) = +1$) $\to$ **Right Rotate** `z.right`, then **Left Rotate** `z`.
*(Insert needs at most 1 rotation/double-rotation; Delete may propagate rotations up to $O(\log n)$ times.)*

### 4.2 Red-Black Trees (DSA 2 — Module III)
Slightly looser balance than AVL so insertions/deletions do **fewer rotations**!
**The 5 Red-Black Properties**:
1. Every node is either **Red** or **Black**.
2. The **Root** is always **Black**.
3. Every `NIL` (null leaf) is **Black**.
4. **No two adjacent Reds**: If a node is Red, both its children must be **Black**.
5. **Equal Black-Height**: Every simple path from any node down to any descendant `NIL` leaf contains the **exact same number of Black nodes**.

**Why does this bound height?** The shortest path is all-Black ($bh$ nodes); the longest path alternates Black-Red-Black-Red ($\le 2 \cdot bh$ nodes). Thus $h \le 2 \log_2(n + 1) = O(\log n)$!

### AVL vs. Red-Black Comparison (Classic Exam Table)
| Feature | AVL Tree | Red-Black Tree |
|---|---|---|
| Balance strictness | Stricter ($h \le 1.44 \log n$) | Looser ($h \le 2 \log n$) |
| Search speed | Slightly faster (shallower tree) | Slightly slower |
| Insert/Delete rotations | More rotations (up to $\log n$ on delete) | **At most 2 rotations** on insert, **3 on delete**! |
| Extra storage per node | Height / balance factor | 1 bit (Red/Black) |
| Real-world usage | Read-heavy in-memory lookups | C++ `std::map`/`std::set`, Java `TreeMap`, Linux CFS scheduler |

---

## 5. Multi-Way Search Trees: B-Trees & B+ Trees (DSA 1 — Module 4)

### Why Aren't AVL/Red-Black Trees Used for Hard Disk / Database Indexes?
Reading from RAM takes nanoseconds; reading a block from SSD/HDD takes **microseconds–milliseconds (1000–100,000× slower!)**. A binary tree with 1 billion keys has height ~30 $\implies$ up to **30 disk reads**!
If each node is sized to fill **one 4 KB disk page** and holds **hundreds of keys (order $m \approx 500$)**, height drops to $\log_{500}(10^9) \approx \mathbf{3\text{ or }4}$ disk reads!

### 5.1 B-Tree (Order $m$)
- Every node has up to $m$ children and $m-1$ sorted keys.
- All leaves are at the **exact same depth** (grows upward by splitting the root!).
- Both keys AND data pointers (`record_ptr`) live in **internal nodes AND leaves**.

### 5.2 B+ Tree (Used by MySQL InnoDB, PostgreSQL, Filesystems!)
Improves on B-Tree in two huge ways:
1. **Internal nodes store ONLY routing keys** (no data pointers/payloads) $\implies$ way more keys fit per 4 KB disk page $\implies$ even higher fanout and **even shallower tree**!
2. **All actual data records (or record pointers) live in the leaf nodes, AND leaves are linked together in a Doubly Linked List!**
   - **Why is this killer for databases?** SQL **range queries** (`WHERE age BETWEEN 20 AND 40`) simply binary-search to `20` once and scan across the leaf linked list sequentially without ever climbing back up the tree!

---

## 6. Classic Tree Problems & Approaches
1. **Height / Max Depth**: `1 + max(depth(left), depth(right))`.
2. **Diameter of Binary Tree** (longest path between any two nodes, may skip root): At each node, update global `ans = max(ans, left_h + right_h)` and return `1 + max(left_h, right_h)` in $O(n)$!
3. **Lowest Common Ancestor (LCA)**:
   - **General Binary Tree**: If `root` is `None`, `p`, or `q`, return `root`. Recurse left & right; if *both* return non-null, `root` is the LCA!
   - **BST**: While `root`: if both `p, q < root.val` go left; if both `> root.val` go right; else `root` is the split point = LCA in $O(h)$ time, $O(1)$ space!
4. **Kth Smallest in BST**: Do **Inorder traversal** and stop at the `k`-th visited node!

---

## 7. Viva Questions
1. **Q: Why must we delete using Inorder Successor or Predecessor in a BST with 2 children?**
   - **A**: Inorder successor is strictly greater than everything in the left subtree and smaller than everything else in the right subtree—so replacing with it is guaranteed to preserve the BST property!
2. **Q: Why do databases prefer B+ Trees over B-Trees and Hash Tables?**
   - **A**: Over B-Trees: higher branching factor (no data in internal nodes) + linked leaves make range scans super fast. Over Hash Tables: Hash tables only do `=` lookups in $O(1)$ and fail completely on `<`, `>`, `BETWEEN`, and `ORDER BY`!
