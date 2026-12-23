# `010` Common Products

Two stores want to know which products both of them sell. The program works, but it compares **each** product of the first store with those of the second one, from the beginning.

`product in second` with a list does the same, even if you don't see the loop: Python goes through the list. With a **set**, it goes directly to the product.

## 📝 Instructions:

1. Click **Run** and look at the result. It must be the same when you finish.

2. Change `common_products(first, second)` so it doesn't go through the whole second list for each product.

3. The result is still a list, in the order of the first store. There are no repeated products in a store.

## 📎 Expected result:

```text
['rice', 'milk']
```

## 💡 Hint:

+ Create the set **once**, before the loop. If you create it inside, you go through the whole list again in each turn.
