class Bike:
    def __init__(self,name,colur,price):
        self.name=name
        self.colur=colur
        self.price=price
        print(name," is created successfully")

    def Compare(self,other):
        if self.name==other.name:
            print("They are same")
        else:
            print("They are not same")

        
    def details(self):
        print("\nBike details")
        print("Name: ",self.name)
        print("colour: ",self.colur)
        print("price: ",self.price)

b1=Bike("platina","black",70000)
b2=Bike("Hondashine",'gray',100000)

Bike.details(b1)

b2.details()
b1.Compare(b2)