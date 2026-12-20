
x = float(input("enter your first  number")) 
y =float( input("enter your second  number"))

z= round(x+y)
"""
    syntax:-
           round(number[, ndigits])
    here, number is just an arguments and [, ndigits] is optional argument which it can just 
    What round does is it returns the nearest integer number from the resulted value
    Example:- 
            enter your first  number4
            enter your second  number0.4
            4

print(f"{z:.2f}")"""

def main():
    x= int(input("Value od x: "))
    print("square of x", square(x))
    #for squaring a value we have to first define a function for square
    
#first define a function then pass an return argument.
#the return argument could be in different types,
#1. n**2 where ** is the calculation for the power of the number on the right side
#2. pow(n, 2) where pow is an python fuction which is defined already and just have to pass the value of n
#3. n * n this is the basic method
def square(n):
    return n*n
main()