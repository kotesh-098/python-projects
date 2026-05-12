#finding the largest number among the three numbers
A=int(input("Enter the first number= "))
B=int(input("Enter the second number= "))
C=int(input("Enter the third number= "))
if (A>B & A>C):
    print("A is the greatest number")
elif (B>A & B>C):
    print("B is the greatest number")
else:
    print("C is the greatest number")