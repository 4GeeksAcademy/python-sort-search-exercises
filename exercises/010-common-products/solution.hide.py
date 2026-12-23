def common_products(first, second):
    available = set(second)
    common = []
    for product in first:
        if product in available:
            common.append(product)
    return common


print(common_products(["rice", "bread", "milk"], ["milk", "eggs", "rice"]))
