file_path = "/home/sudeep/sudeep/project/python/sample_files/b.txt"

def print_file_content(path_to_file):
    with open(path_to_file, "r") as f:
        print(f.read())



with open(file_path, "w") as f:
    f.write("") # Clear all contents from previous run
    f.write("Hello World") 

with open(file_path, "r+") as f:
    print(f"File Content :: {f.read()}")
    f.seek(6)
    f.write("Sudeep")
    f.seek(0)
    print(f"After Writing :: {f.read()}")


# Exception Handling
try:
    with open(file_path,"r") as f:
        print(f.read())
except FileNotFoundError:
    print("File Not Found")
except IOError:
    print("IO Error")               



# Practice Example
file_path = "/home/sudeep/sudeep/project/python/sample_files/log.txt"

with open(file_path, "w") as file:
    file.write("This is a sample log.")

with open(file_path, "r+") as file:
    content = file.read()
    content = content.replace("sample","real")
    print(f"Content is : {content}")
    file.seek(0)
    file.write(content)
    file.truncate()


print_file_content(file_path)



    