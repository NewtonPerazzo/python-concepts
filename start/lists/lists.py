# List is a ordered and mutable collection that can store duplicate values and with different types
numbers = [1, 2, 3]
names = ["Ana", "John"]
mixed = [1, "Python", True]
empty = []
empty = list()

# Index
names = ["Ana", "Bruno", "Carlos"]
names[0]   # "Ana"
names[1]   # "Bruno"
names[-1]  # "Carlos"

# Slice - extract a part of list - lista[inicio:fim:passo]
numbers = [0, 1, 2, 3, 4, 5]
numbers[1:4]   # [1, 2, 3]
numbers[:3]    # [0, 1, 2]
numbers[3:]    # [3, 4, 5]
numbers[::2]   # [0, 2, 4]
numbers[::-1]  # [5, 4, 3, 2, 1, 0]

# methods
numbers = [1, 2]
numbers.append(3) # [1, 2, 3]
numbers.append([4, 5])
# [1, 2, 3, [4, 5]]

numbers.extend([3, 4]) # add many element in the end of the list
# [1, 2, 3, 4]

names = ["Ana", "Carlos"]
names.insert(1, "Bruno") # ["Ana", "Bruno", "Carlos"] - add an element in a specific position
numbers = [1, 2, 2, 3]

numbers.remove(2) # [1, 2, 3] -  remove the first occurence of a value. if doesnt exist value, returns ValueError
if 2 in numbers:
    numbers.remove(2)

numbers = [10, 20, 30]
removed = numbers.pop() # removes and returns a element by index. if you don't pass a value, removes the last value
# removed = 30
# numbers = [10, 20]
removed = numbers.pop(0) # 10

numbers = [1, 2, 3]
numbers.clear() # []

numbers = [1, 2, 3]
numbers.reverse() # [3, 2, 1]

numbers = [3, 1, 2]
numbers.sort() # [1, 2, 3]
numbers.sort(reverse=True)
products = [
    {"name": "Cake", "price": 30},
    {"name": "Pie", "price": 20}
]
products.sort(key=lambda product: product["price"])

numbers = [3, 1, 2]
ordered = sorted(numbers)
print(numbers)  # [3, 1, 2]
print(ordered)  # [1, 2, 3]
ordered = sorted(
    products,
    key=lambda product: product["price"],
    reverse=True
)

names = ["Ana", "Bruno", "Carlos"]
names.index("Bruno")  # 1 - if doesn't exist a value, returns ValueError

numbers = [1, 2, 2, 2, 3]
numbers.count(2)  # 3

a = [1, 2, 3]
b = a.copy()
b.append(4)
print(a)  # [1, 2, 3]
print(b)  # [1, 2, 3, 4]
# whitout a copy:
b = a

# enumerate()
# you can iterate throught a collection getting the index and value at the same time
# whitout enumerate:
names = ["Ana", "Bruno", "Carlos"]

for i in range(len(names)):
    print(i, names[i])

# whith enumerate:
names = ["Ana", "Bruno", "Carlos"]

for index, name in enumerate(names):
    print(index, name) # 0 Ana, 1 Bruno, 2 Carlos

# best practices
# Dont edit your list while is iterating by it. Create a new list
# For checking empty list:
if not products:
    print("Nenhum produto")
# instead of "if len(products) == 0"

