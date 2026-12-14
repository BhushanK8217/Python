from Calculator import square
"""
def main():
    test_square()

def test_square():
    if square(2) != 4:
        print("2 squared was not 4")
    if square(3) != 9:
        print("3 squared was not 9")

if __name__=="__main__":
    main()
"""
#if the fuction square is correct and when we run the test there will be no output in terminal.
#But if the square function or any other functions logic is wrong the error will be printed.


#Assert(assert) is a keyword in python. Assert is to boldly claim something is true.
#It tests the code.If we assert something in python and it is true no error appears but if the boolean expression is false we will see an error.

def main():
    test_square()

def test_square():
    try:
        assert square(2) == 4
    except AssertionError:
        print("2 squared was not 4")

    try:
        assert square(3) == 9
    except AssertionError:
        print("3 squared was not 9")
if __name__=="__main__":
    main()