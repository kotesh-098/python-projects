print("simple interest calculator")
principle=float(input("enter the principle amount:"))
Time=float(input("enter the time period:"))
Rate=float(input("enter the rate of interest:"))
si=(principle*Time*Rate)/100
print("simple interest=",si)
Amount=principle+si
print("Total Amount=",Amount)