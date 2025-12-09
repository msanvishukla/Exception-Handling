try:
    n1,n2 = eval (input("Enter two numbers separted by a comma  "))
    result = n1/n2
    print("Result is ",result)
except ZeroDivisionError  :
    print("Division by zero is error ")
except SyntaxError :
    print("Comma is missing. Enter numbers separated by a comma")       
except :
    print("Wrong input")    
else :
    print("No acceptions")    
finally :
    print("This will will get printed no mater what")    