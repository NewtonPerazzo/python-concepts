# True or False
age = 20
age >= 18   # True
age == 20   # True
age < 10    # False
age != 20   # False

# Logic operator

# and
age = 25
has_document = True
age >= 18 and has_document  # True

# or
is_admin = False
is_manager = True
is_admin or is_manager  # True

# not - inverts the boolean value of an expression
is_active = True
not is_active  # False

# Usabillity
is_authenticated = True
if is_authenticated:
    print("User is authenticated")
if not is_authenticated:
    print("User is not authenticated")

# Conversion
bool(1)         # True
bool(0)         # False
bool("Python")  # True
bool("")        # False

# Truthy e Falsy - some values can be evaluated as True or False in a boolean context. In Python, the following values are considered falsy:
# False
# None
# 0
# 0.0
# ""
# []
# {}
# set()

name = ""

if name:
    print("Filled name")
else:
    print("Empty name") # empty string, so it is evaluated as False and the else block is executed.

bool(10)        # True
bool(-1)        # True
bool("False")   # True - string not empty
bool([1, 2])    # True
