def common_products(first, second):
    common = []
    for product in first:
        for other in second:
            if product == other:
                common.append(product)
    return common


print(common_products(["rice", "bread", "milk"], ["milk", "eggs", "rice"]))
