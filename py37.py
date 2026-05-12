#extend a list without append
l1=[1,2,3]
l2=[5,6,7]
l1[:0]=l2
print(l1)