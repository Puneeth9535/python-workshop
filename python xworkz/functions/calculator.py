def userInput():
    first_input=int(input("Enter the first number: "))
    second_input=int(input("Enter the second number: "))
    return  first_input,second_input

def add(a=0,b=0):
    return a+b
def subtract(a=0,b=0):
    return a-b
def multiply(a=0,b=0):
    return a*b
print("welcome to calculator")
while True:
    print("Select the choose:\n 1:add\n 2:subtract\n 3:multiply\n 4:stop")
    choice=int(input("Enter the choice: "))
    if choice==1:
        x,y=userInput()
        print(f"addition of two numbers is: {add(x,y)}")
    elif choice==2:
        x,y=userInput()
        print(f"subtract of two numbers is: {subtract(x,y)}")
    elif choice==3:
        x,y=userInput()
        print(f"multiplication of two numbers is: {multiply(x,y)}")
    elif choice==4:
        print("thank you for using this calculator")
        break