"""
with open("students.csv") as file:
    for line in file:
        row = line.rstrip().split(",")
        print(f"{row[0]} is {row[1]} years.")

#removeing the row as it was an list and specifing the exact value for each column as name and age.

with open("students.csv") as file:
    for line in file:
        name, age = line.rstrip().split(",")#first removes the empty space and then spliting the value with ","
        print(f"{name} is {age} years.")


students = []

with open("students.csv") as file:
    for line in file:
        name, age = line.rstrip(). split(",")
        students.append(f"{name} is {age} years.")

for student in sorted(students):
    print(student)
#in for loop student stands for each item in the list students
#it is acheiving the expected output according to english language where it is in alplabetical order and not by the name of the students.


students = []

with open("students.csv") as file:
    for line in file:
        name, age = line.rstrip(). split(",")
        student = {}#empty dictionary.
        student["name"]= name #student[key_name]= name:[value]
        student["age"]= age #student[key_age]= age:[value]
        students.append(student)

for student in students:
    print(f"{student['name']} is {student['age']} years.")
"""

students = []

with open("students.csv") as file:
    for line in file:
        name, age = line.rstrip(). split(",")
        student = {"name": name, "age": age}
        students.append(student)

def get_name(student):
    return student["name"]

def get_age(student):
    return student["age"]

for student in sorted(students, key= get_age, reverse=True):
    print(f"{student['name']} is {student['age']} years.")
#sorting the list accorinding to specific key, like age or name
#to get the value of a specific label we need to define a function where we need to specify the key for which we need to sort.