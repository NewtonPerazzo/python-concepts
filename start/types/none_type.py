# None is a special constant in Python that represents the absence of a value or a null value. It is an object of its own datatype, the NoneType. None is often used to signify 'nothing' or 'no value here'
# None is immutable

# Comparation
value = None

if value is None: # instead of value == None, because None is a unique object
    print("Sem valor")
if value is not None: # instead of value != None
    print("Possui valor")

bool(None)  # False

# Some differences using None
value1 = None  # None
value2 = 0     # number zero
value3 = ""    # empty string
value4 = []    # empty list

# Operations
value = None
value + 10 # TypeError


