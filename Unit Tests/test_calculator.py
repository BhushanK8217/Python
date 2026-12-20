import pytest
from Calculator import square

def main():
    test_square()

def test_square():
    if square(2) != 4:
        print("2 squared was not 4")
    if square(3) != 9:
        print("3 squared was not 9")

if __name__=="__main__":
    main()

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

    try:
        assert square(-2) == 4
    except AssertionError:
        print("-2 squared was not 4")

    try:
        assert square(-3) == 9
    except AssertionError:
        print("-3 squared was not 9")
if __name__=="__main__":
    main()


#Rather than writing huge code for a simple testing code we use pytest.
#Pytest is a third party program that you can download and install that will automate the testing of the code as long we write a test.
#Unit test is testing individual units of the program. Individual units are functions.

def test_square():
    assert square(2) == 4
    assert square(3) == 9
    assert square(-2) == 4
    assert square(-3) == 9
    assert square(0) == 0


from Calculator import square
def test_positive():
    assert square(2) == 4
    assert square(3) == 9

def test_negative():
    assert square(-2) == 4
    assert square(-3) == 9

def test_zero():
    assert square(0) == 0
"""
test_calculator.py ...                                                               [100%] 

==================================== 3 passed in 0.02s ==================================== 

"""


def test_positive():
    assert square(2) == 4
    assert square(3) == 9

def test_negative():
    assert square(-2) == 4
    assert square(-3) == 9

def test_zero():
    assert square(0) == 0

def test_str():
    with pytest.raises(TypeError):
        square("cat")
#TypeError is an error that is raised when the argument passed to a function is of the wrong type.
#using pytest lib so we can use raises that allows us to express that we expect and expect a exception to be raised.
