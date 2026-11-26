# 03. Arrays & Array Optimization Techniques (DSA 1 Module 3 + DSA 2 Module I)

## 1. Array Fundamentals (DSA 1)
- **Memory Layout**: Elements stored in **contiguous** memory cells:
  $$\text{Address}(A[i]) = \text{Base\_Address} + i \times \text{size\_of\_element}$$
  This formula gives **$O(1)$ random access**!
- **Static vs. Dynamic Arrays (`list` in Python / `vector` in C++)**:
  - Static: Fixed capacity at creation.
  - Dynamic: Allocates a larger block (usually $2\times$ or $1.5\times$) and copies elements over when full. So `append()` is $O(n)$ occasionally, **$O(1)$ amortized**!
- **Basic Operation Complexities**:
  - Access/Update at index `i`: $O(1)$
  - Insert/Delete at end: $O(1)$ amortized
  - Insert/Delete at beginning or middle `i`: **$O(n)$** (must shift `n - i` elements to preserve contiguity!).

---

## 2. Pattern 1: Two-Pointer Technique (DSA 2 — Module I)
**Core Idea**: Instead of nested loops ($O(n^2)$) checking all pairs `(i, j)`, exploit **sorted order** or **structural monotonicity** so two indices sweep the array in **$O(n)$** total steps (each pointer moves at most $n$ times!).

### Variant A: Opposite Ends (`left = 0`, `right = n - 1`)
Used on **sorted arrays** or symmetry checks:
- **Example: Two Sum II (Sorted Array)**:
  - `s = arr[l] + arr[r]`.
  - If `s == target`: done!
  - If `s < target`: need a larger sum $\implies$ `l += 1` (since `r` is already at max possible!).
  - If `s > target`: need a smaller sum $\implies$ `r -= 1`.
- **Example: Container With Most Water** (Practical):
  - Area = `(r - l) * min(h[l], h[r])`.
  - **Why always move the shorter wall?** Moving the taller wall inward decreases width `(r - l)` and height stays capped by the shorter wall, so area can *only* shrink! Moving the shorter wall is the only chance to find a taller line.

### Variant B: Same Direction (`slow` and `fast` pointers)
Used for **in-place array filtering/compaction**:
- **Example: Remove Duplicates from Sorted Array** (Practical):
  - `slow` marks the end of the unique prefix; `fast` explores ahead.
  ```python
  if not nums: return 0
  slow = 0
  for fast in range(1, len(nums)):
      if nums[fast] != nums[slow]:
          slow += 1
          nums[slow] = nums[fast]
  return slow + 1
  ```
  Time: $O(n)$, Auxiliary Space: $O(1)$.

### Variant C: 3Sum (Reduce $k$-Sum to $(k-1)$-Sum)
- Sort array $O(n \log n)$, fix `i`, run opposite-end Two Pointers on `i+1 .. n-1` for `-nums[i]` (skipping duplicate values). Time: $O(n^2)$.

---

## 3. Pattern 2: Sliding Window Technique (DSA 2 — Module I)
**Core Idea**: When you want a **contiguous subarray/substring** satisfying some condition, don't recompute from scratch when shifting by 1—add the entering element on the right and remove the leaving element on the left!

### Variant A: Fixed-Size Window (Window size $= k$)
**Use when**: *"Maximum/average/sum of every contiguous subarray of size $k$."*
```python
def max_sum_subarray_k(arr, k):
    window_sum = sum(arr[:k])
    best = window_sum
    for right in range(k, len(arr)):
        window_sum += arr[right] - arr[right - k]
        best = max(best, window_sum)
    return best
```
Time: $O(n)$, Space: $O(1)$.

### Variant B: Variable-Size Window ("Expand Right, Shrink Left")
**Use when**: *"Longest/shortest contiguous subarray/substring where condition holds"* (usually requires non-negative values or monotonic constraint so shrinking left always helps restore validity!).
```python
left = 0
state = ... # sum, freq map, count
best = 0    # or inf for minimum window
for right in range(len(s)):
    # 1. Include s[right] into window state
    while window_is_invalid(state):   # (or while window_is_valid for shortest window)
        # 2. Remove s[left] from state
        left += 1
    best = max(best, right - left + 1)
```
**Why is a `while` inside a `for` still $O(n)$ and NOT $O(n^2)$?**
- Because `left` **only moves forward**! Across the entire run of the algorithm, `right` increments $n$ times and `left` increments at most $n$ times $\implies$ at most $2n$ operations = **$O(n)$ amortized**!

- **Practical: Longest Substring Without Repeating Characters**:
  - Store `last_seen[ch] = index`. If `ch` is already inside current window (`last_seen[ch] >= left`), jump `left = last_seen[ch] + 1` directly in $O(1)$!
- **Trap Question**: *"Can Variable Sliding Window find the Longest Subarray with Sum $= K$ if the array has NEGATIVE numbers?"*
  - **Answer**: **NO!** Shrinking `left` when elements can be negative doesn't guarantee the sum decreases—you lose monotonicity! For negative numbers, use **Prefix Sum + Hash Map**!

---

## 4. Pattern 3: Prefix Sum, Suffix Sum & Difference Arrays (DSA 2 — Module I)

### 4.1 Prefix Sum
- `pref[0] = 0`, `pref[i + 1] = pref[i] + arr[i]`.
- Range sum `[l, r]` = `pref[r + 1] - pref[l]` in **$O(1)$** after $O(n)$ preprocessing.
- **Prefix Sum + HashMap (The Negative-Number Lifesaver!)**:
  - *"Count subarrays with sum $= K$"*: Since $\text{sum}(l..r) = \text{pref}[r+1] - \text{pref}[l] = K \iff \text{pref}[l] = \text{pref}[r+1] - K$, keep a hash map `seen[prefix_val] = frequency` and add `seen[curr_sum - K]` at each step! Time: $O(n)$, works with negatives and zeros!

### 4.2 Suffix Sum
- Constructed right-to-left: `suff[n - 1] = arr[n - 1]`, `suff[i] = suff[i + 1] + arr[i]`.
- **Classic Combined Application — Product of Array Except Self / Pivot Index**:
  - **Find Pivot Index (Equilibrium Index)**: Index `i` where `left_sum == right_sum` $\iff$ `pref_before[i] == suff_after[i]`.
  - **Product Except Self (without division)**: Compute running prefix product left-to-right into `ans[i]`, then multiply by running suffix product right-to-left in $O(n)$ time, $O(1)$ extra space!

### 4.3 Difference Array (Dual of Prefix Sum!)
- **Problem**: Given $Q$ **range updates** *"Add `+val` to every element in `[l, r]`"*, then print the final array. Brute force takes $O(Q \cdot N)$.
- **Difference Array Trick**: Maintain `diff` of size `n + 1` initialized to `0`:
  - To add `val` to `[l, r]`: do just **two $O(1)$ updates**:
    `diff[l] += val` and `diff[r + 1] -= val`!
  - At the end, take the **prefix sum of `diff`** to reconstruct all final values in $O(n)$!
  - Total time: **$O(Q + N)$**!
  - **Real-world analogy**: People getting on a bus at stop `l` (`+val`) and getting off after stop `r` (`-val` at `r+1`). Running prefix sum gives exact passengers on the bus at every stop!

---

## 5. Pattern 4: Kadane's Algorithm & Variations (DSA 2 — Module I)
**Problem**: Find the contiguous subarray with the largest sum (handles negative numbers!).

### Intuition (Dynamic Programming in $O(1)$ Space!)
At each index `i`, ask: *"What is the best subarray **ending right here at `i`**?"*
There are only two choices:
1. Extend the previous best subarray ending at `i - 1`: `curr + arr[i]`.
2. Throw away the past baggage (if `curr < 0`, it only drags us down!) and start fresh at `arr[i]`.

```python
def kadane(arr):
    curr = best = arr[0]
    for x in arr[1:]:
        curr = max(x, curr + x)
        best = max(best, curr)
    return best
```
- **Why initialize `curr = best = arr[0]` instead of `0`?**
  - **All-Negative Array Trap!** For `[-5, -2, -9]`, starting `best = 0` wrongly returns `0` (empty subarray), whereas starting at `arr[0]` rightly returns `-2`!
- **Time**: $O(n)$, **Space**: $O(1)$.

### Key Variations of Kadane's
1. **Track Start & End Indices**: Whenever `x > curr + x`, reset `temp_start = i`; whenever `curr > best`, save `(temp_start, i)`.
2. **Maximum Sum Circular Subarray**: Either the max subarray doesn't wrap (`kadane(arr)`), OR it wraps around the boundary—meaning the *non-included* middle part is the **minimum sum subarray**! So answer = `max(max_kadane, total_sum - min_kadane)` (edge case: if all numbers are negative, `total_sum == min_kadane`, return `max_kadane`!).
3. **Maximum Product Subarray**: Since negative × negative = positive, track BOTH `curr_max` AND `curr_min` at each step!
4. **Best Time to Buy & Sell Stock**: Compute daily price differences `diff[i] = p[i] - p[i-1]` and run Kadane's (or equivalently track `min_price_so_far`)!

---

## 6. Viva Questions
1. **Q: Difference between Prefix Sum and Difference Array?**
   - **A**: Prefix Sum makes **range queries** $O(1)$ and range updates hard; Difference Array makes **range updates** $O(1)$ and reconstructs the array via a prefix sum at the end. They are mathematical inverses!
2. **Q: When does Sliding Window beat Prefix Sum, and vice versa?**
   - **A**: Sliding Window uses $O(1)$ space for non-negative monotonic constraints; Prefix Sum + HashMap handles negative values (non-monotonic sums) in $O(n)$ space.
