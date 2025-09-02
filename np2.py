import numpy as np

list = [1,2,3,4,5]
arr = np.array(list)

arr2 = np.array([[1,2,3],[4,5,6]])
print((arr * 10))

print(arr2.dtype)
print(arr2.shape)
print(arr2.ndim)


zeros = np.zeros(5)
ones = np.ones(5)
print(zeros)
print(ones)

arr4 = np.arange(1,10)
arr5 = arr4.reshape(3,3)
print(arr5.shape)
print(arr5)

arr6 = np.array([4,3,2,5,1])
arr7 = np.sort(arr6)
print(arr7)

print(arr6[1])
print(arr2[0,2])
