from statistics import mean
from utils import markdown_table


def print_run_details(size, alg_times):
    """
    Print per-run timings, summary stats, and comparisons for a given input size
    as compact Markdown tables with calculated column widths and padded cells.

    alg_times: dict of {algorithm_name: [run_time_1, run_time_2, ...]}
    """

    print(f"\n## Size: {size} (n={size})")

    if not alg_times:
        print("No data.")
        return

    # Preserve input order of algorithms
    names = list(alg_times.keys())

    # Summary (min/avg) per algorithm
    mins = {name: min(times) for name, times in alg_times.items()}
    avgs = {name: mean(times) for name, times in alg_times.items()}

    # Fastest (by min)
    fastest_name = min(mins, key=mins.get)
    fastest_time = mins[fastest_name]

    # Main summary table: Algorithm | Runs | Min (s) | Avg (s) | Slower vs fastest | Fastest
    headers = ["Algorithm", "Runs", "Min (s)", "Avg (s)", "Slower vs fastest", "Fastest"]
    rows = []
    for name in names:
        runs = alg_times[name]
        runs_str = ", ".join(f"{t:.6f}s" for t in runs)
        min_s = f"{mins[name]:.6f}"
        avg_s = f"{avgs[name]:.6f}"
        if name == fastest_name:
            slower = "+0.00% (baseline)"
            fastest_flag = "Yes"
        else:
            pct = ((mins[name] - fastest_time) / fastest_time) * 100 if fastest_time > 0 else float("inf")
            slower = f"+{pct:.2f}%"
            fastest_flag = ""
        rows.append([name, runs_str, min_s, avg_s, slower, fastest_flag])

    print(markdown_table(headers, rows))

    # Pairwise comparison matrix (by min): row vs column
    if len(names) > 1:
        matrix_headers = ["row \\ col"] + names
        matrix_rows = []
        for r in names:
            row_cells = [r]
            for c in names:
                tr, tc = mins[r], mins[c]
                if tc == 0:
                    cell = "n/a"
                else:
                    delta = tr - tc
                    pct = (delta / tc) * 100
                    # Show sign explicitly for both pct and delta
                    cell = f"{pct:+.2f}% | Δ {delta:+.6f}s"
                row_cells.append(cell)
            matrix_rows.append(row_cells)

        print("\nPairwise (by min): row vs column")
        print(markdown_table(matrix_headers, matrix_rows))


def print_growth_over_sizes(overall):
    """
    Show how differences between sorts change with growth of list size.
    Uses min times to compute ratios between algorithms across sizes.
    """
    if not overall:
        print("\nNo overall data.")
        return

    sizes = sorted(overall.keys())
    # Detect algorithms present from the first entry
    sample = next(iter(overall.values()))
    algs = list(sample.keys())

    # Preferred columns if available
    def has(name):
        return name in algs

    use_ins = has("Insertion Sort")
    use_mer = has("Merge Sort")
    use_tim = has("Tim Sort")

    headers = ["Size"]
    if use_ins:
        headers.append("Insertion min (s)")
    if use_mer:
        headers.append("Merge min (s)")
    if use_tim:
        headers.append("Tim min (s)")

    # Ratio column labels (compact)
    def _ratio_labels():
        cols = []
        def lbl(a, b):
            return f"{a}/{b} (x)"
        if use_ins and use_tim:
            cols.append(lbl("Ins", "Tim"))
        if use_mer and use_tim:
            cols.append(lbl("Mer", "Tim"))
        if use_ins and use_mer:
            cols.append(lbl("Ins", "Mer"))
        return cols

    headers += _ratio_labels()

    def ratio(a, b):
        if a is None or b is None:
            return "n/a"
        if b == 0:
            return "∞"
        return f"{(a / b):.2f}x"

    rows = []
    for size in sizes:
        size_data = overall[size]
        mins = {name: min(times) for name, times in size_data.items()}

        ins = mins.get("Insertion Sort") if use_ins else None
        mer = mins.get("Merge Sort") if use_mer else None
        tim = mins.get("Tim Sort") if use_tim else None

        row = [size]
        if use_ins:
            row.append(f"{ins:.6f}" if ins is not None else "n/a")
        if use_mer:
            row.append(f"{mer:.6f}" if mer is not None else "n/a")
        if use_tim:
            row.append(f"{tim:.6f}" if tim is not None else "n/a")

        # Ratios
        if use_ins and use_tim:
            row.append(ratio(ins, tim))
        if use_mer and use_tim:
            row.append(ratio(mer, tim))
        if use_ins and use_mer:
            row.append(ratio(ins, mer))

        rows.append(row)

    print("\n### Differences across sizes (min times and ratios)")
    print(markdown_table(headers, rows))


def print_min_times_vs_slowest(overall):
    """
    Print one table summarizing min times for each algorithm per size,
    alongside the percentage relative to the slowest algorithm at that size.
    Each cell shows: "<seconds>s / <percent_of_slowest>%".
    """
    if not overall:
        print("\nNo overall data.")
        return

    sizes = sorted(overall.keys())
    # Detect algorithms present from the first entry to ensure stable column order
    sample = next(iter(overall.values()), {})
    algs = list(sample.keys())

    headers = ["Size"] + [f"{name} (s / % of slowest)" for name in algs]
    rows = []
    for size in sizes:
        size_data = overall.get(size, {})
        mins = {name: min(times) for name, times in size_data.items()} if size_data else {}
        if not mins:
            # No data for this size
            row = [size] + ["n/a"] * len(algs)
            rows.append(row)
            continue

        slowest = max(mins.values()) if mins else 0.0

        row = [size]
        for name in algs:
            t = mins.get(name)
            if t is None:
                cell = "n/a"
            else:
                pct_str = "n/a" if slowest == 0 else f"{(t / slowest) * 100:.2f}%"
                cell = f"{t:.6f}s / {pct_str}"
            row.append(cell)
        rows.append(row)

    print("\n### Min times vs slowest per size")
    print(markdown_table(headers, rows))
