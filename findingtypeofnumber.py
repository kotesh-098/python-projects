while True:
 number=float(input("enter a number"))
 if(number>0):
    print("the number you have entered is positve")
 elif(number<0):
    print("the number you have entered is negative")
 else:
    print("you have entered zero")
 choice=input("do you want to print another number..? (yes/no):")
 if choice !="yes":
    break
