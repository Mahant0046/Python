class animal:

    an="I am animal lover" #this is class variable or a static variable
    def __init__(self,name,sound):
        # Thease are the instace variables
        self.name=name
        self.sound=sound
        print(name," object is created")

    def display(self):
        print(self.name," sound is ",self.sound)

# we can can call display method two types method -1
cat=animal('cat',"Meow")
print(cat.an)
animal.display(cat)



dog=animal("dog","bark")
# Method -2
dog.display()
