import array as a
list=[8,9,10,11,12]
#Creating array in python 
arr=a.array('i',[1,2,3,4,5,6,7])
# Array methods
arr.append(8)
arr.reverse()
arr.remove(8)
arr.fromlist(list)
print(arr.buffer_info()) #adress followed by size
print(arr)
