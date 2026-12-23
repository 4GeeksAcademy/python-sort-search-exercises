# `005` Find the Ticket

You have a pile of tickets **without any order** and you look for one of them. The only way is to look at them one by one, from the first, until you find it. That is a **linear search**.

### What counts as a comparison?

**Each ticket you look at counts as one**, and that includes the one you were looking for.

Searching for `"C7"` in `["A3", "F1", "C7", "B2"]`:

| Ticket | Is it `"C7"`? | Comparisons |
| ------ | ------------- | ----------- |
| `"A3"` | no | 1 |
| `"F1"` | no | 2 |
| `"C7"` | yes, stop | 3 |

The result is position `2` with `3` comparisons.

## 📝 Instructions:

1. Complete `find_ticket(tickets, target)`. It returns two values: the position of the ticket and the number of comparisons.

2. When you find the ticket, stop looking. If it's repeated, you return the first one.

3. If the ticket isn't there, the position is `-1`.

4. Use a loop, without `in` or `index`: here you want to count.

## 📎 Example:

```py
print(find_ticket(["A3", "F1", "C7", "B2"], "C7"))  # (2, 3)
print(find_ticket(["A3", "F1", "C7", "B2"], "Z9"))  # (-1, 4)
print(find_ticket([], "C7"))  # (-1, 0)
```

## 💡 Hints:

+ `enumerate(tickets)` gives you the position and the ticket.

+ A `return` inside the loop ends the function at that moment.
