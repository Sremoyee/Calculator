def add(x,y):
    return x + y
def subtract(x,y):
    return x - y
def multiply(x,y):
    return x * y
def divide(x,y):
    if y == 0:
        return "Can't divide by 0"
    else:
        return x / y

print("Welcome! This a simple calculator. Here are your options :")
print("Enter + for addition ")
print("Enter - for subtraction ")
print("Enter * for multiplication ")
print("Enter / for division ")
print("Enter quit to end the program ")

op = input("Choose an operator : ")

x = float(input("Enter first number : "))
y = float(input("Enter second number : "))

if op == '+':
    print("Result = ", add(x,y))
elif op == '-':
    print("Result = ", subtract(x,y))
elif op == '*':
    print("Result = ", multiply(x,y))
elif op == '/':
    print("Result = ", divide(x,y))
else:
    print("Oops! Invalid operator")



    

       