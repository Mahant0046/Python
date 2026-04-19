# If the child class doesn't have init method of its own it 
# will call the init of parent method

class A:
    def __init__(self):
        print("Constructor of A")

class B:
     def __init__(self):
        print("Constructor of B")

class C(A):
   pass
        

obj=C()


# MRO(method resolution order ) when we inheriting multiple classes if the 
# both parent classes has same method or both having constuctor then it will 
# call the constructor or a method from left to right

class A:
    def __init__(self):
        print("init of class A")

    def feature1(self):
        print("Feature1 is working")
    
    def feature2(self):
        print("Feature2 of class A is working")

class B:
     def __init__(self):
         print("init of class B")
     
     def feature3(self):
        print("Feature3 is working")
    
     def feature2(self):
        print("Feature2 of class B is working")

class C(B,A):
     
     def feature5(self):
        print("Feature5 is working")
    
   
c=C()
c.feature2()
