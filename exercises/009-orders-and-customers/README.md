# `009` Orders and Customers

A store wants to print the name of the customer next to each order. The program works, but it is slow: for **each** order, it goes through the list of customers from the beginning.

With 1,000 orders and 1,000 customers, that can be a million comparisons.

If you first create a **dictionary** with the ID of each customer as key, you can find each name directly, without going through the list again.

## 📝 Instructions:

1. Click **Run** and look at the result. It must be the same when you finish.

2. Change `add_customer_names(orders, customers)`:
   - First, go through the customers **once** and create a dictionary: the key is the ID and the value is the name.
   - Then, go through the orders and use the dictionary to find each name.

3. If a customer doesn't exist, the name is `"Unknown"`, as it is now.

## 📎 Expected result:

```text
(101, 'Ana')
(102, 'Luis')
(103, 'Ana')
(104, 'Unknown')
```

## 💡 Hints:

+ `names.get(customer_id, "Unknown")` returns `"Unknown"` if the key isn't in the dictionary.

+ The two loops go one after the other, not one inside the other.
