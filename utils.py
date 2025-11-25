import random
import time


def generate_datasets(sizes, rand_mult):
    """
    Create a dictionary of datasets keyed by size.
    Each dataset is a list of random integers with the given size.
    """
    datasets = {}
    for n in sizes:
        datasets[n] = [random.randint(1, n * rand_mult) for _ in range(n)]
    return datasets


def measure_once(func, data):
    """
    Measure a single run of the given sorting function on a copy of 'data'.
    Copying is done outside the timed region to avoid penalizing in-place sorts.
    """
    arr = data.copy()
    start = time.perf_counter()
    # Run sort
    func(arr)
    end = time.perf_counter()
    return end - start


def measure_algorithm(func, data, repeat):
    """
    Run the given sorting function 'repeat' times and collect durations.
    """
    return [measure_once(func, data) for _ in range(repeat)]


def markdown_table(headers, rows):
    """
    Render a Markdown table with left-justified columns.
    Computes max width of each column from headers and rows and pads cells.
    """
    # Convert everything to strings
    str_rows = [[str(c) for c in row] for row in rows]
    widths = []
    for i, h in enumerate(headers):
        col_items = [len(h)]
        for r in str_rows:
            if i < len(r):
                col_items.append(len(r[i]))
        widths.append(max(col_items) if col_items else len(h))
    # Build lines
    header_line = "| " + " | ".join(h.ljust(widths[i]) for i, h in enumerate(headers)) + " |"
    sep_line = "| " + " | ".join("-" * widths[i] for i in range(len(headers))) + " |"
    row_lines = []
    for r in str_rows:
        padded = []
        for i in range(len(headers)):
            padded.append((r[i] if i < len(r) else "").ljust(widths[i]))
        row_lines.append("| " + " | ".join(padded) + " |")
    return "\n".join([header_line, sep_line] + row_lines)
