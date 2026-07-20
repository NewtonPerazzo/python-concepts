# Tuple is a ordered and immutable collection that allow duplicate values 
coordinates = (10, 20)
colors = ("red", "green", "blue")
mixed = (1, "Python", True)
colors[0]   # "red"
colors[-1]  # "blue"
empty = ()
numbers = (1, 2, 3)
names = tuple(["Ana", "Bruno"])
value = (10,) #tuple (10,), with 1 element
value = (10) # int 10
coordinates = 10, 20 # (10, 20)

# Immutability
numbers = (1, 2, 3)
numbers[0] = 10 # ValueError

# Tupla doesn't have methods linke append, remove, clear, but:
numbers = (10, 20, 30)
print(numbers[1])     # 20
print(20 in numbers)  # True
print(len(numbers))   # 3

# Unpackaging
coordinates = (10, 20)
x, y = coordinates
print(x)  # 10
print(y)  # 20

# Methods
numbers = (1, 2, 2, 3)
numbers.count(2)  # 2

colors = ("red", "green", "blue")
colors.index("green")  # 1

# Cases
def calculate_order():
    total = 100
    discount = 10

    return total, discount
result = calculate_order()
print(result)  # (100, 10) - returns a tuple
total, discount = calculate_order() # unpacking

# List or Tuple?
# List for data that can change
products = ["Cake", "Pie"]
products.append("Cookie")
# Tuple for unchange data
database_config = ("localhost", 5432)