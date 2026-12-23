# `006` Every Match

Now you want **all** the days on which it rained, not only the first one. The search changes: when you find one, you can't stop, because there may be more.

### What counts as a comparison?

As before, **each item you look at counts as one**.

Searching for `"rain"` in `["rain", "sun", "rain"]`:

| Position | Item | Matches so far | Comparisons |
| -------- | ---- | -------------- | ----------- |
| 0 | `"rain"` | `[0]` | 1 |
| 1 | `"sun"` | `[0]` | 2 |
| 2 | `"rain"` | `[0, 2]` | 3 |

## 📝 Instructions:

1. Complete `find_all(items, target)`. It returns two values: a list with **all** the positions of `target`, and the number of comparisons.

2. If there are no matches, the list is empty.

3. Look at the comparisons. Does the number change when the item appears many times, or when it isn't there?

## 📎 Example:

```py
print(find_all(["rain", "sun", "rain"], "rain"))  # ([0, 2], 3)
print(find_all(["rain", "sun", "rain"], "snow"))  # ([], 3)
```

## 💡 Hint:

+ The `return` goes after the loop, not inside it.
