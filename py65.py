#python program to check leap year
def checkyear(year):
    return ((( year % 4 ==0) and (year % 100 !=0)) or (year % 400 ==0))
year=int(input("Enter the Year:"))
if(checkyear(year)):
    print('leap year')
else:
    print('not a leap year')
    