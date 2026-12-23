# `012` What Does It Cost? Middle Page

The **cost** of a function tells you how its work grows when the list grows. `n` is the number of items in the list:

| Cost | With 10 times more items, the work... |
| ---- | ------------------------------------- |
| `"O(1)"` | doesn't change |
| `"O(log n)"` | grows very little |
| `"O(n)"` | is about 10 times bigger |
| `"O(n log n)"` | is a bit more than 10 times bigger |
| `"O(n²)"` | is about 100 times bigger |

We always think about the **worst case**. Here all the cases are the same, because the function doesn't depend on what the pages say.

## 📝 Instructions:

1. Read `middle_page` in `app.py`. You don't have to change it.

2. Click **Run**. The program counts the pages it reads with 10, 100 and 1,000 pages.

3. Write its cost in the variable `cost`, with one of the five texts of the table.

## 💡 Hints:

+ Look at how much the number of pages it reads grows from one line to the next.

+ `pages[position]` goes directly to that position. Python doesn't go through the previous ones.
