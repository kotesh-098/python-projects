#python program to check if a string is palidrom or not

#input=MoM,radar
#output=MoM,radar
def ispalindrome(s):#function defination and parameter
    return s==s[::-1]
s=str(input("enter the string:"))
ans=ispalindrome(s)
if ans:
    print("this is palindrome")
else:
    print("not a palindrome")