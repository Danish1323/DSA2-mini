# 02. Searching & Sorting Algorithms (DSA 1 — Module 2)

## 1. Searching Algorithms

### 1.1 Linear Search
- **Idea**: Scan elements left to right until `arr[i] == target`.
- **Precondition**: None (works on unsorted arrays, linked lists).
- **Complexity**: Best $O(1)$ (first item), Avg/Worst $O(n)$, Space $O(1)$.

### 1.2 Binary Search (And Why It's Actually Much Bigger Than "Sorted Arrays")
- **Idea**: Repeatedly halve the search space by checking the middle element `mid`.
- **Precondition**: **Monotonicity** — if condition $P(x)$ is False/True across the domain, there is a clean split `[False, ..., False, True, ..., True]`.
- **Complexity**: Best $O(1)$, Avg/Worst $O(\log n)$, Iterative Space $O(1)$ / Recursive Space $O(\log n)$.

#### Overflow-Safe Midpoint Formula
- In C++/Java, `(low + high) // 2` can integer-overflow when `low + high > INT_MAX`.
- Always know: `mid = low + (high - low) // 2`!

#### Three Essential Binary Search Patterns
1. **Exact Match**:
   ```python
   l, r = 0, len(arr) - 1
   while l <= r:
       mid = l + (r - l) // 2
       if arr[mid] == target:
           return mid
       elif arr[mid] < target:
           l = mid + 1
       else:
           r = mid - 1
   return -1
   ```
2. **Lower Bound (First index where `arr[i] >= target`)**:
   ```python
   l, r = 0, len(arr)   # note r = n (answer could be n)
   while l < r:
       mid = l + (r - l) // 2
       if arr[mid] >= target:
           r = mid      # mid might be the answer, keep it
       else:
           l = mid + 1
   return l
   ```
3. **Binary Search on Answer (Advanced Pattern)**:
   - Whenever a problem asks *"Minimize the maximum..."* or *"Maximize the minimum..."* and you can write a helper `can_do(x)` that is monotonic (True for larger `x`, False for smaller `x`):
   - **Classic Problems**: *Koko Eating Bananas*, *Allocate Minimum Pages*, *Aggressive Cows*, *Capacity To Ship Packages Within D Days*, *Search in Rotated Sorted Array*.

---

## 2. Three Key Properties of Sorting Algorithms
1. **In-Place**: Uses $O(1)$ (or $O(\log n)$ stack) extra memory, modifying the array directly instead of allocating an $O(n)$ copy.
2. **Stable**: Equal elements keep their **original relative order** (`(80, "Alice")` before `(80, "Bob")` stays in that order). Crucial when sorting by multiple keys (e.g., sort by name, then stably sort by score).
3. **Adaptive**: Runs faster when input is already nearly sorted (e.g., Insertion Sort drops to $O(n)$!).

---

## 3. Elementary $O(n^2)$ Sorts

### 3.1 Bubble Sort
- **Mental Model**: Heavy bubbles sink to the bottom; each pass compares adjacent `arr[j]` and `arr[j+1]` and swaps if out of order, locking the largest remaining element at the end.
- **Optimization**: Add a `swapped` flag—if a full pass does 0 swaps, array is sorted $\implies$ **Best case becomes $O(n)$**.
- **Properties**: Stable, In-Place ($O(1)$), Adaptive (with `swapped` flag). Very slow in practice due to many swaps.

### 3.2 Selection Sort
- **Mental Model**: Scan the unsorted suffix `i..n-1` to find the **minimum** element, and swap it into position `i`.
- **Key Fact**: Does **at most $N - 1$ swaps total** (minimum writes among simple sorts—useful if writing to flash/EEPROM memory is expensive!).
- **Catch**: **NOT stable** (swapping a minimum over equal keys breaks order), **NOT adaptive** (best = avg = worst = $\Theta(n^2)$ comparisons!).

### 3.3 Insertion Sort
- **Mental Model**: Sorting playing cards in your hand—pick the next card `key = arr[i]` and slide larger sorted cards one spot right until `key` fits.
- **Why It's Secretly Awesome**:
  - Best case (already sorted) is $\Theta(n)$!
  - Number of shifts = **number of inversions** in the array.
  - Fastest sort for tiny arrays ($n \le 32$) because of cache locality and low overhead—that's why Python's **Timsort** and C++ **Introsort** switch to Insertion Sort on small subarrays!
- **Properties**: Stable, In-Place ($O(1)$), Adaptive.

---

## 4. Divide & Conquer $O(n \log n)$ Sorts

### 4.1 Merge Sort
- **Mental Model**: Split array in half recursively down to size 1 (trivially sorted), then **zip (merge)** two sorted halves together using a temporary array.
- **Recurrence**: $T(n) = 2T(n/2) + \Theta(n) \implies \Theta(n \log n)$ in **best, average, AND worst** cases!
- **Properties**: **Stable** (use `<=` when picking from left half during merge!), **NOT In-Place** ($O(n)$ temp array + $O(\log n)$ stack).
- **Best Use Cases**:
  - Sorting **Linked Lists** (you can merge in $O(1)$ extra pointer space—no $O(n)$ array needed!).
  - **External Sorting** (data doesn't fit in RAM, merge sorted chunks from disk).
  - **Counting Inversions** in $O(n \log n)$ (when `right[j] < left[i]`, add `len(left) - i` inversions!).

### 4.2 Quick Sort
- **Mental Model**: Pick a **pivot**, **partition** array so elements $\le \text{pivot}$ are on its left and $> \text{pivot}$ are on its right (pivot is now in its *final* sorted position!), then recursively sort left and right halves.
- **Partition Schemes**:
  - **Lomuto**: Pivot = last element, single forward index `i`. Simple to code, degrades on duplicates.
  - **Hoare**: Two pointers moving inward from both ends. Does ~3× fewer swaps on average!
- **Complexity**:
  - **Best / Average**: $\Theta(n \log n)$ (balanced splits).
  - **Worst Case**: $\Theta(n^2)$! Happens when pivot is always the min or max (e.g., **already sorted** array if you deterministically pick first/last element!).
  - **Fix for Worst Case**: **Randomized pivot** (expected $O(n \log n)$ for ALL inputs) or **Median-of-Three**.
- **Properties**: **In-Place** ($O(\log n)$ average stack space, $O(n)$ worst stack space—tail-call optimization on the smaller half guarantees $O(\log n)$ stack!), **NOT Stable**.
- **Why is QuickSort usually faster than MergeSort on arrays in practice?** Cache locality (contiguous in-place scanning) and no $O(n)$ heap allocation per merge!

---

## 5. Master Comparison Table

| Algorithm | Best | Average | Worst | Aux Space | Stable? | In-Place? |
|---|---|---|---|---|---|---|
| Bubble Sort | $O(n)$* | $O(n^2)$ | $O(n^2)$ | $O(1)$ | Yes | Yes |
| Selection Sort | $O(n^2)$ | $O(n^2)$ | $O(n^2)$ | $O(1)$ | No | Yes |
| Insertion Sort | $O(n)$ | $O(n^2)$ | $O(n^2)$ | $O(1)$ | Yes | Yes |
| Merge Sort | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ | Yes | No |
| Quick Sort | $O(n \log n)$ | $O(n \log n)$ | $O(n^2)$ | $O(\log n)$ avg | No | Yes |
| Heap Sort | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n)$ | $O(1)$ | No | Yes |

*\*Bubble sort is $O(n)$ best case only with the early-exit `swapped` check.*

---

## 6. Classic Problems & Approaches
1. **Search in Rotated Sorted Array**: At least one half (`[l..mid]` or `[mid..r]`) is *always* strictly sorted—check which half is sorted and test if `target` lies inside it!
2. **Sort Colors (Dutch National Flag / 0s, 1s, 2s)**: Three pointers (`low`, `mid`, `high`) partition in one pass $O(n)$, $O(1)$ space.
3. **Kth Largest Element (Quickselect)**: Run QuickSort's partition, recurse *only* into the side containing index `n - k`. Average time $O(n)$ ($n + n/2 + n/4 + \dots = 2n$)!
4. **Count Inversions**: Merge Sort + count cross-inversions during merge step in $O(n \log n)$.
5. **Merge Intervals**: Sort by start time $O(n \log n)$, then sweep linearly merging overlapping intervals.

---

## 7. Viva Questions
1. **Q: Lower bound for any comparison-based sort?**
   - **A**: $\Omega(n \log n)$ (decision tree has $n!$ leaves $\implies$ height $\ge \log_2(n!) = \Omega(n \log n)$). Only non-comparison sorts (Counting, Radix, Bucket Sort) can beat this in $O(n + k)$ under restricted key domains.
2. **Q: Can you make QuickSort stable?**
   - **A**: Not without losing its $O(1)$/$O(\log n)$ in-place property (you'd need $O(n)$ auxiliary memory or attach original indices).
3. **Q: What does Python's built-in `sort()` use?**
   - **A**: **Timsort** (hybrid of Merge Sort + Insertion Sort), which exploits already-sorted "runs" in real-world data, is **stable**, and runs in $O(n \log n)$ worst / $O(n)$ best!
