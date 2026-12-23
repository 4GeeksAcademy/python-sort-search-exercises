# `007` Binary Search

A linear search looks at the items one by one. If the list is **sorted**, there is a faster way: look at the one in the middle and discard half of the list each time.

1. `low` is the first position and `high` is the last one.
2. The middle is `(low + high) // 2`.
3. If the item in the middle is the one you want, you have finished.
4. If it is smaller, continue on the right: `low = middle + 1`. If it is bigger, continue on the left: `high = middle - 1`.
5. When `low` is greater than `high`, the item isn't in the list.

### What counts as a comparison?

**Each item in the middle that you look at counts as one**, even if your code compares it twice, with `==` and with `<`.

Searching for `7` in `[1, 3, 5, 7, 9]`:

| Step | `low` | `high` | `middle` | Item | What happens |
| ---- | ----- | ------ | -------- | ---- | ------------ |
| 1 | 0 | 4 | 2 | 5 | it is smaller, go to the right |
| 2 | 3 | 4 | 3 | 7 | found |

The result is position `3` with `2` comparisons. A linear search would need 4.

## 📝 Instructions:

1. Complete `binary_search(numbers, target)`. It receives a sorted list without repeated numbers.

2. It returns two values: the position and the number of comparisons. If the number isn't in the list, the position is `-1`.

## 📎 Example:

```py
print(binary_search([1, 3, 5, 7, 9], 7))  # (3, 2)
print(binary_search([1, 3, 5, 7, 9], 4))  # (-1, 3)
print(binary_search([], 4))  # (-1, 0)
```

## 💡 Hints:

+ You don't know how many steps you need, so use a `while`.

+ If your program never ends, check that `low` or `high` changes in every step.

+ `return position, comparisons` returns two values in a tuple.
