import sys

print("hello, my name is", sys.argv[1])
#here sys.argv[0] is the filename and sys.argv[1] is the first command-line argument.
#it takes an argument vector while running the program i.e., python name.py Bhushan
#Result:- hello, my name is Bhushan

try:
    print("hello, my name is", sys.argv[1])
except IndexError:
    print("Whats your name")


if len(sys.argv) < 2:
    print("Too few arguments")
elif len(sys.argv) > 2:
    print("Too many arguments")
else:
    print("hello, my name is ", sys.argv[1])

#Result:-
#python .\name.py Bhushan
#    hello, my name is  Bhushan
#python .\name.py Bhus han
#    Too many arguments
#python .\name.py
#    Too few arguments

#here we are just creating an exception if the user does not enter the required input.

if len(sys.argv)<2:
    sys.exit("Too few arguments")
elif len(sys.argv)>2:
    sys.exit("Too many arguments")

print("hello, my name is ", sys.argv[1])
#this  type casting lets us exit the code early and directly so we dont get an error call IndexError as we have also removed the else condition form it.

if len(sys.argv)<2:
    sys.exit("Too few arguments")

for arg in sys.argv:
    print("hello, my name is", arg)

#Result:-
#hello, my name is .\name.py
#hello, my name is Bhus
#hello, my name is han
#this gives an output where evry argument is pasted sepearatelty.
#To fix this error we use slice. Slice is a subset of a data structure or list. 

if len(sys.argv)<2:
    sys.exit("Too few arguments")

for arg in sys.argv[1:]:
    print("hello, my name is", arg)

#Result:-
#hello, my name is Bhus
#hello, my name is han
#this is gonna slice of the first element of the list and gives us a new list which contains the name which is inputed.
#[1:] here we start at the location 1 and print until the end.

if len(sys.argv)<2:
    sys.exit("Too few arguments")

for arg in sys.argv[1:-1]:
    print("hello, my name is", arg)

#python .\name.py Bhus han Vish was kamble
#Result:-
#hello, my name is Bhus
#hello, my name is han
#hello, my name is Vish
#hello, my name is was
#same thing but we just exclude the last argument.