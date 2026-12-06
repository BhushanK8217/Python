#Dictionaries which are datastrctures that allows you to associate one value with another.
#Syntax:-name_of_dictionary = {key1: value1, key2: value2, key3: value3, key4: value4} 
"""
members={
        "bhushan":"vasai",
        "alka":"vasai",
        "vishwas":"vasai",
        "ananya":"hedwade",
        }

print(members["bhushan"])

for member in members:
    print(member, members[member], sep=", ")

#member in floop is key and members[member] is value. member will return bhushan where members[member] will return vasai. 
"""
"""
bhushan, vasai
alka, vasai
vishwas, vasai
ananya, hedwade
"""

Members=[
    {"name":"bhsuhan", "age":"18", "gender":"male"},
    {"name":"ananya", "age":"12", "gender":"female"},
    {"name":"alka", "age":"49", "gender":"female"},
    {"name":"vishwas", "age":"52", "gender":"male"},
    {"name":"Chicha","age":None, "gender":"male"},
]

for Member in Members:
    print(Member["name"],Member["age"], Member["gender"])