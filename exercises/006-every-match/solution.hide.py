def find_all(items, target):
    positions = []
    comparisons = 0
    for position, item in enumerate(items):
        comparisons += 1
        if item == target:
            positions.append(position)
    return positions, comparisons


print(find_all(["rain", "sun", "rain"], "rain"))  # ([0, 2], 3)
print(find_all(["rain", "sun", "rain"], "snow"))  # ([], 3)
