#def initializes a function which can be created or defined by the user or dev
def main():
    name= input("Enter your name:-")
    hello(name)

def hello(to="world"):
    print("hello ", to)


main()
hello()
#to call a function we have to write its class name i.e., main()