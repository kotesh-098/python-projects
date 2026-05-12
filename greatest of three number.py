while True:
 a=float(input("enter the first number: "))
 b=float(input("enter the second number: "))
 c=float(input("enter the third number: "))
 if(a==b==c):
   print("all are equal")
 elif(a>b and a>c):
    print("a is the greatest number")
 elif(b>a and b>c):
    print("b is the greatest number")
 
 else:
  print("c is the greatest number")  
 break