import random
print("rock paper scissors game")
user=input("enter your choice: ")
computer=random.choice(["rock","paper","scissors"])
print("computer choice",computer)
if user==computer:
    print("the game is tie")
elif user=="rock" and computer=="scissor":
    print("you won!")
elif user=="paper" and computer=="rock":
    print("you won!")
elif user=="scissor" and computer=="papper":
    print("you won!")
else:
    print("invalid input!")
