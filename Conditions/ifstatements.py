x = int(input("Value of x: "))
y = int(input("Value of y: "))

if x>y:
    print("X is greater than Y")
elif x<y:
        print("Y is greater than X")
else:
    print("X and Y are equal")

if x==y:
    print("X is equals to Y")
else:
    print("X is not equals to Y")

if x>y or x<y:
    print("X and Y are not equal")
else:
    print("X and Y are equal")

"""
Value of x: 8
Value of y: 2
X is greater than Y
X is not equals to Y
X and Y are not equal


Value of x: 2
Value of y: 8
Y is greater than X
X is not equals to Y
X and Y are not equal



Value of x: 2
Value of y: 2
X and Y are equal
X is equals to Y
X and Y are equal
"""