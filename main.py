from insertion_sort import insertion_sort
from merge_sort import merge_sort
from utils import generate_datasets, measure_algorithm
from print import print_run_details, print_growth_over_sizes, print_min_times_vs_slowest


# Configuration
SIZES = [100, 500, 1_000, 2_000, 5_000, 10_000]  # different input sizes (list of lists)
REPEAT = 3  # number of runs per algorithm per size
RAND_MULTIPLIER = 100  # range of values will be [1, size * RAND_MULTIPLIER]


def main():
    # Prepare datasets (list of lists with different sizes)
    datasets = generate_datasets(SIZES, RAND_MULTIPLIER)

    # Algorithms to measure
    algorithms = {
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Tim Sort": sorted,
    }

    # Collect and print results per size
    overall = {}
    for size, data in datasets.items():
        alg_times = {}
        for name, func in algorithms.items():
            times = measure_algorithm(func, data, REPEAT)
            alg_times[name] = times
        overall[size] = alg_times
        print_run_details(size, alg_times)

    # Differences across sizes
    print_growth_over_sizes(overall)

    # Min times vs slowest per size
    print_min_times_vs_slowest(overall)

    # Simple overall tally: which algorithm was fastest (by min) per size
    print("\n=== Overall fastest algorithm counts (by min per size) ===")
    counts = {}
    for size, alg_times in overall.items():
        mins = {name: min(times) for name, times in alg_times.items()}
        fastest = min(mins, key=mins.get)
        counts[fastest] = counts.get(fastest, 0) + 1
    total_sizes = len(SIZES)
    for name in algorithms.keys():
        c = counts.get(name, 0)
        print(f"- {name}: {c} fastest out of {total_sizes} sizes")


if __name__ == "__main__":
    main()
