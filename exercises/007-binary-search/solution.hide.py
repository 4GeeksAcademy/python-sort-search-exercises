def binary_search(numbers, target):
    low = 0
    high = len(numbers) - 1
    comparisons = 0
    while low <= high:
        middle = (low + high) // 2
        comparisons += 1
        if numbers[middle] == target:
            return middle, comparisons
        if numbers[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1, comparisons


print(binary_search([1, 3, 5, 7, 9], 7))  # (3, 2)
print(binary_search([1, 3, 5, 7, 9], 4))  # (-1, 3)
print(binary_search([], 4))  # (-1, 0)
