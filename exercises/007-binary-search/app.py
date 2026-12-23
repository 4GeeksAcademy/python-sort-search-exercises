def binary_search(numbers, target):
    low = 0
    high = len(numbers) - 1
    comparisons = 0
    # Your code here
    return -1, comparisons


print(binary_search([1, 3, 5, 7, 9], 7))  # (3, 2)
print(binary_search([1, 3, 5, 7, 9], 4))  # (-1, 3)
print(binary_search([], 4))  # (-1, 0)
