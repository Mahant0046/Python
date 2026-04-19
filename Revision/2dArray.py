from numpy import *

# arr=array([[1,2,3,4],[6,7,8,9]])
# print(arr.shape)
# print(arr.transpose())
# print(arr.reshape(2,2,2))

# Working with matrix

arr1=matrix('1,2,3;4,5,6;7,8,9')
arr2=matrix('1,2,3;4,5,6;7,8,9')
# Matrix addition
print("Addition of two matrix is :\n", arr1+arr2)

# Matrix substraction
print("Substraction of two matrix is :\n", arr1-arr2)

# Matrix Mulitiplication 
print("Mulitiplication of two matrix is :\n", arr1*arr2)

# Matrix Division
print("Division of two matrix is :\n",arr1/arr2)
