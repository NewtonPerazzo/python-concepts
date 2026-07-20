# Loops are used to repeat some part od the code

#For - iterate througth collection's elements or any iterable obj
for letter in "Python":
    print(letter)
#or
for number in range(5):
    print(number)

# While - repeat a part of a code if a condition is true
count = 0

while count < 3:
    print(count)
    count += 1

# Break - finish the loop immediatly
numbers = [1, 2, 3, 4, 5]
for number in numbers:
    if number == 3:
        break
    print(number) # 1, 2

while True:
    command = input("Digite sair para encerrar: ")
    if command == "sair":
        break

# Continue - ignores the current code part and pass to next one
numbers = [1, 2, 3, 4, 5]

for number in numbers:
    if number == 3:
        continue
    print(number) # 1, 2, 4, 5

# Pass - not execute any function
def process_payment():
    pass

# Enumerate - obtains index and value 
products = ["Cake", "Pie", "Cookie"]
for index, product in enumerate(products):
    print(index, product)

# Zip - iterate throught two or more 
names = ["Ana", "Bruno", "Carlos"]
ages = [25, 30, 22]
for name, age in zip(names, ages):
    print(name, age)
# Zip finishes when the smaller list finishes
# Creating a dict with zip
keys = ["name", "price", "stock"]
values = ["Cake", 50, 10]
product = dict(zip(keys, values))

# Loop in dicts
product = {
    "name": "Cake",
    "price": 50
}
for key in product:
    print(key)