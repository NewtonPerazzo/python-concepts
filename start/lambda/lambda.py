# Short way to write functions
#lambda parameters: expression

# With def
def double(number):
    return number * 2
#With lambda
double = lambda number: number * 2
sum_numbers = lambda a, b: a + b
sum_numbers(2, 3)  # 5

products = [
    {"name": "Cake", "price": 50},
    {"name": "Pie", "price": 30},
    {"name": "Cookie", "price": 10}
]
products.sort(
    key=lambda product: product["price"]
)
ordered_products = sorted(
    products,
    key=lambda product: product["price"]
)

# Map
def square(number):
    return number ** 2

numbers = [1, 2, 3]

result = map(square, numbers)

#or
numbers = [1, 2, 3]

result = map(
    lambda number: number ** 2,
    numbers
)

#Filter
numbers = [1, 2, 3, 4, 5]

result = filter(
    lambda number: number % 2 == 0,
    numbers
)
