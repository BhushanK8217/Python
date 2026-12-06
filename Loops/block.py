"""for _ in range(3):
    print("#" * 5)

 here _ in range(3): prints 3 rows of #. 
    and * 5 prints 5 #.
    Result:-
    #####
    #####
    #####

def main():
    print_column(3)

def print_column(vertical):
    print("#\n" * vertical, end="")

main()
    #
   #
   #
def main():
    print_row(3)

def print_row(horizontal):
    print("#" * horizontal, end="")

main()
 ### 
"""
"""
def main():
    print_square(3)

def print_square(size):
    for i in range(size):
        print("#")
"""


def main():
    # Top ceiling
    print_section(2, 0, 60)
    # Hanging pillar
    print_section(6, 30, 4)
    # Middle-left wall
    print_section(10, 0, 20)
    # Bottom pillar
    print_section(6, 30, 4)
    # Bottom floor
    print_section(2, 0, 60)
    


def print_section(rows, spaces, bricks):
    i = 0
    while i < rows:
        print_row(spaces, bricks)
        i += 1


def print_row(spaces, bricks):
    for _ in range(spaces):
        print(" ", end="")
    for _ in range(bricks):
        print("#", end="")
    print() #it creates new line


main()
"""
Result:-
############################################################
############################################################
                              ####
                              ####
                              ####
                              ####
                              ####
                              ####
####################
####################
####################
####################
####################
####################
####################
####################
####################
####################
                              ####
                              ####
                              ####
                              ####
                              ####
                              ####
############################################################
############################################################
"""

def main():
    print_square(3)

def print_square(size):
    #prints each # in row
    for i in range(size):
        #print each # in column
        for j in range(size):
            #prints #
            print("#", end="")
        #prints new line after every iteration or ###
        print()
main()
"""
###
###
###
"""
print()

def main():
    print_square(3)

def print_square(size):
    for i in range(size):
        print("#" * size)

main()
"""
###
###
###
"""