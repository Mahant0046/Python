from numpy import * 

# Various methods of Creating arrays 
# Using array method
# arr=array([1,2,3,4,5],float)
# print(arr)

# Using linspace method
# arr=linspace(1,12)   #It takes two arguments start,end,no of partitions 
# print(arr)

# Using arange method
# arr=arange(1,10,2)
# print(arr)

# Using logspace method
# It is similar to linspace but it divides based on logvalues
# arr=logspace(1,10)
# print(arr)

# Using zeros method
# arr=zeros(5,int)
# print(arr)

# Using ones method
# arr=ones(10)
# print(arr)



# Copying array to different array
arr1=array([1,2,3,4,5,6])
# arr2=arr1
# print(arr1)
# print(arr2)
# print(id(arr1))
# print(id(arr2))

# Shallow copy
arr2=arr1.view()
arr2[2]=8
print(arr1,id(arr1))
print(arr2,id(arr2))

# Deep copy
arr2=arr1.copy()
arr2[1]=10
print(arr1,id(arr1))
print(arr2,id(arr2))

