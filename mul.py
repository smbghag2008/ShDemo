
def list_product(numbers):
    product = 1

    for x in numbers:
        product = product * x

    return product


numbers = [2, 3, 4]

print("Product =", list_product(numbers))
