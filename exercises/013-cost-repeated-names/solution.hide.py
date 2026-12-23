def has_repeated_names(names):
    comparisons = 0
    for first in range(len(names)):
        for second in range(first + 1, len(names)):
            comparisons += 1
            if names[first] == names[second]:
                return True, comparisons
    return False, comparisons


for size in [10, 100, 1000]:
    names = [f"Name {number}" for number in range(size)]
    repeated, comparisons = has_repeated_names(names)
    print(f"{size} names: {comparisons} comparisons")

# Write the cost here: "O(1)", "O(log n)", "O(n)", "O(n log n)" or "O(n²)"
cost = "O(n²)"
