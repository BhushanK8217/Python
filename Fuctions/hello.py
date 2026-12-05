#Functions are verbs or actions that the computer or computer language will already know how to perform.
#"print" & "input" is a function and "hello world" is a argument
print("hello world")
#"name" is a variable. "=" is an assignment operator
name= input   ("Whats your name:- ")
print("hello,",name)
"""Whats your name:- bhsuan
hello, bhsuan"""

"""Pseudocode is a human language where we use comments to break-down instruction.
Examople:-
-->Ask user for their name
    name= input   ("Whats your name:- ")"""

#String= str
#Parameter syntax:- print(*objects, sep=' ', end='\n', file=sys.stdout, flush=False). Here 'spe'-->seperate and 'end'-->input value in the end, are the parameters
print("hello,", name , sep='  ',end='\n')  
#Result:- hello,  bhsuan??

name= name.strip().title()
""" .strip()---> remove the whitespace i.e unwanted spaces from left and right but not in between. 
    .title()--> capitalize the first letter of the string., 
    it could also be written as,
    name= input   ("Whats your name:- ").strip().title() """

first, last= name.split(" ")

print(f"hello-{first}")
"""Result:- hello-bhushan
    f is an special indicator"""
