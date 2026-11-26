# 08. Hashing & File Organization (DSA 1 Module 6 + DSA 2 Module IV)

## 1. Hashing Fundamentals (DSA 2 — Module IV)

### Why Hashing?
Arrays give $O(1)$ lookup *only* if keys are small integers `0..N-1` (**Direct Address Table**). What if keys are strings (`"danish"`), 64-bit IDs, or sparse integers (`10^9`)?
**Solution**: A **Hash Function** $h(\text{key}) \to \{0, 1, \dots, m - 1\}$ maps huge keys into a compact table of size $m$, giving **$O(1)$ average** insert, search, and delete!

### Good Hash Function Properties
1. **Deterministic**: Same key *always* gives the same index.
2. **Uniform Distribution**: Spreads keys evenly across `0..m-1` to minimize collisions.
3. **Fast to compute**: $O(1)$ (or $O(\text{key length})$ for strings).

### Common Hash Functions
- **Division Method**: $h(k) = k \bmod m$. Choose $m$ to be a **prime number** far from powers of 2 (so patterns in low bits don't collide).
- **Multiplication Method**: $h(k) = \lfloor m \cdot ((k \cdot A) \bmod 1) \rfloor$ where $A \approx \frac{\sqrt{5}-1}{2} \approx 0.6180339$.
- **String Polynomial Rolling Hash**: $h(s) = \left(\sum s[i] \cdot p^i\right) \bmod m$ (e.g., $p = 31$ or $131$).

---

## 2. Collision Handling Techniques
By the **Pigeonhole Principle**, if keys exceed $m$ (or even with few keys—**Birthday Paradox**!), two distinct keys can hash to the same index: $h(k_1) = h(k_2)$. That is a **collision**.

### Method 1: Separate Chaining (Open Hashing)
Each bucket `table[i]` holds a **Linked List** (or dynamic array, or balanced tree in Java 8 `HashMap` when chain length $> 8$!).
- **Load Factor**: $\alpha = \frac{n}{m}$ (average chain length; $\alpha$ can even be $> 1$).
- **Complexity**: Average $O(1 + \alpha)$, Worst Case (all keys collide into 1 bucket!) $O(n)$.
- **Pros**: Simple deletion, handles high $\alpha$ gracefully. **Cons**: Extra pointer overhead, poor cache locality.

### Method 2: Open Addressing (Closed Hashing)
All keys live **directly inside the table array** ($\alpha \le 1$ always!). On collision at `h(k)`, probe a sequence of alternative slots $h_0, h_1, h_2, \dots$:

1. **Linear Probing**: $h(k, i) = (h'(k) + i) \bmod m$ (check `idx, idx+1, idx+2...`).
   - *Pros*: Best CPU cache locality!
   - *Cons*: **Primary Clustering** — long contiguous runs of occupied slots build up and keep growing faster!
2. **Quadratic Probing**: $h(k, i) = (h'(k) + c_1 i + c_2 i^2) \bmod m$ (e.g., $+1, +4, +9...$).
   - *Pros*: Fixes Primary Clustering.
   - *Cons*: **Secondary Clustering** (keys with the *same* initial hash follow the exact same probe sequence) and may fail to visit every empty slot unless $m$ is prime and $\alpha < 0.5$.
3. **Double Hashing**: $h(k, i) = (h_1(k) + i \cdot h_2(k)) \bmod m$ (where $h_2(k) \ne 0$ and $\gcd(h_2(k), m) = 1$).
   - *Pros*: Eliminates both primary and secondary clustering!

#### Open Addressing Deletion Trap ("Tombstones"!)
If you delete a key in Linear/Quadratic Probing by setting its slot to `EMPTY`, a future `search()` for a key that probed *past* that slot will stop early at `EMPTY` and falsely say "Not Found"!
**Fix**: Replace deleted slots with a **`DELETED` (Tombstone)** marker:
- `search()` treats `DELETED` as occupied (keeps probing).
- `insert()` can reuse `DELETED` slots!

### Load Factor ($\alpha = n / m$) & Rehashing
When $\alpha$ passes a threshold (e.g., `0.7` in Python `dict` / `0.75` in Java `HashMap`):
1. Allocate a new table of ~**$2\times$ size** (next prime).
2. **Rehash** every existing active key using the new $m$ (skipping tombstones!).
Single rehash costs $O(n)$, **amortized insert remains $O(1)$**.

---

## 3. File Organization Techniques (DSA 1 — Module 6)
Files live on **disk/secondary storage** (block/sector-based, slow random seeks), so DSA 1 explicitly teaches 3 classic file organizations:

### 3.1 Sequential File Organization
- Records are stored **one after another** (either unsorted pile or sorted by primary key).
- **Operations**:
  - Sequential batch processing (e.g., payroll for all employees): **Very Fast**.
  - Searching a single record: **$O(N)$** linear scan (or $O(\log N)$ disk reads if sorted, still slow).
  - Inserting/Deleting in sorted order: **Very Expensive** (requires rewriting/shifting the rest of the file or merging with a transaction file!).

### 3.2 Indexed Sequential Access Method (ISAM)
- Combines **sorted sequential data blocks** with a **multi-level sparse index** (like a static B+ tree / cylinder-track index!).
- **How it works**:
  1. Main data records are kept sorted in primary blocks.
  2. Index stores `(highest_key_in_block, block_address)` $\to$ small enough to search fast (or keep in RAM).
  3. **Overflow Area**: When new records arrive and a primary block is full, ISAM does *not* rewrite the whole file—it links overflow records via an overflow pointer chain!
- **Pros**: Supports **both** fast sequential scans (range queries) AND fast direct key lookup!
- **Cons**: Performance degrades over time if overflow chains get long (requires periodic reorganization; dynamic **B+ Trees** solved this cleanly!).

### 3.3 Direct Access (Hashed) File Organization
- Uses a **hash function** directly on a record's key to map it to a **disk bucket / block address**!
- **Pros**: **$O(1)$ disk seeks** for exact-match lookups (`WHERE id = 1042`).
- **Cons**: **Cannot do range queries** (`WHERE id BETWEEN 100 AND 200` scans every bucket!) and suffers from bucket overflows when file grows (solved by **Extendible Hashing** or **Linear Hashing**).

---

## 4. Classic Hashing Interview Problems
1. **Two Sum (Unsorted)**: Store `seen[val] = idx`; check if `target - x` is in `seen` $\implies O(n)$ time!
2. **Subarray Sum Equals $K$**: Prefix Sum + HashMap (`count[curr_sum - k]`) $\implies O(n)$.
3. **Longest Consecutive Sequence**: Put all numbers into a `set`. Only start counting upward from `x` if `x - 1` is **not** in the set (guarantees each streak is scanned once!) $\implies O(n)$.
4. **Group Anagrams**: Key = `tuple(sorted(word))` or 26-letter frequency tuple.
5. **LRU Cache ($O(1)$ `get` and `put`)**: Combine a **HashMap** (`key -> node`) for $O(1)$ lookup with a **Doubly Linked List** for $O(1)$ move-to-front and tail eviction!

---

## 5. Viva Questions
1. **Q: Why is `HashMap` / `dict` worst-case $O(n)$ even though everyone says $O(1)$?**
   - **A**: Adversarial or poor hash functions can map all $n$ keys to the same bucket (collision attack!). Languages randomize hash seeds (e.g., Python `PYTHONHASHSEED`) or treeify long chains (Java 8 switches chains $\ge 8$ to Red-Black Trees for $O(\log n)$ worst case).
2. **Q: Compare Chaining vs. Open Addressing.**
   - **A**: Chaining uses extra pointers, survives $\alpha > 1$, easy deletes. Open Addressing keeps data contiguous in one array (better cache speed), needs $\alpha < 0.7$, needs tombstones for deletes.
3. **Q: Compare Sequential, ISAM, and Direct Access files.**
   - **A**: Sequential = best for full-file batch reports; ISAM = best hybrid for both range queries + direct lookups (static index + overflow); Direct/Hash = fastest exact-key access, useless for range queries.
