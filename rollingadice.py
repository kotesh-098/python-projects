import random
while True:
    roll=random.randint(1,6)
    print("you rolled",roll)
    again=input("roll again?(yes/no):")
    if again=='no':
        print("get lost...!")
        break
