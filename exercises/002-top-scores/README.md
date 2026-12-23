# `002` Top Scores

There are two ways to sort a list, and they are easy to confuse:

| Code | What it does |
| ---- | ------------ |
| `sorted(scores)` | returns a **new** list. The original stays the same |
| `scores.sort()` | changes the original list and returns `None` |

Both accept `reverse=True`, to go from the highest to the lowest.

A game keeps its scores in the order in which people played, and it needs that order for something else. You can't change that list.

## 📝 Instructions:

1. Complete `top_scores(scores, count)`. It returns a list with the `count` highest scores, from the highest to the lowest.

2. If there are fewer scores than `count`, it returns all of them.

3. The list `scores` must be the same after calling the function.

## 📎 Expected result:

```text
[95, 88, 88]
[70, 95, 88, 40, 88]
```

## 💡 Hint:

+ A slice such as `items[:3]` takes the first three items, and it doesn't fail if there are fewer.
