db = {}
print("Welcome to advance calculator by Gulukondi!")
print("Input \n'H' for help \n'E' to End programme")

while True:
    
   
    a = input("Input: ").upper()
    if a == "H":
            print("Input 'A' for Addition \n'S' for Substracttion \n'M' for Multiplication \n'D' for Divition \n'L' for history")
    elif a == "A":
        w = float(input("First Num: "))
        e = float(input("Second Num: "))
        print(w + e)
        db[a, w, e] = w + e
    elif a == "S":
        w = float(input("First Num: "))
        e = float(input("Second Num: "))
        print(w - e)
        db[a, w, e] = w - e
    elif a == "M":
        w = float(input("First Num: "))
        e = float(input("Second Num: "))
        print(w * e)
        db[a, w, e] = w * e
    elif a == "D":
        w = float(input("First Num: "))
        e = float(input("Second Num: "))
        print(w / e)
        db[a, w, e] = w / e
    elif a == "L":
        print("History:")
        print(db)
    elif a == "E":
        break
    else:
        print("Invalid or Unregistered Input!")