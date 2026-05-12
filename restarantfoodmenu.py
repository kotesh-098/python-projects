print("welcome to our restarant (relax food court)")
print("1.vegetarain")
print("2.Non vegetarain")
choice=input("enter your choice 1/2")
if choice=='1':
    print("1.veg-biryani")
    print("2.veg-starters")
    choice=input("enter your choice 1/2")
    if choice=='1':
        print("here is our veg-biryani menu")
        print("1.gongora biryani")
        print("2.panasakaya biryani")
        print("3.veg palavu")
        print("4.panner biryani")
        print("5.mushroom biryani")
        choice=input("enter the biryani you liked 1/2/3/4/5")
        if choice=='1':
            print("gongora biryani is ready and it will be in your table in 5 min")
        elif choice=='2':
            print("you have ordered panasakaya biryani it will be in your table in 5 min")
        elif choice=='3':
             print("you have ordered veg palavu biryani it will be in your table in 5 min")
        elif choice=='4':
             print("you have ordered panner biryani it will be in your table in 5 min")
        elif  choice=='5' :
             print("you have ordered mushroom biryani it will be in your table in 5 min")
        else:
              print("invalid input thank you")
    elif choice=='2':
        print("Here is our veg-starter menu")
        print("1.veg-munchurain")
        print("2.gobi munchurian")
        print("3.panner 65")
        print("4.babycorn 65")
        choice=input("enter the starter you want 1/2/3/4")
        if choice=='1':
            print("you have ordered veg-munchurian it will be in your table in 5min")
        elif choice=='2':
             print("you have ordered gobi munchurian it will be in your table in 5min")
        elif choice=='3':
             print("you have ordered panner 65 it will be in your table in 5min")
        elif choice=='4':
             print("you have ordered babycorn 65 it will be in your table in 5min")
        else:
             print("invalid input thank you")
elif choice=='2':
     print("here is our Nonveg-biryani menu")
     print("1.Dum biryani")
     print("2.fry piece biryani")
     print("3.natukodi biryani")
     print("4.prawn biryani")
     print("5.handi biryani")
     choice=input("enter the biryani you want 1/2/3/4/5")
     if choice=='1':
          print("you have ordered Dum biryani it will be in your table in 5min")
     elif choice=='2':
          print("you have ordered fry piece biryani it will be in your table in 5min")
     elif choice=='3':
          print("you have ordered natukodi biryani it will be in your table in 5min")
     elif choice=='4':
          print("you have ordered prawn biryani it will be in your table in 5min")
     elif choice=='5':
          print("you have ordered handi biryani it will be in your table in 5min")
     else:
           print("invalid input thank you")
else:
     
      print("INVALID INPUT")
print("THANK YOU VISIT AGAIN")