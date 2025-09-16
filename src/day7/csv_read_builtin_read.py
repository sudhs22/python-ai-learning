import csv


file_path = "/home/sudeep/sudeep/project/python/sample_files/students.csv"
with open(file_path, "r") as file:
    rows = csv.reader(file)
    for row in rows:
        print(row)

# Read with DictRead
# 
with open(file_path,"r") as file:
    contents = csv.DictReader(file)
    for rows in contents:
        print(f"Roll No : {rows.get("roll_no")} -- with name : {rows.get("name")} -- with age : {rows.get("age")}")
