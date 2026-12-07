import statistics

print(statistics.mean([90, 100, 80, 70]))


import sys

from ownlib import hello

if len(sys.argv) == 2:
    hello(sys.argv[1])