print("temperature converter")
print("1.celsius to fahrenheit")
print("2.fahrenheit to celsius")
choice=input("enter your choice(1 or 2)")
if choice == '1':
    celsius=float(input("enter the temperature in celsius:"))
    fahrenheit=(celsius*9/5)+32
    print("Temperature in fahrenheit",fahrenheit)
elif choice == '2':
    fahrenheit=float(input("enter the temperature in fahrenheit"))
    celsius=(fahrenheit*5/9)-32
    print("temperature in celsius",celsius)
else:
    print("invalid choice!")