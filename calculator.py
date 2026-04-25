def add(num1,num2):
    return (num1+num2)

def subtraction(num1,num2):
    return (num1-num2)

def multiply(num1,num2):
    return (num1*num2)

def division(num1,num2):
    return (num1/num2)

print("WELCOME TO THE CALCULATOR WORLD ")
num1=int(input("Enter your number 1= "))
num2=int(input("Enter your number 2= "))

print("The SUM of these numbers is ",add(num1,num2))
print("The DIFFERENCE of these numbers is ",subtraction(num1,num2))
print("The PRODUCT of these numbers is ",multiply(num1,num2))
print("The QUOTIENT of these numbers is ",division(num1,num2))
