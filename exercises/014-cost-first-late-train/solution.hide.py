def first_train_after(times, limit):
    low = 0
    high = len(times)
    comparisons = 0
    while low < high:
        middle = (low + high) // 2
        comparisons += 1
        if times[middle] <= limit:
            low = middle + 1
        else:
            high = middle
    return low, comparisons


for size in [10, 100, 1000]:
    times = list(range(size))
    position, comparisons = first_train_after(times, size)
    print(f"{size} trains: {comparisons} comparisons")

# Write the cost here: "O(1)", "O(log n)", "O(n)", "O(n log n)" or "O(n²)"
cost = "O(log n)"
