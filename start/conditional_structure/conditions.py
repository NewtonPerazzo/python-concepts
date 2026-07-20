# Used to take decisions in the code based in conditions

# if
age = 20

if age >= 18:
    print("allowed")

# elif
score = 75

if score >= 90:
    print("Excellent")
elif score >= 70:
    print("Approved")
elif score >= 50:
    print("Under Analysis")

# else
age = 15

if age >= 18:
    print("allowed")
else:
    print("not allowed")

# completed example
score = 65

if score >= 90:
    result = "Excellent"
elif score >= 70:
    result = "Approved"
elif score >= 60:
    result = "Under Analysis"
else:
    result = "Failed"

# Python executes only the first condition that evaluates to True, so the order of the conditions is important.

# Conditional expressions (ternary operator)
age = 25
has_document = True
is_admin = False
is_manager = True
is_active = False

if age >= 18 and has_document:
    print("allowed")
if is_admin or is_manager:
    print("allowed")
if not is_active:
    print("User inactive")

# match - like switch case
status = "paid"
match status:
    case "pending":
        print("Pendent payment")
    case "paid":
        print("Payment approved")
    case "cancelled":
        print("Payment cancelled")
    case _: # _ is like else
        print("Unknown status")

# Guard clause
# Guard clauses are used to simplify code by handling special cases or error conditions early in a function or method, allowing the main logic to be more straightforward and easier to read. They help avoid deep nesting of conditional statements and improve code clarity

# Whithout guard clause
def process_order(order):
    if order is not None:
        if order.is_active:
            if order.items:
                return "Valid order"

    return "Invalid order"

# Whith guard clause
def process_order(order):
    if order is None:
        return "Invalid order"

    if not order.is_active:
        return "Inactive order"

    if not order.items:
        return "Items empty"

    return "Valid order"

# Conditional expression or Ternary expression
age = 20
# This:
message = "Adult" if age >= 18 else "under age"
# is like this:
message = "Adult" if age >= 18 else "under age"