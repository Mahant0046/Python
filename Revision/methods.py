# There are three types of methods in python that are class methods,isinstance methods and staticmethods 

class students:
    
    college="BVB college"
    #Constructor
    def __init__(self,m1,m2,m3):
        self.m1=m1
        self.m2=m2
        self.m3=m3
        
    # Instace Method
    def avgmarks(self):
        return self.m1+self.m2+self.m3/3
    
    # Class Method
    @classmethod
    def collegeName(cls):
        print("College name is: ",cls.college)
    
    @staticmethod  #This is decorator
    def info():
        print("This is static method")

amol=students(10,20,30)
ramesh=students(15,20,30)
students.college="KCD college"
print(amol.college)
print(ramesh.college)

# Calling instance method
print(amol.avgmarks())

# Calling clss method
students.collegeName()

# Calling static method
students.info()