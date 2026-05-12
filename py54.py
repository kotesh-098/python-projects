#find all numbers divisible by 7 but are not a multiple of 5
l=[]
for i in range(0,1001):
    if i%7==0 and i%5!=0:
        l.append(str(i))
print(','.join(l))
   


