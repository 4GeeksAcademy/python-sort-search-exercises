from bisect import bisect_left


def find_number(numbers, target):
    position = bisect_left(numbers, target)
    if position < len(numbers) and numbers[position] == target:
        return position
    return -1


print(find_number([10, 20, 30], 20))  # 1
print(find_number([10, 20, 30], 25))  # -1
print(find_number([10, 20, 30], 99))  # -1
