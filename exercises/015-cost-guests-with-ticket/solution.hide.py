def count_guests_with_ticket(guests, sorted_tickets):
    found = 0
    comparisons = 0
    for guest in guests:
        low = 0
        high = len(sorted_tickets) - 1
        while low <= high:
            middle = (low + high) // 2
            comparisons += 1
            if sorted_tickets[middle] == guest:
                found += 1
                break
            if sorted_tickets[middle] < guest:
                low = middle + 1
            else:
                high = middle - 1
    return found, comparisons


for size in [10, 100, 1000]:
    tickets = list(range(size))
    guests = list(range(size))
    found, comparisons = count_guests_with_ticket(guests, tickets)
    print(f"{size} guests: {comparisons} comparisons")

# Write the cost here: "O(1)", "O(log n)", "O(n)", "O(n log n)" or "O(n²)"
cost = "O(n log n)"
