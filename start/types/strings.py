# strings are immutable, so when you concatenate them, a new string is created. This means that the original string remains unchanged, and the new string is a separate object in memory.

# Slicing - separates the string by index
# [:3] → do início até o índice 2.
# [3:] → do índice 3 até o final.
# [:] → toda a string.
# [::2] → pula de 2 em 2 caracteres.
# [::-1] → inverte a string.

text = "Python"
text[0:2]    # "Py"
text[2:5]    # "tho"
text[:3]     # "Pyt"
text[3:]     # "hon"
text[:]      # "Python"

# Methods
text.upper()
text.lower()
text.capitalize() # First letter uppercase
text.title() # First letter of each word uppercase
text.strip() # Removes whitespace from the beginning and end of the string
text.lstrip() # Removes whitespace from the beginning of the string
text.rstrip() # Removes whitespace from the end of the string
text.replace("Python", "Java") 

text = "John,Doe"
text.split(",") # Splits the string into a list of substrings based on the specified delimiter (in this case, a comma). The result would be ['John', 'Doe'].
names = ["John", "Doe"]
" ".join(names) # Join a list of strings into a single string, with a space as the separator. The result would be "John Doe".

text = "Python"
text.find("th") # if find the first ocurrence of "th", returns the index. else, it returns -1
text.startswith("Py")
text.endswith("on")
text.count("o") # how many times the substring "o" appears in the string. In this case, it would return 1.
len(text) # string size

# Formatting strings
name = "John"
age = 25
print(f"{name} is {age} years old")