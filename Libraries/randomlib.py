import random
#random is an module thar implements pseudo- random number generators for various distributions.
#Syntax: random.choice(seq) 
#seq is a sequence that contains the elements that are to be chose.
#module random contains different function i.e., random.seed(a=None, version=2), random.getstate(), random.setstate(state), random.randbytes(n)
die = random.choice(["1", "2", "3", "4", "5","6"])
print(die)
#3
IntV= random.randrange(0, 100, 7)
print(IntV)
#56
#here we are printing multiple of number 7 from the range of 0 to 100.

IntB= random.randrange(5)
print(IntB)
#0
#here we have directly set a limit for the range that is 5.

#from is a keyword in python that you can use when importing function from a module but have to be a little specific to import a function
from random import choice

coin1 = choice(["head", "tails"])
print(coin1)
#tails

#random.randint(a,b)
import random
number = random.randint(1,10)
print(number)
#3

import random
cards = ["jack", "queenn", "king"]
random.shuffle(cards)
for card in cards:
    print(card)
#queenn
#king
#jack

# random.shuffle(x) is a function where we shuffle the elements form a variable. So to print that shuffled sequence we have to use "for loop".