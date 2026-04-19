# By default there is abstract clas concept in python
# we can acheive this by using module ABC(abstract base class)

from abc import  *

class A:
    def display(self):
        pass

obj=A()
obj.display()


class B(ABC):
    @abstractmethod
    def display(self):
        pass

class C(B):
    def __init__(self):
        pass

    def display(self):
        print("Implementaion of abstract class")


c=C()
# b=B()
# b.display()
