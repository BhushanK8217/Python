#syntax for list:- fruits["apple"] here we use [] to create a list.

students = ["Bhushan", "Alka", "Vishwas", "Ananya"]

print(students[0])

for student in students:
    print(student)

"""
Bhushan
Bhushan
Alka
Vishwas
Ananya
"""

for i in range(len(students)):
    print(i+1, students[i])

#range is used to find the indexing of the list. but we cant use range in list directly so we use len() which finds the index value of list.

