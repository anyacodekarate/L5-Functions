def rf(num):
    if num==1:
        return 1
    else:
        return num*rf(num-1)

num=int(input("Enter a number"))

if num<0:
    print("This number is negative ! Plss type 0 or more than 0 ")
elif num==0:
    print("0's factorial is 1")
else:
    print("The factorial of",num,"is",rf(num))
    