name = input("Enter your name")
"""
if name== "Bhushan":
    print("Vasai")
elif name=="Alka":
    print("Vasai")
elif name=="Vishwas":
    print("Vasai")
elif name=="Ananya":
    print("Hedwade")
else:
    print("Who?")
"""
"""
if name== "Bhushan" or name == "Alka" or name == "Vishwas":
    print("Vasai")
elif name== "Ananya":
    print("Hedwade")
else:
    print("Who?")
"""
"""
match name:
    case "Bhushan":
        print("Vasai")
    case "Alka":
        print("Vasai")
    case "Vishwas":
        print("Vasai")
    case "Ananya":
        print("Hedwade")
    case _:
        print("Who?")
"""
match name:
    case "Bhushan" | "Alka" | "Vishwas":
        print("Vasai")
    case "Ananya":
        print("Hedwade")
    case _:
        print("Who?")