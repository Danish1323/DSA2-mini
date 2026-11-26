import csv
import os
import random
import time
import tracemalloc

from src.brute_force import BruteForce
from src.prefix_sum import PrefixSum
from src.fenwick_tree import FenwickTree
from src.segment_tree import SegmentTree

ENGINES = [
    ("BruteForce", BruteForce),
    ("PrefixSum", PrefixSum),
    ("FenwickTree", FenwickTree),
    ("SegmentTree", SegmentTree),
]


def generate_ops(n, num_ops, update_ratio, seed=42):
    rng = random.Random(seed)
    ops = []
    for _ in range(num_ops):
        if rng.random() < update_ratio:
            idx = rng.randint(0, n - 1)
            val = rng.randint(0, 10000)
            ops.append(("U", idx, val))
        else:
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            ops.append(("Q", l, r))
    return ops


def measure_engine(EngineClass, arr, ops):
    # Measure build time and memory
    tracemalloc.start()
    t0 = time.perf_counter_ns()
    eng = EngineClass(arr)
    t1 = time.perf_counter_ns()
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    build_ms = (t1 - t0) / 1_000_000.0
    peak_kb = peak_bytes / 1024.0

    # Measure operations time
    t2 = time.perf_counter_ns()
    for op in ops:
        if op[0] == "U":
            eng.update(op[1], op[2])
        else:
            eng.query(op[1], op[2])
    t3 = time.perf_counter_ns()

    ops_ms = (t3 - t2) / 1_000_000.0
    return build_ms, ops_ms, peak_kb


def main():
    sizes = [500, 1000, 5000, 10000, 25000]
    workloads = [
        ("static", 0.0),
        ("balanced", 0.5),
        ("update_heavy", 0.9),
    ]
    num_ops = 2000
    repeats = 3

    os.makedirs("benchmarks", exist_ok=True)
    out_csv = os.path.join("benchmarks", "results.csv")

    rows = []
    for n in sizes:
        rng = random.Random(100 + n)
        arr = [rng.randint(0, 10000) for _ in range(n)]

        for w_name, ratio in workloads:
            ops = generate_ops(n, num_ops, ratio, seed=200 + n)

            for name, EngineClass in ENGINES:
                build_times = []
                ops_times = []
                mem_kbs = []

                for _ in range(repeats):
                    b_ms, o_ms, m_kb = measure_engine(EngineClass, arr, ops)
                    build_times.append(b_ms)
                    ops_times.append(o_ms)
                    mem_kbs.append(m_kb)

                avg_build = sum(build_times) / repeats
                avg_ops = sum(ops_times) / repeats
                avg_mem = sum(mem_kbs) / repeats

                rows.append({
                    "n": n,
                    "workload": w_name,
                    "num_ops": num_ops,
                    "engine": name,
                    "build_ms": round(avg_build, 4),
                    "ops_ms": round(avg_ops, 4),
                    "total_ms": round(avg_build + avg_ops, 4),
                    "peak_kb": round(avg_mem, 2),
                })
                print(
                    f"N={n:<6} | {w_name:<12} | {name:<12} | "
                    f"build={avg_build:7.3f}ms | ops={avg_ops:8.3f}ms | mem={avg_mem:7.1f}KB"
                )

    with open(out_csv, "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["n", "workload", "num_ops", "engine", "build_ms", "ops_ms", "total_ms", "peak_kb"],
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nSaved benchmark results to {out_csv}")


if __name__ == "__main__":
    main()
