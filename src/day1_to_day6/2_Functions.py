# Basic function call and definition
def sayHello():
    print("hello dude")
sayHello()    


def greet(name):
    print("Greetings",name)
greet("Sudeep sir")    


# Ordering of parameters and arguments
def describe_pet(name, animal):
    #print("I have a", animal, "whose name is", name)
    print(f"I have a {animal}, whose name is {name}")
describe_pet("Casper", "Dog")
describe_pet(name="Casper", animal="Dog")
describe_pet(animal="Dog", name="Casper")


# Return value from function call
def add(a, b):
    return a+b
result = add(2, 5)
print(f"result is {result}")

# Return multiple values - Python wraps/unwraps as tuples
def add_subtract_numbers(a, b):
    added = a + b
    subtracted = a - b
    return added, subtracted
add_result, sub_result = add_subtract_numbers(5, 2)
print(f"result of addition is {add_result} and subtraction is {sub_result}")

def division_reminder(a, b):
    return a//b, a%b
quo, rem = division_reminder(10,5)
print(f"quotient is {quo} and reminder is {rem}")

# Returning Structured Data
def get_numbers():
    return [1,2,3,4]
result1 = get_numbers()
print(result1[2])

def get_user():
    return {"name":"sudeep", "role":"developer", "pet":"casper"}
user = get_user()
print(user["role"])
print(get_user().get("pet"))

def get_user_profile():
    return {"name" : "sudeep",
            "skills": ["java","python","database"]}

user_profile = get_user_profile()
print(user_profile["skills"])
