# `004` Best Score, Then Name

In the ranking of a game, the **highest** score goes first. If two players have the same score, they go in **alphabetical** order.

`reverse=True` doesn't work here: it would turn both rules around, and the names would go from Z to A.

The trick is to change the sign of the number. If 90 is greater than 70, then `-90` is smaller than `-70`, so it goes first.

## 📝 Instructions:

1. Complete `ranking(players)`. It receives a list of tuples `(name, score)`. It returns a new list with the highest scores first, and the ties in alphabetical order.

## 📎 Example:

```py
print(ranking([("Tom", 70), ("Eva", 90), ("Ana", 70)]))
# [('Eva', 90), ('Ana', 70), ('Tom', 70)]
```

## 💡 Hint:

+ The `key` returns a tuple, as in the previous exercise. Only one of its two values needs the minus sign.
