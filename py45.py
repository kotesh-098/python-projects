#adding two given lists using map and lambda
l1=[1,2,3]
l2=[3,4,59]
result=map(lambda x,y:x+y,l1,l2)
print("original list")
print(l1)
print(l2)
print("result")
print(list(result))