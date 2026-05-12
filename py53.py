#transpose a matrix using a nested loop
x=[[12,9],[7,3],[5,6]]
result=[[0,0,0],[0,0,0]]

import numpy as np  # transposing using numpy
c=np.transpose(x)
print(c)

#using nested loop
for i in range(len(x)):
    for j in range(len(x[0])):
        result[j][i]=x[i][j]
for r in result:
    print(r)