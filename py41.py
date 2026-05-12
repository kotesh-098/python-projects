# check the number is amstrong number or not
# without using power function
n=int(input("enter the number: "))
s=n
b=len(str(n))
sum1=0
while n!=0:  #153
    r=n%10   #153%10
    sum1=sum1+(r**b) #3**3=27
    n=n//10  #15
if s==sum1:
    print("armstrong number")
else:
    print("not an armstrong number")

