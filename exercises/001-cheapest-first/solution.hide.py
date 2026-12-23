products = [
    {"name": "Backpack", "price": 38},
    {"name": "Pen", "price": 1.2},
    {"name": "Notebook", "price": 3.5},
]


def cheapest_first(products):
    return sorted(products, key=lambda product: product["price"])


for product in cheapest_first(products):
    print(product["name"], product["price"])
