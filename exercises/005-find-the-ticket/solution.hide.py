def find_ticket(tickets, target):
    comparisons = 0
    for position, ticket in enumerate(tickets):
        comparisons += 1
        if ticket == target:
            return position, comparisons
    return -1, comparisons


print(find_ticket(["A3", "F1", "C7", "B2"], "C7"))  # (2, 3)
print(find_ticket(["A3", "F1", "C7", "B2"], "Z9"))  # (-1, 4)
print(find_ticket([], "C7"))  # (-1, 0)
