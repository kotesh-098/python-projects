#python program for calculating length of string without using len function
t="learning python is easy"
def string_length(str1):
    count=0
    for char in str1:
        count+=1
    return count
print(string_length(t))