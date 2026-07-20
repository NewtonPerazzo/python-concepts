# Numbers with decimal places and is immutabled
a = 10.5
b = a
b += 2
print(a)  # 10.5
print(b)  # 12.5

# Conversion
float(10)      # 10.0
float("19.9")  # 19.9
float(True)    # 1.0
float(False)   # 0.0
float("dez")   # ValueError
int(9.9)   # 9
int(5.1)   # 5

# Methods
round(10.6)      # 11
round(10.4)      # 10
round(3.14159, 2)   # 3.14 - rounds to 2 decimal places
abs(-10.5)   # 10.5
pow(2.5, 2)   # 6.25

# Formatation
price = 19.9876
f"{price:.2f}" # '19.99'