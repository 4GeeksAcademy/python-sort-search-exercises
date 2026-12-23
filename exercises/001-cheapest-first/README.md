# `001` Cheapest First

`sorted(numbers)` returns a new list in order. But if the list has dictionaries, Python doesn't know how to order them: by name? by price?

You tell it with `key`. It is a function that receives **one item** and returns the value to compare. It is so short that it is usually written with a `lambda`, a function without a name:

```py
people = [{"name": "Eva", "age": 40}, {"name": "Tom", "age": 25}]
sorted(people, key=lambda person: person["age"])  # Tom, Eva
```

You can read it like this: "sort the people; to compare them, use the age of each person".

## 📝 Instructions:

1. Complete `cheapest_first(products)`. It returns a new list with the same products, from the lowest to the highest price.

2. Don't change the list you receive.

## 📎 Expected result:

```text
Pen 1.2
Notebook 3.5
Backpack 38
```

## 💡 Hint:

+ Inside the `lambda`, each item is a dictionary with `name` and `price`.
