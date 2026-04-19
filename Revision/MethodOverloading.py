# There is no method overloading in python
# but we can achive this indirectly

class addition:
     
     def __init__(self):
         pass

     def add(self,a=None,b=None,c=None):
        s=0
        if (a!=None and b!=None and c!=None):
            s= a+b+c

        elif (a!=None and b!=None):
            s= a+b   
        
        else:
            s= a
        return s
        
        
a=addition()
print(a.add(2,4,3))