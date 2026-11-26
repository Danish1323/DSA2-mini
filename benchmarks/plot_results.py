import csv
import os
import matplotlib.pyplot as plt


def load_results(csv_path):
    rows = []
    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append({
                "n": int(r["n"]),
                "workload": r["workload"],
                "engine": r["engine"],
                "build_ms": float(r["build_ms"]),
                "ops_ms": float(r["ops_ms"]),
                "total_ms": float(r["total_ms"]),
                "peak_kb": float(r["peak_kb"]),
            })
    return rows


def plot_workloads(rows, out_dir):
    workloads = ["static", "balanced", "update_heavy"]
    titles = {
        "static": "Static Workload (0% Updates, 100% Queries)",
        "balanced": "Balanced Workload (50% Updates, 50% Queries)",
        "update_heavy": "Update-Heavy Workload (90% Updates, 10% Queries)",
    }
    engines = ["BruteForce", "PrefixSum", "FenwickTree", "SegmentTree"]

    fig, axes = plt.subplots(1, 3, figsize=(16, 5), sharey=False)
    for ax, w in zip(axes, workloads):
        for eng in engines:
            pts = [r for r in rows if r["workload"] == w and r["engine"] == eng]
            pts.sort(key=lambda x: x["n"])
            xs = [p["n"] for p in pts]
            ys = [p["ops_ms"] for p in pts]
            ax.plot(xs, ys, marker="o", label=eng)

        ax.set_title(titles[w])
        ax.set_xlabel("Array Size (N)")
        ax.set_ylabel("Operations Time (ms)")
        ax.grid(True, linestyle="--", alpha=0.5)
        ax.legend()

    plt.tight_layout()
    out_path = os.path.join(out_dir, "workload_comparison.png")
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Saved {out_path}")


def plot_memory(rows, out_dir):
    engines = ["BruteForce", "PrefixSum", "FenwickTree", "SegmentTree"]
    plt.figure(figsize=(8, 5))
    for eng in engines:
        pts = [r for r in rows if r["workload"] == "balanced" and r["engine"] == eng]
        pts.sort(key=lambda x: x["n"])
        xs = [p["n"] for p in pts]
        ys = [p["peak_kb"] for p in pts]
        plt.plot(xs, ys, marker="s", label=eng)

    plt.title("Peak Auxiliary Memory vs Array Size (N)")
    plt.xlabel("Array Size (N)")
    plt.ylabel("Peak Memory (KB)")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    out_path = os.path.join(out_dir, "memory_comparison.png")
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Saved {out_path}")


def main():
    csv_path = os.path.join("benchmarks", "results.csv")
    if not os.path.exists(csv_path):
        print("results.csv not found. Run benchmarks/run_benchmarks.py first.")
        return
    rows = load_results(csv_path)
    plot_workloads(rows, "benchmarks")
    plot_memory(rows, "benchmarks")


if __name__ == "__main__":
    main()
