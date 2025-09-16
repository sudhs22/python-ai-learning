# 1. CREATION ====================================
# List
fruits = ["apple", "orange", "banana"]

# Tuple (immutable)
dimension = (10, 20)
three_dimentional_coordinates = (10,30,40)

# Set (unique , unordered)
colors = {"red", "green", "blue", "yellow","black"}

# Dictionary (key value - like map in java)
person = {
    "name" : "Sudeep",
    "age" : 50,
    "occupation" : "avaragardi"
}




# 2. ACCESS ====================================
# List
print(fruits[0])

# Tuple
print(dimension[1])

# Set
print("green" in colors)
print("magenta" in colors)


# Dictionary
print(person["name"])




# 3. LOOPING ====================================
# List
print("Printing fruits --- ")
for fruit in fruits:
  print(fruit)

# Tuple
print("Printing dimensions --- ")
for single_dimension in three_dimentional_coordinates:
  print(single_dimension)

# Dictionary
print("Printing person's keys and values ")
for key, value in person.items():
  print("key :: ", key , "  with value :: " , value)


# 4. CONVERSIONS ====================================

# List to Set
unique_fruits = set(fruits)

# Tuple to List
dimension_list = list(dimension)

# Dict Keys to List
person_key_list = list(person.keys())

# Dict Values to List
person_value_list = list(person.values())



# Questions =======
#1. Can sets contain duplicates? -- no

#2. What happens if you try to access a dictionary key that doesn’t exist using square brackets? -- return empty value

#3. How do you safely get a value from a dictionary without risking a crash? -- no idea, 

#4. Convert this tuple to a list: t = (1, 2, 3)
# list_from_tuple = list(t)

#5. Loop through the set colors = {"red", "green", "blue"} and print each item
#for color in colors:
#  print(color)



# ==============================================================================================================


