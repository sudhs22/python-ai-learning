# File Reading/Append/Write
file_location = "/home/sudeep/sudeep/project/python/sample_files/a.txt"

def print_file_contents():
    file1 = open(file_location, "r")
    print(file1.read())
    file1.close()

def erase_file_contents():
    file1 = open(file_location, "w")
    file1.write("")
    file1.close()


file = open(file_location, "a")
file.write("This is the second line")
file.close()

print_file_contents()

file = open(file_location, "w")
file.write("This is the overriden line")
file.close()

print_file_contents()

file = open(file_location, "w")
file.write("Line 1")
file.close()
file = open(file_location, "a")
file.write("\n")
file.write("Line 2")
file.close()

print_file_contents()

# Read, ReadLine, ReadLines
file = open(file_location, "r")
line1 = file.readline().strip()
line2 = file.readline().strip()
file.close()
print(f"{line1} {line2}")



file = open(file_location, "r")
lines = file.readlines()
print("About to print the lines in the file")
print(lines)
file.close()


# Write Lines example
lines = ["Line 1\n", "Line 2\n","Line 3\n","Line 4\n"]
file = open(file_location, "w")
file.writelines(lines)
file.close()
print("About to print after doing writeLines")
print_file_contents()


# With Block
print("Trying -With- Block")
with open(file_location,"r") as file:
    contents = file.read()
    print(contents)


erase_file_contents()