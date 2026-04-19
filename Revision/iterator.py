nums=[1,2,3,4,5.]

# Converting object to iterator
nums=iter(nums)
print(nums)


print(nums.__next__())
print(nums.__next__())
print(nums.__next__())
print(next(nums))
print(nums.__sizeof__())
print(nums.__init__())


# Creating own iterator object
class iterdemo:
    def __init__(self):
        self.c=1
    
    def __iter__(self):
        return self

    def __next__(self):
        val=self.c
        self.c+=1

        if self.c<=10:
            return val
        else:
            raise StopIteration


i=iterdemo()
i=iter(i)
for j in i:
    print(j)