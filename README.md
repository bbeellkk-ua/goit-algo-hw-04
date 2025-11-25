# goit-algo-hw-04 — Sorting Algorithms Benchmark

Benchmarking and comparing the performance of three sorting algorithms in Python across multiple input sizes:
- Insertion Sort (custom implementation)
- Merge Sort (custom implementation)
- TimSort (Python's built-in `sorted`)

The program generates random datasets, measures each algorithm multiple times per size, and prints concise Markdown tables with per-run stats, pairwise comparisons, cross-size differences, and an overall fastest tally.

## Contents

- Project overview
- Requirements
- Project structure
- How to run
- Configuration
- What gets printed
- Methodology
- Algorithms and complexity
- Sample results summary

## Requirements

- Python 3.8+
- Standard libraries only

## Project structure

- `main.py` — Entry point, orchestrates dataset generation, timing, printing tables
- `utils.py` — Helpers for dataset generation, measurement, and Markdown table rendering
- `print.py` — Printing/reporting helpers (tables and summaries)
- `insertion_sort.py` — Insertion Sort implementation (in-place)
- `merge_sort.py` — Merge Sort implementation (returns a new list)
- `output.md` — Example output captured from a sample run
- `.gitignore` — Git ignore rules

## How to run

From the repository root:

```bash
python3 main.py
```

This will:
1. Generate random datasets for the configured sizes.
2. Run each algorithm multiple times per size and collect timings.
3. Print several Markdown-formatted tables to stdout.

For a reference of expected output format (and representative numbers), see `output.md`.

Note: Results will vary slightly per run due to randomness and system load.

## Configuration

You can tune input sizes and measurement parameters directly in `main.py`:

```python
# Configuration
SIZES = [100, 500, 1_000, 2_000, 5_000, 10_000]  # different input sizes (list of lists)
REPEAT = 3  # number of runs per algorithm per size
RAND_MULTIPLIER = 100  # range of values will be [1, size * RAND_MULTIPLIER]
```

- SIZES: The list of input sizes to benchmark (each size is the number of elements in a randomly generated list).
- REPEAT: Number of repeated runs per algorithm per size; both min and average times are reported.
- RAND_MULTIPLIER: Controls the range of generated random integers (uniformly from `1` to `size * RAND_MULTIPLIER`).

## What gets printed

For each size:
- Summary table with per-algorithm runs, Min (s), Avg (s), percentage slower vs fastest, and a fastest flag.
- Pairwise comparison matrix (by min) showing percentage and absolute delta between every pair.

Across sizes:
- A table of min times per algorithm and compact ratios (e.g., `Insertion/Tim`, `Merge/Tim`, `Insertion/Merge`).

Per size summary:
- A table of min times vs the slowest algorithm at that size, shown as `<seconds>s / <percent_of_slowest>%`.

Overall:
- A summary of how many sizes each algorithm was the fastest (by min).

All tables are emitted in Markdown for easy viewing in terminals, editors, or README files.

## Methodology

- Dataset generation: For each size `n`, create a list of `n` random integers in `[1, n * RAND_MULTIPLIER]`.
- Measurement: For each algorithm, run `REPEAT` times per size. Timing uses `time.perf_counter()` for high-resolution measurement.
- Copying for fairness: `utils.measure_once` copies the input list prior to timing, so in-place algorithms (like Insertion Sort) are not penalized for mutating the input.
- Statistics: Report both min and average per algorithm. Pairwise comparisons and cross-size ratios rely on min times.
- Output formatting: All tables are rendered using a custom `markdown_table` helper that left-justifies columns and auto-pads cells.

## Algorithms and complexity

- Insertion Sort
  - In-place
  - Worst-case time: O(n²)
  - Best-case (already sorted): O(n)
  - Space: O(1)

- Merge Sort
  - Divide-and-conquer
  - Time: O(n log n)
  - Space: O(n) for merging buffers

- TimSort (`sorted`)
  - Default sort used by Python
  - Time: O(n log n) average/worst, O(n) on nearly sorted inputs
  - Stable, highly optimized in CPython

## Sample results summary

Using the default configuration in `main.py`, the built-in TimSort (`sorted`) is consistently the fastest across all tested sizes. Highlights from `output.md`:

- Overall fastest counts (by min per size):
  - Insertion Sort: 0 out of 6 sizes
  - Merge Sort: 0 out of 6 sizes
  - Tim Sort: 6 out of 6 sizes

- Cross-size ratios (Insertion/Tim, Merge/Tim):
  - At n=100: Ins/Tim ≈ 52x, Mer/Tim ≈ 29x
  - At n=10,000: Ins/Tim ≈ 1756x, Mer/Tim ≈ 17x

- Min times vs slowest per size:
  - TimSort ranges from about 2–687 microseconds on small sizes, up to ~0.61 ms at 10,000 elements.
  - Merge Sort is consistently slower than TimSort but much faster than Insertion Sort.
  - Insertion Sort scales poorly and becomes orders of magnitude slower as size increases.

See `output.md` for full tables and pairwise comparisons.
