import random
letters='abcdefghijklmnopqrstuvwxyz'
number='0123456789'
password=""
length=int(input("enter the length of the password"))
for i in range(length):
 choice=random.choice(number+letters)
 password=password+choice
print("your password is:",password)
