# `015` What Does It Cost? Guests with a Ticket

The **cost** of a function tells you how its work grows when the list grows. `n` is the number of items in the list:

| Cost | With 10 times more items, the work... |
| ---- | ------------------------------------- |
| `"O(1)"` | doesn't change |
| `"O(log n)"` | grows very little |
| `"O(n)"` | is about 10 times bigger |
| `"O(n log n)"` | is a bit more than 10 times bigger |
| `"O(n²)"` | is about 100 times bigger |

We always think about the **worst case**. Here, there are as many guests as tickets, and `n` is that number.

## 📝 Instructions:

1. Read `count_guests_with_ticket` in `app.py`. You don't have to change it.

2. Click **Run**. The program counts the comparisons with 10, 100 and 1,000 guests.

3. Write its cost in the variable `cost`, with one of the five texts of the table.

## 💡 Hints:

+ Look at how much the number of comparisons grows from one line to the next.

+ Look at what happens for **one** guest, and then multiply it by the number of guests. Sorting a list with `sorted` has this same cost.
