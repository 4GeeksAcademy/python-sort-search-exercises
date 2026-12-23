# `003` City, Then Name

In a list of contacts sorted by city, many people live in the same one. Who goes first? You need a second rule for the ties.

Python compares tuples from left to right: it only looks at the second value if the first ones are equal.

```py
("Lima", "Zoe") < ("Quito", "Ana")  # True: Lima goes before Quito
("Lima", "Ana") < ("Lima", "Zoe")  # True: same city, so it compares the names
```

That's why the `key` can return a **tuple**: first the most important rule, and then the one for the ties.

## 📝 Instructions:

1. Complete `sort_contacts(contacts)`. It returns a new list, sorted by `city` and, in the same city, by `name`.

## 📎 Expected result:

```text
Lima Ana
Lima Zoe
Quito Bruno
Quito Eva
```

## 💡 Hint:

+ One `sorted` is enough. The `lambda` returns two values between parentheses.
