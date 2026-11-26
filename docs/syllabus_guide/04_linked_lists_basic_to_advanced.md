# 04. Linked Lists: Basic to Advanced (DSA 1 Module 3 + DSA 2 Module II)

## 1. Linked List Fundamentals (DSA 1)
Unlike arrays (contiguous memory), a **Linked List** stores nodes scattered in heap memory connected via pointers.
- **Pros**: $O(1)$ insertion/deletion *given a pointer to the node/predecessor*, dynamic growth without resizing copies.
- **Cons**: No $O(1)$ random access ($O(n)$ traversal to index $i$), extra pointer memory per node, poor CPU cache locality.

### Three Variants
1. **Singly Linked List (SLL)**: `Node(val, next)`. Traverse forward only.
2. **Doubly Linked List (DLL)**: `Node(val, prev, next)`. Traverse both ways; $O(1)$ deletion given *only* the node itself (`node.prev.next = node.next`). Used in **LRU Cache**, browser history.
3. **Circular Linked List (CLL)**: Last node points back to `head` (no `None`). Used in **round-robin CPU scheduling** and circular buffers.

---

## 2. The Dummy Head Trick (Golden Rule for Linked List Coding)
Almost every bug in Linked List problems happens when modifying `head` (deleting node 0, merging into an empty list, reversing groups).
**Solution**: Create `dummy = Node(0, head)`, operate from `prev = dummy`, and return `dummy.next` at the end! It eliminates 90% of `if head is None` edge cases.

---

## 3. Core Manipulation Algorithms (DSA 2 — Module II)

### 3.1 Reverse a Linked List (Iterative & Recursive)
**Iterative (3-pointer dance: `prev`, `curr`, `nxt`)**: $O(n)$ time, $O(1)$ space.
```python
prev, curr = None, head
while curr:
    nxt = curr.next   # 1. save rest of list before breaking link!
    curr.next = prev  # 2. flip arrow backward
    prev = curr       # 3. advance prev
    curr = nxt        # 4. advance curr
return prev
```
**Recursive**: Reverse `head.next..end`, then make `head.next.next = head` and `head.next = None`. Time $O(n)$, Space $O(n)$ stack!

### 3.2 Merge Two Sorted Lists
Compare `l1.val` and `l2.val`, attach smaller node to `tail.next`, advance that list, then attach whichever list remains non-empty. Time $O(n + m)$, Space $O(1)$.

### 3.3 Reverse Nodes in K-Group (Hard Classic!)
**Idea**:
1. Check if at least `k` nodes remain ahead (`kth = get_kth(group_prev, k)`). If not, stop (leave trailing `< k` nodes as-is).
2. Save `group_next = kth.next`.
3. Reverse the `k` nodes starting at `group_prev.next` using `prev = group_next` (so the new tail automatically connects to the next group!).
4. Rewire `group_prev.next = kth` and advance `group_prev` to the old first node of that group.
Time: $O(n)$, Space: $O(1)$.

---

## 4. Fast & Slow Pointer Technique (Tortoise & Hare)

### 4.1 Find Middle Node
- `slow` moves 1 step, `fast` moves 2 steps (`while fast and fast.next:`).
- When `fast` hits the end, `slow` is at the exact middle! (For even length `[1,2,3,4]`, `fast` starting at `head` puts `slow` at second middle `3`; starting `fast = head.next` puts `slow` at first middle `2`—super handy when splitting a list for Merge Sort!)

### 4.2 Delete Nth Node from End in ONE Pass
- Put a **fixed gap of `N` steps** between `fast` and `slow` starting from `dummy`!
- Move `fast` ahead `N + 1` steps, then move both `slow` and `fast` 1 step at a time until `fast` is `None`.
- Now `slow` sits *right before* the node to delete $\implies$ `slow.next = slow.next.next`!

### 4.3 Floyd's Cycle Detection & Loop Removal (With Mathematical Proof!)
**Step 1 — Detect Cycle**:
Move `slow += 1`, `fast += 2`. If `fast` hits `None`, no cycle. If there's a cycle of length $C$, inside the loop `fast` closes the gap by `2 - 1 = 1` node per step, so **they are guaranteed to collide**!

**Step 2 — Find Start of Loop & Remove Loop**:
Once `slow == fast`, reset `slow = head` and move **both** `slow` and `fast` **1 step at a time**. The node where they meet next is the **exact entrance of the loop**! (To remove the loop, track `prev` of `fast` just before meeting, or loop around once to find the node whose `.next == entry`, and set `.next = None`.)

**WHY Does Resetting `slow = head` Work? (Classic Viva Proof!)**
Let:
- $L$ = distance from `head` to cycle entry.
- $X$ = distance from cycle entry to meeting point.
- $C$ = cycle circumference.

At collision:
- `slow` traveled $d_{\text{slow}} = L + X$
- `fast` traveled $d_{\text{fast}} = L + X + kC$ (for some integer $k \ge 1$ loops)
Since `fast` goes $2\times$ speed:
$$2(L + X) = L + X + kC \implies L + X = kC \implies L = kC - X = (k - 1)C + (C - X)$$
Look at what $(C - X)$ is: it is the remaining distance from the meeting point **forward back to the cycle entry**!
So walking $L$ steps from `head` AND walking $L$ steps forward from the meeting point reach the cycle entry **at the exact same moment**!

### 4.4 Other Practical Manipulations
- **Rotate Linked List by `k`**: Connect `tail.next = head` to make it circular, compute `k = k % length`, walk `length - k - 1` steps to find `new_tail`, set `new_head = new_tail.next`, break `new_tail.next = None`.
- **Remove Duplicates from Sorted List**:
  - Keep 1 copy: `if curr.val == curr.next.val: curr.next = curr.next.next`.
  - Remove *all* nodes with duplicates (keep 0 copies): use `dummy` + skip whole equal blocks whenever `head.val == head.next.val`.
- **Palindrome Linked List ($O(1)$ space)**: Find middle $\to$ reverse second half $\to$ compare both halves $\to$ (optionally restore).

---

## 5. Viva Questions
1. **Q: Why is Merge Sort preferred over Quick Sort for Linked Lists?**
   - **A**: Linked Lists lack $O(1)$ random access (hurting QuickSort's Hoare swaps and cache locality), whereas Merge Sort merges sequentially using just pointer relinking in **$O(1)$ auxiliary space** (instead of $O(n)$)!
2. **Q: Why can't Binary Search work efficiently on a Linked List?**
   - **A**: Finding the middle node takes $O(n)$ steps, turning $T(n) = T(n/2) + O(n) = O(n)$—no better than Linear Search!
3. **Q: Delete a node in an SLL when you are ONLY given a pointer to that node (not `head`, and not the tail)?**
   - **A**: Copy `node.next.val` into `node.val`, then bypass `node.next = node.next.next` in $O(1)$!
