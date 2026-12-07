#try and except is used to handle the runtime errors. 

try:
    x=int(input("Value of x:- "))
    print(f"x is {x}")
except ValueError:
    print("Entered value is not an integer!!")

try:
    x=int(input("Value of x:- "))
except ValueError:
    print("Entered value is not an integer!!")
else:
    print(f"x is {x}")
#here we removed print fuction from try so we can reduse the code from try,
#but if we want to print the value of x and if we write the print command seperately we will get an error called NameError i.e., NameError: name 'x' is not defined.
#To terminate that error we use "else" so when the value of x is integer and when we print the value of "x" it will work.

while True:
    try:
        x = int(input("Value of x:- "))
    except ValueError:
        print("Entered value is not an integer!!")
    else:
        break        
print(f"x is {x}")

#Here we create a loop to enter the value of x until the value is integer.

def main():
    x = get_int()
    print(f"x is {x}")
    
def get_int():
    while True:
        try:
            x = int(input("Value of x:- "))
        except ValueError:
            print("x is not an integer!!")
        else:
            break
    return x

main()
#Here we created our own fuction so the code is less and the useability is more and we can use this function anywhere.

def main():
    x = get_int()
    print(f"x is {x}")
    
def get_int():
    while True:
        try:
            x = int(input("Value of x:- "))
        except ValueError:
            print("x is not an integer!!")
        else:
            return x       ##
    

main()
#here return function is used so we can directly break the loops and also return the value.

def main():
    x = get_int()
    print(f"x is {x}")
    
def get_int():
    while True:
        try:
            return int(input("Value of x:- "))
        except ValueError:
            print("x is not an integer!!")
        
    

main()
#we have returned the value directly from try. This helps us to make the code more concise and readable.

def main():
    x = get_int()
    print(f"x is {x}")
    
def get_int():
    while True:
        try:
            return int(input("Value of x:- "))
        except ValueError:
            pass
    

main()
#If we want to just skip the error and continue the loop we can use 'pass'.
"""
Value of x:- cat
Value of x:- cat
Value of x:- 5
x is 5
"""

def main():
    x = get_int("Value of x:- ")
    print(f"x is {x}")
    
def get_int(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            pass
    

main()
#this increase the reusability of the codee as in main fuction we can write any message that we want and get_int will read that message input as its own value.
