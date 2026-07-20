# Mutable collection that stores elements with key - value
# Must to have unique keys
product = {
    "name": "Cake",
    "name": "Pie"
}
# "name": "Pie" - replaces the first one

user = dict(
    id=1,
    name="Ana"
)
empty = {}
product = {
    "name": "Cake",
    "price": 50
}
print(product["name"]) # if the key doesn't exist, generates a KeyError

# Methods
del product["stock"]
stock = product.pop("stock") # Returns the deleted value
product.clear()
product.get("name") # returns the value of a key whitout error if this key doesn't exist (return None)
product.keys() # return a list with dict's keys
product.values() # return a list with dict's values
product.items() # return a tuple with key and value
product.update({ # updates many keys
    "price": 60,
    "stock": 20
})

# Hash Tables - dict uses hash to transform a key in a memory's position. It can find values faster
# Key must to be immutable (str, int, tuple) and hashable

# Cache  - dicts are used as cache to store a value instead of to be calculated many times
cache = {}

user_id = 10
def get_user_from_database():
    pass

if user_id not in cache:
    cache[user_id] = get_user_from_database(user_id)
user = cache[user_id] # makes a DB consult in the first time; after, the result already in the dict
