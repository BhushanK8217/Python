def main():
    name = input("Whats your name? ")
    print(hello(name))

def hello(to="world"):
    return f"hello, {to}"
#if we use normal print("hello,", to) it will nothing else but print the statement.
#So we rather use "return f" which call the function and returns a value.

if __name__ == "__main__":
    main()
