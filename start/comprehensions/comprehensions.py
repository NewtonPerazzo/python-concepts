# Comprehensions are short and legible ways to create collections starting from other iterables

# List Comprehension
# Without comprehension
numbers = [1, 2, 3, 4]
doubled = []
for number in numbers:
    doubled.append(number * 2)

#With comprehension
doubled = [number * 2 for number in numbers] # [2, 4, 6, 8]
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = [number for number in numbers if number % 2 == 0] # [2, 4, 6]

numbers = [1, 2, 3, 4]
labels = [
    "even" if number % 2 == 0 else "odd"
    for number in numbers
] #["odd", "even", "odd", "even"]

# Dictionary Comprehension
numbers = [1, 2, 3]

squares = {
    number: number ** 2
    for number in numbers
} # { 1: 1, 2: 4, 3: 9 }
prices = {
    "cake": 50,
    "pie": 30
}

products = {
    "cake": 50,
    "pie": 30,
    "cookie": 10
}

expensive_products = {
    name: price
    for name, price in products.items()
    if price >= 30
}
# {
#     "cake": 50,
#     "pie": 30
# }

users = [
    {"id": 1, "name": "Ana"},
    {"id": 2, "name": "Bruno"}
]
users_by_id = {
    user["id"]: user
    for user in users
}
# {
#     1: {"id": 1, "name": "Ana"},
#     2: {"id": 2, "name": "Bruno"}
# }

# Set Comprehension
numbers = [1, 2, 3, 4, 5]

even_numbers = {
    number
    for number in numbers
    if number % 2 == 0
} #{2, 4}

products = [
    {"name": "Cake", "category": "Dessert"},
    {"name": "Pie", "category": "Dessert"},
    {"name": "Burger", "category": "Food"}
]

categories = {
    product["category"]
    for product in products
} # {"Dessert", "Food"}