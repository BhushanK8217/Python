def main():
    hello("world")
    goodbye("world")

def hello(name):
    print(f"hello, {name}")

def goodbye(name):
    print(f"goodbye, {name}")
#__name__ this a special variable in python whos value if automatically set in python to be "main()" when you run a file from python.
if __name__ == "__main__":
    main()