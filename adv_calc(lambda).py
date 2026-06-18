db = {}
print("Welcome to advance calculator by Gulukondi!")
print("Input \n'H' for help \n'E' to End programme")
add = lambda w,e: w+e
sub = lambda w,e: w-e
mul = lambda w,e: w*e
div = lambda w,e: w/e
while True:
    a = input("Input: ")
    if a == "H":
            print("Input 'A' for Addition \n'S' for Substracttion \n'M' for Multiplication \n'D' for Divition \n'L' for history")
    elif a == "E":
        break 
    elif a == "A":
        w = float(input("First Num: "))
        e = float(input("Second Num: "))
        print(add(w,e))
        db[a, w, e] = w + e
            
    elif a == "S":
        w = float(input("First Num: "))
        e = float(input("Second Num: "))
        print(sub(w,e))
        db[a, w, e] = w - e
            
    elif a == "M":
        w = float(input("First Num: "))
        e = float(input("Second Num: "))
        print(mul(w,e))
        db[a, w, e] = w * e
        
    elif a == "D":
        w = float(input("First Num: "))
        e = float(input("Second Num: "))
        print(div(w,e))
        db[a, w, e] = w / e
        
    elif a == "L":
        print("History:")
        print(db)    
    else:
        print("Invalid or Unregistered Input!") 