# DSA2-mini

Case Study No. 01 — **Range Sum Query Engine** (Data Structures & Algorithms II).

## Approaches Implemented (`src/`)
- `BruteForce` — Naive array scan ($O(N)$ query, $O(1)$ update)
- `PrefixSum` — Static prefix-sum baseline ($O(1)$ query, $O(N)$ update)
- `FenwickTree` — Binary Indexed Tree ($O(\log N)$ query & update, $O(N)$ space)
- `SegmentTree` — Recursive Segment Tree ($O(\log N)$ query & update, $O(4N)$ space)

## Quick Start
```bash
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt

# Run unit tests
python -m unittest discover -s tests -v

# Run benchmarks & generate plots
python -m benchmarks.run_benchmarks
python -m benchmarks.plot_results
```

## Documentation (`docs/`)
- [Design Document](docs/design_document.md)
- [Analytical Report](docs/analytical_report.md)
- [Project Study Guide & Chart Walkthrough](docs/complete_guide_and_viva_prep.md)
- [DSA 1 & DSA 2 Master Syllabus Guides](docs/syllabus_guide/00_README_INDEX.md)
