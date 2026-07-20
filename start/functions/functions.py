# Functions are reusable part of code  to execute a task

# Positional parameters
def create_user(name, age):
    print(name, age)

create_user("Ana", 25)

# Named parameters
create_user(
    age=25,
    name="Ana"
)

# Default parameter
def create_user(name, is_active=True):
    print(name, is_active)
create_user(name="John")

# Multiple values to return and unpacking
def calculate_order():
    total = 100
    discount = 10

    return total, discount

result = calculate_order()
print(result)  # return a tuple (100, 10)

total, discount = calculate_order() # unpackaging
print(total, discount)

# Args - let receive a variable quantity of positional parameters
def sum_numbers(*args):
    print(args)
sum_numbers(1, 2, 3) # (1, 2, 3) - inside a function, args is a tuple
def sum_numbers(*numbers):
    return sum(numbers)
sum_numbers(1, 2, 3, 4)  # 10

# kwargs - let receive a variable quantity of named parameters
def show_user(**kwargs):
    print(kwargs)
show_user(
    name="Ana",
    age=25,
    city="Salvador"
) 
# {
#     "name": "Ana",
#     "age": 25,
#     "city": "Salvador"
# }  - inside a function, kwargs is a dict

# Docstrings - texts to document a function
def calculate_total(price, quantity):
    """Calculate the total price of an order."""
    return price * quantity

# Type Hints - types expected for parameters
def calculate_total(
    price: float,
    quantity: int
) -> float:
    return price * quantity