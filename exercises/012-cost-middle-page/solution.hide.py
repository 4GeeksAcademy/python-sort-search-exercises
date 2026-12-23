def middle_page(pages):
    pages_read = 0
    position = len(pages) // 2
    page = pages[position]
    pages_read += 1
    return page, pages_read


for size in [10, 100, 1000]:
    pages = [f"Page {number}" for number in range(size)]
    page, pages_read = middle_page(pages)
    print(f"{size} pages: {pages_read} pages read")

# Write the cost here: "O(1)", "O(log n)", "O(n)", "O(n log n)" or "O(n²)"
cost = "O(1)"
