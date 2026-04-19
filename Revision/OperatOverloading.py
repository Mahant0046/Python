# If we add two number behind the it should call a special method assigned with that
# operator we can change the behavior of the operator by operator overloading 

# a=10
# b=20

# print(a+b)
# print(int.__add__(a,b))

# print(b-a)
# print(int.__sub__(a,b))

# print(a==b)
# print(int.__eq__(a,b))

# They both produce same result becuase behind the it will call the add method of int class 
# + operator call the __add__ method
# - opertor call the __sub__ method
# * opertor call the __mul__ method
# / opertor call the __div__ method
# > opertor call the __gt__ method
# < opertor call the __lt__ method
# <= opertor call the __ge__ method
# >= opertor call the __le__ method
# == opertor call the __eq__ method
# we can override thease methods is called opertor overloading

# There are three types of methods in python that are class methods,isinstance methods and staticmethods 

class students:
    
    college="BVB college"
    def __init__(self,m1,m2):
        self.m1=m1
        self.m2=m2
        
    def __gt__(self,other):  #This method overloads the opertor > 
        marks1=self.m1+self.m2
        marks2=other.m1+other.m2
        if marks1>marks2:
            return True
        else:
            return False
    
    def __str__(self): #Overloading tostring or str method which is called when the object is printed
        return 'college:{0},Marks1:{1},Marks2{2}'.format(self.college,self.m1,self.m2)
        


amol=students(10,20)
ramesh=students(15,20)

if(amol>ramesh):
    print("Amol wins")
else:
    print("Ramesh wins")

print(amol)