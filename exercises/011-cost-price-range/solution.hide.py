def price_range(prices):
    comparisons = 0
    lowest = prices[0]
    for price in prices:
        comparisons += 1
        if price < lowest:
            lowest = price
    highest = prices[0]
    for price in prices:
        comparisons += 1
        if price > highest:
            highest = price
    return highest - lowest, comparisons


for size in [10, 100, 1000]:
    prices = list(range(size))
    difference, comparisons = price_range(prices)
    print(f"{size} prices: {comparisons} comparisons")

# Write the cost here: "O(1)", "O(log n)", "O(n)", "O(n log n)" or "O(n²)"
cost = "O(n)"
