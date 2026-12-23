customers = [
    {"id": "C1", "name": "Ana"},
    {"id": "C2", "name": "Luis"},
    {"id": "C3", "name": "Eva"},
]

orders = [
    {"number": 101, "customer_id": "C1"},
    {"number": 102, "customer_id": "C2"},
    {"number": 103, "customer_id": "C1"},
    {"number": 104, "customer_id": "C9"},
]


def add_customer_names(orders, customers):
    names = {customer["id"]: customer["name"] for customer in customers}
    result = []
    for order in orders:
        name = names.get(order["customer_id"], "Unknown")
        result.append((order["number"], name))
    return result


for row in add_customer_names(orders, customers):
    print(row)
