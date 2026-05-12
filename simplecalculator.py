num1=float(input("enter the first number"))
num2=float(input("enter the second number"))
print("choose an operation")
print("1. addition")
print("2. subtraction")
print("3. multyplication")
print("4. division")
choose=input("enter your choice(1/2/3/4)")
if choose == '1':
    print("result",num1+num2)
elif choose == '2':
    print("result",num1-num2)
elif choose == '3':
    print("result",num1*num2)
elif choose == '49':
   if num2 !=0:
    print("result",num1/num2)
   else:
      print("error! division by zero")
else:
    print("Invalid choice!")

