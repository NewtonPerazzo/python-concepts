# Class is a structure created to represent the real world or system's concept
# Object is a class instance

class Product:
    pass

product = Product() # obj

# Self
class Product:
    def show_message(self):
        print("Product created")
product = Product()

product.show_message() # Product.show_message(product)

# __init__ - execute when an object is created
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
product = Product(
    name="Cake",
    price=50
)

# Attributes
class Product:
    def __init__(
        self,
        name: str,
        price: float,
        stock: int
    ):
        self.name = name
        self.price = price
        self.stock = stock
product = Product(
    name="Cake",
    price=50.0,
    stock=10
)

# Instance attributes - specific for each obj
class Product:
    def __init__(self, name: str):
        self.name = name
cake = Product("Cake")
pie = Product("Pie")

# Class atributes - global for all class
class Product:
    category = "Food"

    def __init__(self, name: str):
        self.name = name
cake = Product("Cake")
pie = Product("Pie")

print(cake.category)
print(pie.category) # food

# Methods - functions
class Product:
    def __init__(
        self,
        name: str,
        price: float,
        stock: int
    ):
        self.name = name
        self.price = price
        self.stock = stock

    def calculate_total(self, quantity: int) -> float:
        return self.price * quantity
    
product = Product(
    name="Cake",
    price=50.0,
    stock=10
)
total = product.calculate_total(2)
print(total)

# Methods that change the obj
class Product:
    def __init__(self, stock: int):
        self.stock = stock

    def decrease_stock(self, quantity: int) -> None:
        self.stock -= quantity

product = Product(stock=10)
product.decrease_stock(3)
print(product.stock) # 7

# Instance methods - more common
class Product:
    def __init__(self, price: float):
        self.price = price

    def apply_discount(self, percentage: float) -> None:
        self.price -= self.price * percentage / 100

# @classmethod - class method receives own class using cls
class Product:
    category = "Food"

    @classmethod
    def get_category(cls) -> str:
        return cls.category
category = Product.get_category()

class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    @classmethod
    def from_dict(cls, data: dict) -> "Product":
        return cls(
            name=data["name"],
            price=data["price"]
        )
data = {
    "name": "Cake",
    "price": 50.0
}
product = Product.from_dict(data)

# @staticmethod - doesn't receive cls or self. Is is used for a function that won't access class atributes or methods
class Product:
    @staticmethod
    def validate_price(price: float) -> bool:
        return price > 0
    
is_valid = Product.validate_price(50)

# encapsulation - protect intern data and control how access
# public
class Product:
    def __init__(self, price: float):
        self.price = price
product.price = -100

# protected by convension
class Product:
    def __init__(self, price: float):
        self._price = price
# accessing: product._price - the _ says: this attribute shouldn't be manipulated out of class

# name mangling
class Product:
    def __init__(self, price: float):
        self.__price = price
# __ change internally the attribute name. product.__price gives an AttributeError

# Property - control the access and the changing of an attribute
class Product:
    def __init__(self, price: float):
        self._price = price

    @property
    def price(self) -> float:
        return self._price
    
product = Product(50)
print(product.price)

# Setter
class Product:
    def __init__(self, price: float):
        self.price = price

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if value <= 0:
            raise ValueError(
                "Price must be greater than zero"
            )

        self._price = value
product = Product(50)
product.price = 100

# Heritage - create a class based in other
class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def calculate_total(self, quantity: int) -> float:
        return self.price * quantity
    
class DigitalProduct(Product):
    def download(self) -> None:
        print("Downloading product")

ebook = DigitalProduct(
    name="Python Guide",
    price=30.0
)

print(ebook.calculate_total(2))
ebook.download()

# Super - call father behavior
class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price
class PhysicalProduct(Product):
    def __init__(
        self,
        name: str,
        price: float,
        weight: float
    ):
        super().__init__(name, price)

        self.weight = weight
product = PhysicalProduct( # super().__init__ uses the init from the father class
    name="Cake",
    price=50.0,
    weight=1.5
)

# Methods overwrite
class Product:
    def calculate_shipping(self) -> float:
        return 10.0
class DigitalProduct(Product):
    def calculate_shipping(self) -> float:
        return 0.0
digital_product = DigitalProduct()
print(digital_product.calculate_shipping()) # 0.0

# composition - when a class receveives or uses objects from another class
class Address:
    def __init__(
        self,
        street: str,
        city: str
    ):
        self.street = street
        self.city = city
class Customer:
    def __init__(
        self,
        name: str,
        address: Address
    ):
        self.name = name
        self.address = address

address = Address(
    street="Main Street",
    city="Salvador"
)

customer = Customer(
    name="Ana",
    address=address
)
print(customer.address.city)