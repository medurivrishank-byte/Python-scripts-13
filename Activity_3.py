def add(num1,num2):
    return num1+num2
def subtract(num1,num2):
    return num1-num2
def multiply(num1,num2):
    return num1*num2
def division(num1,num2):
    if num2!=0:
        return num1/num2
    else:
        return "Cannot divide a number by 0"
print("Choose your operation")
print("a. Add \nb. Subtract \nc.Multiply \nd.Divide")
choice=input("Enter your choice a/b/c/d: ")
num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))
if choice == 'a':
    print(f"{num1} + {num2} = {add(num1,num2)}")
elif choice == 'b':
    print(f"{num1} - {num2} = {subtract(num1,num2)}")
elif choice == 'c':
    print(f"{num1} * {num2} = {multiply(num1,num2)}")
elif choice == 'd':
    print(f"{num1} / {num2} = {division(num1,num2)}")
else:
    print("This is an invalid input")