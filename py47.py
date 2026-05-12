#write a python program to detect the number of local variables declared in the function 

#local variable-written inside the function
#global variable-written outside the function
b=2
def kiran():
    a=2
  
    d="karthik"
    c=9.9
print(kiran.__code__.co_nlocals)

