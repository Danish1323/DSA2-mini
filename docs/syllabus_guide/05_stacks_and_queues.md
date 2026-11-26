# 05. Stacks & Queues (DSA 1 — Modules 3 & 4)

## 1. Stacks (LIFO — Last In, First Out)

### 1.1 Analogy & Core Operations
Like a stack of dinner plates: you only add (`push`) or remove (`pop`) from the **top**.
- `push(x)`: $O(1)$ (amortized for dynamic array)
- `pop()`: $O(1)$
- `peek()` / `top()`: $O(1)$
- `is_empty()`: $O(1)$
- **Underflow**: Calling `pop()`/`peek()` on an empty stack. **Overflow**: `push()` on a fixed-size full array stack.

### 1.2 Stack Applications (Explicitly in DSA 1 Syllabus)
1. **Function Call Stack & Recursion**: Every function call pushes a stack frame (local vars, return address). Too deep $\implies$ `StackOverflowError` / `RecursionError`.
2. **Balanced Parentheses**: Push opening brackets `(`, `[`, `{`. On closing bracket, stack must be non-empty and `top` must match. At end, stack must be empty.
3. **Expression Notations & Conversion**:
   - **Infix**: `A + B * C` (human-readable, needs precedence rules & parentheses).
   - **Postfix (Reverse Polish / RPN)**: `A B C * +` (no parentheses needed, left-to-right stack evaluation!).
   - **Prefix (Polish)**: `+ A * B C`.
   - **Infix $\to$ Postfix (Shunting-Yard Algorithm)**:
     - Operand $\to$ append to output.
     - `(` $\to$ push to operator stack.
     - `)` $\to$ pop operators to output until `(` is popped.
     - Operator `op` $\to$ pop operators from stack with **higher or equal precedence** (Wait: if `^` is right-associative, only pop strictly higher!), then push `op`.
     - End $\to$ pop remaining operators.
   - **Evaluate Postfix**:
     - Scan left-to-right: push operands; on operator `op`, pop `b` (right) then `a` (left), push `a op b`! (Watch order for `-` and `/`!)

### 1.3 Advanced Interview Pattern: Monotonic Stack
A stack whose elements stay strictly **increasing** or **decreasing**.
- **Use whenever a problem asks**: *"Next Greater Element"*, *"Previous Smaller Element"*, *"Daily Temperatures"*, *"Stock Span"*, *"Largest Rectangle in Histogram"*.
- **Why $O(n)$?** Every element is pushed **once** and popped **at most once** $\implies 2n$ operations total!
- **Next Greater Element Template**:
  ```python
  ans = [-1] * len(nums)
  stack = []  # stores indices waiting for a greater element
  for i, x in enumerate(nums):
      while stack and nums[stack[-1]] < x:
          ans[stack.pop()] = x
      stack.append(i)
  ```
- **Min-Stack ($O(1)$ `getMin()`)**: Store `(val, min_so_far)` pairs on the stack, or maintain an auxiliary `min_stack` pushing whenever `x <= min_stack[-1]`.

---

## 2. Queues (FIFO — First In, First Out)

### 2.1 Analogy & The Array Implementation Trap
Like a ticket counter line: `enqueue` at the `rear`, `dequeue` from the `front`.
- **Naive Array Trap**: If you use a Python `list` and do `list.pop(0)`, shifting all remaining elements left costs **$O(n)$** per dequeue!
- **Real Queue Options**:
  1. Doubly Linked List / Python `collections.deque` (`append` + `popleft` = **$O(1)$**).
  2. **Circular Queue** on a fixed-size array!

### 2.2 Circular Queue (Ring Buffer)
Reuse emptied slots at the front by wrapping indices around with **modulo arithmetic**:
- `rear = (rear + 1) % capacity`
- `front = (front + 1) % capacity`
- **Full vs. Empty Ambiguity**: If `front == rear` means empty, what happens when you fill all `capacity` slots and `rear` wraps back to `front`?
  - **Fix 1**: Maintain a `size` counter (`size == 0` empty, `size == capacity` full).
  - **Fix 2**: Leave 1 sentinel slot empty (`(rear + 1) % capacity == front` means full).
- **Applications**: CPU task scheduling, printer buffers, keyboard buffers, **BFS (Breadth-First Search)**.

### 2.3 Deque (Double-Ended Queue)
Supports $O(1)$ insertion and deletion at **BOTH ends** (`append`, `appendleft`, `pop`, `popleft`).
- **Advanced Pattern — Monotonic Deque (Sliding Window Maximum)**:
  - Maintain indices in decreasing order of value inside a deque:
    1. Pop from front if index is outside window (`dq[0] <= i - k`).
    2. Pop from back while `nums[dq[-1]] <= nums[i]` (useless smaller elements!).
    3. Push `i` at back; front `nums[dq[0]]` is the window maximum in **$O(n)$ total**!

---

## 3. Classic Cross-Structure Designs
1. **Queue Using 2 Stacks (`in_stack`, `out_stack`)**:
   - `enqueue(x)`: push to `in_stack` ($O(1)$).
   - `dequeue()`: if `out_stack` is empty, pour everything from `in_stack` into `out_stack` (reversing order!). Pop `out_stack`. Each element moves at most once $\implies$ **$O(1)$ amortized**!
2. **Stack Using 1 Queue**:
   - On `push(x)`: enqueue `x`, then rotate the previous `size - 1` elements from front to back! Push is $O(n)$, Pop is $O(1)$.

---

## 4. Viva Questions
1. **Q: Why do computers prefer Postfix over Infix internally?**
   - **A**: Postfix needs zero parentheses and zero precedence tables—a single left-to-right scan with one stack evaluates any expression unambiguously.
2. **Q: Difference between Linear Queue and Circular Queue?**
   - **A**: Linear queue suffers from **false overflow** (space freed at the front after dequeues cannot be reused once `rear == capacity - 1`). Circular queue wraps around via `% capacity`.
3. **Q: What is Priority Queue? Is it FIFO?**
   - **A**: No! A Priority Queue serves the element with highest/lowest **priority** first (not arrival time), usually implemented using a **Heap** ($O(\log n)$), not a simple queue.
