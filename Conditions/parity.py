x = int(input("Enter a number:-"))
"""
if x % 2 == 0:
    print("Number is even")
else:
    print("Number is odd")
"""
#Booleans can only be true or false

def main():
    if is_even(x):
        print("Even")
    else:
        print("Odd")
"""
def is_even(n):
    if n%2==0:
        return True
    else:
        return False 
"""
"""
def is_even (n):
    return True if n% 2 == 0 else False
"""

def is_even(n):
    return n%2==0

#Different type of syntax
main()

"""
Enter a number:-4
Even

Enter a number:-5
Odd
"""