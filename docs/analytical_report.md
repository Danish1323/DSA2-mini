# Analytical Report: Range Sum Query Engine

## 1. Experimental Setup
- **Language & Environment**: Python 3.12 (`uv` virtual environment)
- **Timing**: `time.perf_counter_ns()` (averaged over 3 runs per configuration)
- **Memory**: `tracemalloc.get_traced_memory()` (peak traced memory during initialization in KB)
- **Array Sizes ($N$)**: 500, 1,000, 5,000, 10,000, 25,000
- **Operations per run**: 2,000
- **Workloads**:
  1. **Static**: 0% updates, 100% queries
  2. **Balanced**: 50% updates, 50% queries
  3. **Update-Heavy**: 90% updates, 10% queries

*(Full raw data is in [results.csv](file:///Users/danishshaikh1423/Desktop/DSA_mini/benchmarks/results.csv).)*

---

## 2. Benchmark Results Summary (Operations Time & Build Time in ms, 2,000 ops)

### 2.1 Static Workload (0% Updates, 100% Queries)
| $N$ | BruteForce `ops` (ms) | PrefixSum `ops` (ms) | FenwickTree `ops` (ms) | SegmentTree `ops` (ms) |
|---:|---:|---:|---:|---:|
| 500 | 4.291 | **0.134** | 0.876 | 3.211 |
| 1,000 | 14.157 | **0.128** | 0.930 | 3.748 |
| 5,000 | 44.183 | **0.136** | 1.104 | 5.132 |
| 10,000 | 90.749 | **0.132** | 1.212 | 5.528 |
| 25,000 | 226.978 | **0.162** | 1.402 | 6.508 |

### 2.2 Balanced Workload (50% Updates, 50% Queries)
| $N$ | BruteForce `ops` (ms) | PrefixSum `ops` (ms) | FenwickTree `ops` (ms) | SegmentTree `ops` (ms) |
|---:|---:|---:|---:|---:|
| 500 | 2.019 | 8.402 | **0.781** | 2.610 |
| 1,000 | 4.453 | 16.488 | **0.909** | 3.219 |
| 5,000 | 22.691 | 80.885 | **1.154** | 4.632 |
| 10,000 | 46.654 | 162.823 | **1.210** | 5.184 |
| 25,000 | 114.113 | 421.709 | **1.398** | 5.875 |

### 2.3 Update-Heavy Workload (90% Updates, 10% Queries)
| $N$ | BruteForce `ops` (ms) | PrefixSum `ops` (ms) | FenwickTree `ops` (ms) | SegmentTree `ops` (ms) |
|---:|---:|---:|---:|---:|
| 500 | **0.415** | 13.534 | 0.618 | 1.917 |
| 1,000 | 0.925 | 31.360 | **0.768** | 2.580 |
| 5,000 | 4.570 | 155.244 | **0.979** | 3.403 |
| 10,000 | 9.502 | 304.310 | **1.015** | 3.816 |
| 25,000 | 22.932 | 741.446 | **1.132** | 4.374 |

### 2.4 Build Time (`build_ms`) and Peak Auxiliary Memory (`peak_kb`)
| $N$ | BruteForce build / mem | PrefixSum build / mem | FenwickTree build / mem | SegmentTree build / mem |
|---:|---:|---:|---:|---:|
| 500 | 0.002 ms / 4.3 KB | 0.164 ms / 23.9 KB | 1.079 ms / 23.8 KB | 0.905 ms / 35.8 KB |
| 1,000 | 0.003 ms / 8.2 KB | 0.413 ms / 47.3 KB | 2.792 ms / 47.0 KB | 2.256 ms / 71.0 KB |
| 5,000 | 0.008 ms / 39.3 KB | 2.339 ms / 234.7 KB | 20.960 ms / 232.6 KB | 12.669 ms / 352.3 KB |
| 10,000 | 0.011 ms / 78.4 KB | 4.754 ms / 469.1 KB | 45.912 ms / 465.0 KB | 25.937 ms / 703.9 KB |
| 25,000 | 0.030 ms / 195.5 KB | 12.286 ms / 1172.2 KB | 127.573 ms / 1162.6 KB | 65.954 ms / 1758.7 KB |

---

## 3. Visual Charts
- Workload runtime comparison: [workload_comparison.png](file:///Users/danishshaikh1423/Desktop/DSA_mini/benchmarks/workload_comparison.png)
- Peak memory comparison: [memory_comparison.png](file:///Users/danishshaikh1423/Desktop/DSA_mini/benchmarks/memory_comparison.png)

---

## 4. Interpretation of Observed Trends & Surprising Results
1. **Static Workload**: `PrefixSum` stays flat at ~0.13–0.16 ms across all $N$ because every query is $O(1)$. `BruteForce` grows linearly and hits 226.98 ms at $N = 25,000$.
2. **Balanced & Update-Heavy Workloads**: `PrefixSum` becomes the slowest structure (421.7 ms balanced, 741.4 ms update-heavy at $N = 25,000$) because each update rebuilds the prefix suffix in $O(N)$.
3. **Fenwick Tree vs. Segment Tree**: During operations, `FenwickTree` is ~4–5× faster than `SegmentTree` (1.40 ms vs 5.88 ms at $N = 25,000$ balanced) because it uses a tight iterative loop with bitwise math instead of recursive function calls.
4. **Surprising Result — Build Time**: `FenwickTree` takes ~127 ms to build at $N = 25,000$, nearly **2× slower** than `SegmentTree` (~66 ms). This happens because our constructor builds the BIT by calling `_add(i, arr[i])` $N$ times ($O(N \log N)$), whereas `SegmentTree._build` runs in $O(N)$. If total runtime includes build time and only 2,000 ops are executed, `SegmentTree` (`71.8 ms` total) finishes before `FenwickTree` (`129.0 ms` total) unless an $O(N)$ BIT build is used.
5. **Surprising Result — Memory Overlap**: In `memory_comparison.png`, `PrefixSum` (`1172.2 KB`) and `FenwickTree` (`1162.6 KB`) overlap closely, while `BruteForce` uses only `195.5 KB` (6× less, not 2× less). In Python, `list(arr)` only copies 8-byte pointers to existing integer objects, whereas `PrefixSum` and `FenwickTree` allocate $N$ brand-new Python `int` objects (~28 bytes each) for the stored sums.

---

## 5. Scenario-Specific Analysis & Limitations
- **How update-to-query ratio changes the best choice**:
  - **0% updates (static)**: **Prefix Sum** ($O(1)$ query).
  - **Tiny $N$ ($\le 500$) with $\ge 90\%$ updates**: **Brute Force** can match or beat trees in raw ms due to zero overhead.
  - **General dynamic workloads (large $N$, mixed updates & queries)**: **Fenwick Tree** for best per-operation speed and $O(N)$ memory, or **Segment Tree** if fast $O(N)$ construction or richer queries are needed.
- **Limitations & Safeguards**:
  - **Non-invertible queries**: Fenwick Tree relies on `pref(r) - pref(l - 1)`. It cannot answer `range_min` or `range_max`; **Segment Tree** is required for those.
  - **Fixed array size**: All four implementations assume a fixed $N$ (no appending new daily meter readings without rebuilding).
  - **Range updates**: Updating a range of days (e.g., applying a tariff adjustment to days `[l, r]`) takes $O((r-l+1)\log N)$ here; a Segment Tree with lazy propagation would be needed for $O(\log N)$ range updates.

---

## 6. Recommendation
For the **utility-meter range-sum engine**, **Fenwick Tree** is the best choice when the dataset is initialized once and serves many mixed updates and range-sum queries (~1.4 ms for 2,000 operations at $N = 25,000$, using ~1.16 MB). For static historical reports with no updates, use **Prefix Sum**. If the system later needs range min/max queries, range updates, or faster $O(N)$ initialization on short-lived datasets, use **Segment Tree** (or upgrade Fenwick Tree to $O(N)$ initialization).
