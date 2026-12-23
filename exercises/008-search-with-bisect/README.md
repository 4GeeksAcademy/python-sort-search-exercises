# `008` Search with bisect

You already know how a binary search works, so now you can use the one that Python includes: `bisect_left`.

Be careful, because it answers a different question. It doesn't tell you where the number **is**: it tells you where it **would go** so the list is still sorted.

```py
from bisect import bisect_left

bisect_left([10, 20, 30], 20)  # 1: it is there
bisect_left([10, 20, 30], 25)  # 2: it is not there, it would go before the 30
bisect_left([10, 20, 30], 99)  # 3: it would go at the end, and that position doesn't exist
```

After asking, you have to check if the number is really there.

## 📝 Instructions:

1. Complete `find_number(numbers, target)`. It receives a sorted list, and it returns the position of `target`, or `-1` if it isn't there.

2. Use `bisect_left`. With 1,000 numbers, your function can't look at all of them.

## 📎 Example:

```py
print(find_number([10, 20, 30], 20))  # 1
print(find_number([10, 20, 30], 25))  # -1
print(find_number([10, 20, 30], 99))  # -1
```

## 💡 Hint:

+ There are two checks: that the position exists (`position < len(numbers)`), and that it has the number you are looking for. The first one goes first.
