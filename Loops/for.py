for i in (0,1,2):
    print("meoww")
"""
meoww
meoww
meoww
"""

for i in range(2):
    print("meow")
"""
meow
meow
meow
meow
meow
"""
#range is a function in python that return the range of a values


# print("meoww \n" * 3, end="")

while True:
    n = int(input("Value of n:- "))
    if n>0:
        break

for i in range(n):
    print("meoww")
#
def main():
    meow(3)

def meow(n):
    for i in range(n):
        print("*")

main()

#
def main():
    number= get_number()
    meow(number)

def get_number():
    while True:
        n= int(input("Value of n:-"))
        if n>0:
            return n 

def meow(n):
    for i in range(n):
        print("meoww")

main()
    