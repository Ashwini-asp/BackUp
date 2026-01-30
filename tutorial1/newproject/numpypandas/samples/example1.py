import numpy as np

arr=np.array([1,2,3])
print(arr)
arr1=np.array([[4,6,3],[8,6,9]])
print(arr1)
#Dimension
print(arr.ndim)
print(arr1.ndim)
#shape
print(arr.shape)
print(arr1.shape)

#datatype
print(arr.dtype)
print(arr1.dtype)

#sum
print(sum(arr))
print(np.add(arr,arr1))

#sqrt
sqr=np.sqrt(arr)
print(sqr)

#transpose
trans=arr1.T
print(trans)

#arrange
sequence=np.arange(10)
print(sequence)

#zero's, one's, linespace
print(np.zeros((2,3)))
print()
print(np.ones((3,2)))
print()
print(np.linspace(0,20,5))
print()
print("-"*40)
a=np.array([1,2,3])
b=np.array([5,6,7])
print(f"Arrays:{a+b}")
