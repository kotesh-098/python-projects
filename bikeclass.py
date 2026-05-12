class Bike:
    def __init__(self,name,gears,model):
        self.name=name
        self.gears=gears
        self.model=model
    def display(self):
        print(f" {self.name} {self.gears} {self.model}")
bike1=Bike("bullet","5",2024)
bike2=Bike("x-pulse","5",2023)
bike3=Bike("himalayan","7",2022)
bike1.display()
bike2.display()
bike3.display()

