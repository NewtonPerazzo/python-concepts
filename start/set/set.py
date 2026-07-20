# Set is not ordered and mutable collection that stores only unique values
numbers = {1, 2, 2, 3, 3}
print(numbers) # {1, 2, 3}
empty_set = set() # = {} creates a dict

numbers = [1, 2, 2, 3, 3, 3]
unique_numbers = set(numbers)
print(unique_numbers) # {1, 2, 3}
unique_numbers = list(set(numbers)) # [1, 2, 3] - whitout order

# Set elements must to be immutable and hasable
allowed_values = {
    10,
    3.5,
    "Python",
    True,
    (1, 2)
}

values = {[1, 2]} # TypeError: unhashable type: 'list'

# Methods
numbers = {1, 2}

numbers.add(3) # {1, 2, 3} - add an existing value doesn't repeat or generate error
numbers.remove(2) # if the value to remove doesn't exist, generate a KeyError
numbers.discard(2) # if the value to discard doesn't existe, it doesn't generate an error
numbers.update([2, 3, 4]) # {1, 2, 3, 4}

# Cases
allowed_ids = {1, 2, 3}
if 2 in allowed_ids:
    print("ID permitido")

len(allowed_ids)
allowed_ids.clear()
removed = allowed_ids.pop() # doesn't remove the last or the first element because Set doesn't have order

# set Operations
backend_skills = {"Python", "SQL", "FastAPI"}
frontend_skills = {"JavaScript", "React", "SQL"}

# Union - return all values in both sets with no reptition:
all_skills = backend_skills | frontend_skills
# Or
all_skills = backend_skills.union(frontend_skills)
# {
#     "Python",
#     "SQL",
#     "FastAPI",
#     "JavaScript",
#     "React"
# }

# Intersection - return only the values in both sets
common_skills = backend_skills & frontend_skills
# Or
common_skills = backend_skills.intersection(frontend_skills)
# { SQL } 

# Difference - return values that are in the first set, but not in the seconde one
backend_only = backend_skills - frontend_skills
# or
backend_only = backend_skills.difference(frontend_skills)
# {"Python", "FastAPI"}
# frontend_skills - backend_skills: {"JavaScript", "React"}

#Simetric difference - return values only in one of the sets
different_skills = backend_skills ^ frontend_skills
# Or
different_skills = backend_skills.symmetric_difference(
    frontend_skills
)
#{"Python", "FastAPI", "JavaScript", "React"}

# Subset - check if all the values of a set is in another
required_skills = {"Python", "SQL"}
candidate_skills = {"Python", "SQL", "FastAPI"}
required_skills.issubset(candidate_skills) # true
# Or required_skills <= candidate_skills

# Superset - check if a set contains all of elements of another set
candidate_skills.issuperset(required_skills) # True - or candidate_skills >= required_skills

# Sets whitout common element
admins = {1, 2}
customers = {3, 4}
admins.isdisjoint(customers) # True

