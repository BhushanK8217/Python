"""
names = []

for _ in range(3):
    names.append(input("Whats your name? "))

for name in sorted(names):
    print(f"hello, {name}")

#what append does is it adds the element to the end of the list

name = input("Whats your name? ")

file = open("names.txt", "a")
#"a" is append. It add the element at the end of the file.
#file= variable, write= function, close= save+close, opent = creates an file if not exist.
file.write(f"{name}\n")
#used "\n" to add the element in the new line.
file.close()


name = input("Whats your name? ")

with open("bames.txt", "a") as file:
    fil.iwirte(f"{name}\n
#with does the job of close() itself.

with open("names.txt", "r") as file:
    lines = file.readlines()

for line in lines:
    print("hello,", line.rstrip())
#Result, without rstrip()
#hello, bhushan

#hello, vishwas

#hello, kamble
#here we are getting space after every line because the print fuction always prints the next element onto a new line.

with open("names.txt", "r") as file:
    for line in file:
        print("hello,", line.rstrip())
#clean version without empty line


names = []

with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())

for name in sorted(names):
    print(f"hello, {name}")
#first we create a list to gather the data with names=[]. then we itterate over the list, reading the data, printing it while striping of the extra line and adding just the students name in the list.
#on the 7th line  we can sort all of the name as they are in the memory.
#for reverse sorting z to a we use reverse=True in forloops sorted(name, reverse=True)
#hello, ananya
#hello, bhushan
#hello, chandana
#hello, ratan


with open("names.txt") as file:
    for line in sorted(file):
        print("hello,", line.rstrip())
# we get the same result but a lot compact code is used

"""
names = []

with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())

for name in sorted(names):
    print(f"hello, {name}")