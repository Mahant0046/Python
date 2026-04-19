class students:
    
    college="BVB college"
    def __init__(self,name,rollno,lap):
        self.name=name
        self.rollno=rollno
        # Creating laptop object inside the students class
        self.lap=self.laptop(lap)
        
    def display(self):
        print("Name:",self.name)
        print("Rollno:",self.rollno)

    class laptop:
        
        def __init__(self,brand):
            self.brand=brand

        def display(self):
            print("Hello from inner class")

amol=students("amol",53,"Dell")
ramesh=students("ramesh",20,"Lenovo")

# Creating laptop object outside the students class
lap=students.laptop("Dell")
print(lap.brand)
lap.display()

print(ramesh.lap.brand)
# Calling display method of outer class 
ramesh.display()

# Calling display method of inner class 
students.laptop.display(amol)
amol.lap.display()