# As strings, intergers are immutable, so when you perform operations on them, a new integer is created. This means that the original integer remains unchanged, and the new integer is a separate object in memory.
a = 10
b = a

b += 5

print(a)  # 10
print(b)  # 15

# Operations
a = 10
b = 3

a + b   # 13
a - b   # 7
a * b   # 30
a / b   # 3.333...
a // b  # 3
a % b   # 1
a ** b  # 1000

# Convertion
int("25")    # 25
int(10.8)    # 10
int(True)    # 1
int(False)   # 0
int(9.9)   # 9
int(-9.9)  # -9
int("ten")  # ValueError

# Methods
abs(-10)  # 10
round(10.7)  # 11
pow(2, 3)  # 8 - equals 2**3
divmod(10, 3)  # (3, 1) - returns a tuple containing the quotient and remainder of dividing 10 by 3. In this case, the quotient is 3 and the remainder is 1.

# Comparations
age = 25
age == 25  # True
age != 18  # True
age > 18   # True
age < 30   # True
age >= 25  # True
age <= 25  # True

# Comparations and atributations
# Python doesn't have ++ or --
quantity = 10
quantity += 1 #11
quantity -= 1 #9
quantity *= 2 #20
quantity //= 2 #5
quantity % 2 == 0  # True - checks if the quantity is even
quantity % 2 != 0  # False - checks if the quantity is odd

number = -10
-number  # 10 - negates the value of the number, changing it from negative to positive.

# In Python, intergers are relationaded with the bool type
True == 1   # True
False == 0  # True
True + True  # 2