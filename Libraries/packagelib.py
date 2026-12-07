#to install packages in python we use pip commands

import cowsay
import sys
if len(sys.argv) == 2:
    cowsay.trex("hello, " + sys.argv[1])

"""
  ______________
| hello, Bhushan |
  ==============
              \
               \
                 ^__^
                 (oo)\_______
                 (__)\       )\/\
                     ||----w |
                     ||     ||
"""
