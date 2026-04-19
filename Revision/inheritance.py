class A:

    def feature1(self):
        print("Feature1 is working")
    
    def feature2(self):
        print("Feature2 is working")

class B(A):
     
     def feature3(self):
        print("Feature3 is working")
    
     def feature4(self):
        print("Feature4 is working")

class C(B):
     
     def feature5(self):
        print("Feature5 is working")
    
   
a=A()
b=B()
c=C()

# Single level inheritance
# b.feature1()
# b.feature2()

