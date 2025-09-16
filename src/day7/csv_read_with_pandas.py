import pandas as pd

file_path = "/home/sudeep/sudeep/project/python/sample_files/students.csv"

contents = pd.read_csv(file_path)
print(contents)

# Accessing only a single row
print(f"==================== \n printing roll no")
print(contents["roll_no"])

# Accessing multiple rows
print(f"==================== \n printing name and age")
print(contents[['name','age']])


# Accessing specific row
print(f"==================== \n Accessing specific row ==")
print(contents.iloc[2])         # By index
print(contents.loc[0])          # By actual label if set

# Age Greater than 10 filer 
print(contents[contents['age'] > 10])



# TEST
# Print all student names only.
print("printing names \n", contents['name'])


#Print names where age > 10.
print("filering age > 10 and only printing name :: ")
print(contents.loc[contents['age'] > 10, 'name'])



#Print the average age of students.
print("Average Age :: ", contents['age'].agg('mean'))

# Print the student with the highest age.
max_index = contents['age'].idxmax()
print("oldest student is ::",contents.loc[max_index, 'name'])

