# 01. Complexity Analysis & Algorithm Foundations (DSA 1 — Module 1)

## 1. What Is an Algorithm?
An **algorithm** is a finite, unambiguous, step-by-step procedure that transforms valid input into the desired output.

### Five Essential Characteristics (Knuth)
1. **Input**: Zero or more well-defined inputs.
2. **Output**: At least one produced result matching the specification.
3. **Definiteness**: Every step is crystal clear (no "pick a nice number").
4. **Finiteness**: Must terminate after a finite number of steps for *every* valid input.
5. **Effectiveness**: Every step is basic enough to execute in finite time with pencil and paper.

---

## 2. Why Don't We Measure Algorithms Only in Seconds?
If you run Bubble Sort on a supercomputer and Merge Sort on a 10-year-old laptop for $N = 100$, the supercomputer might finish first. Measuring raw seconds depends on CPU speed, language (C++ vs Python), compiler optimizations, and background OS tasks.

Instead, we use the **RAM (Random Access Machine) Model**:
- Simple operations (`+`, `-`, `*`, array indexing `a[i]`, assignment, comparison) take **1 unit of time**.
- Loops and function calls are **not** 1 unit—they equal the sum of their inner operations.
- We count **how the number of steps grows as input size $N \to \infty$**.

---

## 3. Asymptotic Notations: $O$, $\Omega$, and $\Theta$

Think of two functions: $T(n)$ (your algorithm's step count) and $g(n)$ (a clean reference curve like $n$ or $n^2$).

### 3.1 Big-O ($O$): Asymptotic Upper Bound ("At most this bad")
$$T(n) = O(g(n)) \iff \exists\, c > 0, n_0 \ge 1 \text{ such that } T(n) \le c \cdot g(n) \;\forall\, n \ge n_0$$
- **Analogy**: *"My commute takes **at most** 45 minutes."* (Could take 20, could take 45, won't exceed 45 for large traffic.)
- **Example**: $T(n) = 3n^2 + 10n + 50$. For $n \ge 10$, $3n^2 + 10n + 50 \le 5n^2$, so $T(n) = O(n^2)$ (with $c = 5, n_0 = 10$).
- **Common Mistake**: Saying "Big-O means worst-case"!
  - **Correction**: Best-case, average-case, and worst-case are **input scenarios**. $O, \Omega, \Theta$ are **mathematical bounds** you can put on *any* case! For instance, Insertion Sort's **best case** is $O(n)$ (in fact $\Theta(n)$), and its **worst case** is $\Theta(n^2)$.

### 3.2 Big-Omega ($\Omega$): Asymptotic Lower Bound ("At least this much")
$$T(n) = \Omega(g(n)) \iff \exists\, c > 0, n_0 \ge 1 \text{ such that } T(n) \ge c \cdot g(n) \;\forall\, n \ge n_0$$
- **Analogy**: *"Checking if a list has a target takes **at least** 1 step."*
- Comparison-based sorting has a theoretical lower bound of $\Omega(n \log n)$ in the worst case—no comparison sort can beat it!

### 3.3 Big-Theta ($\Theta$): Tight Bound ("Grows at the exact same rate")
$$T(n) = \Theta(g(n)) \iff T(n) = O(g(n)) \text{ AND } T(n) = \Omega(g(n))$$
- **Analogy**: *"Pinned between a floor and a ceiling of the same shape."*
- Merge Sort always takes $\Theta(n \log n)$ in best, average, and worst cases.

---

## 4. How to Calculate Complexity (Every Rule You Need)

### Rule 1: Drop Constants & Lower-Order Terms
$5n^3 + 200n^2 + 9999 \implies \Theta(n^3)$. Constants matter in real wall-clock time, not asymptotic growth.

### Rule 2: Sequential Blocks $\to$ Add (Take the Max)
```python
for i in range(n): ...       # O(n)
for i in range(n):
    for j in range(n): ...   # O(n^2)
```
Total = $O(n + n^2) = O(n^2)$.

### Rule 3: Nested Loops $\to$ Multiply (Careful with Dependent Limits!)
- **Independent**:
  ```python
  for i in range(n):
      for j in range(m): ...
  ```
  $\implies O(n \cdot m)$ (NOT $O(n^2)$ unless $n = m$!).
- **Triangular (Dependent)**:
  ```python
  for i in range(n):
      for j in range(i): ...
  ```
  Total iterations = $0 + 1 + 2 + \dots + (n-1) = \frac{n(n-1)}{2} = \Theta(n^2)$.
- **Multiplying/Dividing Loop Variable**:
  ```python
  i = 1
  while i < n:
      i *= 2
  ```
  $i$ takes values $1, 2, 4, 8, \dots, 2^k < n \implies k < \log_2 n \implies \Theta(\log n)$.
- **Harmonic Trap (Looks like $O(n^2)$, actually $O(n \log n)$!)**:
  ```python
  for i in range(1, n + 1):
      for j in range(i, n + 1, i):   # step is i!
          ...
  ```
  Work = $\frac{n}{1} + \frac{n}{2} + \frac{n}{3} + \dots + \frac{n}{n} = n \sum_{i=1}^n \frac{1}{i} = n \cdot H_n = \Theta(n \log n)$! (Used in Sieve of Eratosthenes variants and divisor counting.)

### Rule 4: Recursion & The Master Theorem
For divide-and-conquer recurrences $T(n) = a\,T(n/b) + f(n)$ where $a \ge 1, b > 1$:
Compare $f(n)$ against the "leaf work" $n^{\log_b a}$:
1. **Leaf-heavy**: If $f(n) = O(n^{\log_b a - \epsilon})$, then $T(n) = \Theta(n^{\log_b a})$.
   - *Example*: Binary tree DFS ($T(n) = 2T(n/2) + O(1)$): $n^{\log_2 2} = n^1$, $f(n) = 1 \implies \Theta(n)$.
2. **Balanced**: If $f(n) = \Theta(n^{\log_b a} \log^k n)$, then $T(n) = \Theta(n^{\log_b a} \log^{k+1} n)$.
   - *Example*: Merge Sort ($T(n) = 2T(n/2) + \Theta(n)$): $n^{\log_2 2} = n$, matches $f(n)$ ($k=0$) $\implies \Theta(n \log n)$.
   - *Example*: Binary Search ($T(n) = T(n/2) + \Theta(1)$): $n^{\log_2 1} = n^0 = 1$, matches $f(n) \implies \Theta(\log n)$.
3. **Root-heavy**: If $f(n) = \Omega(n^{\log_b a + \epsilon})$ (plus regularity), then $T(n) = \Theta(f(n))$.

**Subtract-and-conquer recurrences** (Master Theorem doesn't apply here—use recursion tree!):
- $T(n) = T(n-1) + O(1) \implies \Theta(n)$
- $T(n) = T(n-1) + O(n) \implies \Theta(n^2)$ (Selection sort / QuickSort worst case)
- $T(n) = 2T(n-1) + O(1) \implies \Theta(2^n)$ (Tower of Hanoi / naive Fibonacci)

---

## 5. Complexity Hierarchy & Scale Intuition (For $1\text{ second} \approx 10^8$ ops in C++ / $10^7$ in Python)

| Class | Name | Max $N$ for ~1s | Example |
|---|---|---|---|
| $O(1)$ | Constant | Any | Array index, Hash lookup (avg), Prefix Sum query |
| $O(\log n)$ | Logarithmic | $10^{18}+$ | Binary Search, Fenwick/Segment Tree query |
| $O(n)$ | Linear | $10^7 - 10^8$ | Kadane's, Two Pointers, Linear Search |
| $O(n \log n)$ | Linearithmic | $10^6$ | Merge Sort, Heap Sort, FFT |
| $O(n^2)$ | Quadratic | $5,000 - 10,000$ | Bubble/Insertion Sort, All-Pairs check |
| $O(2^n)$ | Exponential | $20 - 25$ | All subsets, Naive Fibonacci |
| $O(n!)$ | Factorial | $10 - 11$ | All permutations, TSP brute force |

---

## 6. Space Complexity & Time-Space Trade-Offs
- **Total Space vs. Auxiliary Space**:
  - **Total Space**: Input space + extra working space.
  - **Auxiliary Space**: **Extra** memory allocated by the algorithm (including **recursion call stack!**).
  - *Classic Trap*: Recursive Binary Search uses $O(\log n)$ auxiliary stack space; Iterative Binary Search uses $O(1)$ auxiliary space!
- **Time-Space Trade-Off Examples**:
  - **Prefix Sum**: Spends $O(N)$ extra memory to shrink range-sum queries from $O(N)$ to $O(1)$!
  - **Memoization (DP)**: Spends $O(N)$ table memory to shrink exponential $O(2^n)$ recursion down to $O(N)$.
  - **Hash Table**: Spends extra array slots (low load factor) to avoid collisions and get $O(1)$ lookup.
  - **When to prioritize Space**: Embedded devices / smart meters with tiny RAM $\to$ prefer in-place algorithms (Heap Sort $O(1)$ aux vs Merge Sort $O(N)$ aux; Fenwick $N+1$ vs Segment Tree $4N$).
  - **When to prioritize Time**: Real-time web APIs / high-frequency queries $\to$ cache/index in memory.

---

## 7. Viva & Exam Questions
1. **Q: If Algorithm A is $O(n)$ and Algorithm B is $O(n^2)$, is A *always* faster than B?**
   - **A**: No! For small $n$ (below the crossover point), $B$ can be faster if $A$ has large constant factors (e.g., in our project benchmarks, at $N=500$ update-heavy, $O(n)$-query `BruteForce` beat $O(\log n)$ `FenwickTree`!).
2. **Q: What is the space complexity of recursive DFS/Merge Sort?**
   - **A**: Never forget the **call stack**! At most `depth` stack frames exist simultaneously, so Merge Sort uses $O(N)$ temp array + $O(\log N)$ stack = $O(N)$; quick sort uses $O(\log N)$ avg / $O(N)$ worst stack space.
3. **Q: True or False: $2^{n+1} = O(2^n)$ and $2^{2n} = O(2^n)$?**
   - **A**: $2^{n+1} = 2 \cdot 2^n = O(2^n)$ (**True**—constant factor 2). $2^{2n} = (2^n)^2 = 4^n \ne O(2^n)$ (**False**—exponentially larger).
