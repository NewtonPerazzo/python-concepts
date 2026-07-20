# Exceptions are errors that happen in the program execution

# Try - has the code that can generate an execption
try:
    number = int(input("Digite um número: "))
    result = 10/number
    print(number, result)
# Except - when an exception happens
except ValueError: 
    print("Valor inválido")
# or 
except ValueError as error: 
    print(error)
# or
except (ValueError, ZeroDivisionError):
    print("Error")
# Else - is executed when doesn't have an exception in try code
else:
    print("Okay!")
# Finally - is always executed
finally:
    print("Finish!")

# Raise - used to transform an exception in other better
product_id_value = 4
try:
    product_id = int(product_id_value)
except ValueError as error:
    raise ValueError(
        "Product ID must be an integer"
    ) from error

# Custom Exception
class ProductNotFoundException(Exception):
    pass
class Repository():
    def __init__(self, name: str):
        self.name = name;
    def find_by_id(self, id: int):
        return { "id": id, "name": "Test" }
repository = Repository(name="ProductDB")

def get_product(product_id: int):
    product = repository.find_by_id(id=product_id)

    if product is None:
        raise ProductNotFoundException(
            "Product not found"
        )
    return product
prod = get_product(product_id=9)
print(prod)

# Logging - records exceptions
import logging
logger = logging.getLogger(__name__)
def execute_operation():
    pass
class DatabaseError(Exception):
    pass
try:
    execute_operation()
except DatabaseError:
    logger.exception(
        "Failed to execute database operation"
    )
    raise