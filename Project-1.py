#Making a calculator.
print("This is a calculator")
x = int(input("enter a number"))
y = int(input("enter a number"))
def add():
    print(x+y)
def subtract():
    print(x-y)
def multiply():
    print(x*y)
def divide():
    print(x/y)
print("Press number to perform command")
print("1-ADD")
print("2-Subtract")
print("3-multiply")
print("4-divide")
z = int(input("enter a number to perform a task"))
if z == 1:
    add()
elif z == 2:
    subtract()
elif z == 3:
    multiply()
elif z == 4: 
    divide()
    