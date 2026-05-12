#write a python program function to sum all the number in the list

def sum(numbers):
    total=0
    for x in numbers:
        total+=x
    return total
print(sum([1,2,3,4]))


