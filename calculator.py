def add(x,y):
    return x+y
def subtract(x,y):
    return x-y
def multiply(x,y):
    return x*y
def divide(x,y):
    return x/y

print("arithmetic calculator")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("select a operation")
print("1.add")
print("2.subtract") 
print("3.multiply")
print("4.divide")
choice = int(input("Enter choice(1/2/3/4): "))

if choice==1:
    print("the sum is", add(num1,num2))
elif choice==2:
    print("the difference is", subtract(num1,num2))
elif choice==3:
    print("the product is", multiply(num1,num2))
elif choice==4:
    print("the quotient is", divide(num1,num2))
else:
    print("invalid input")