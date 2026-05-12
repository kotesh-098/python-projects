#checking last and last number in the list are same
number_x=[10,20,30,40,50,60,70,10]
def first_last(number_x):
    first=number_x[0]
    last=number_x[-1]
    if first==last:
        return True
    else:
        return False
print(first_last(number_x))