f = False
while not f:
    try:
        n = int(input("Enter a number  "))
        while n % 2 == 0:
            print("Bye")
        f = True 
    except ValueError :
        print("InValid")                  