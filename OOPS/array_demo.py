import numpy as np

# a=np.array([10,20,30,40,50])
# print(a)

# Indexing

# import numpy as np
# a=np.array([10,20,30,40,50])
# # print(a[2])
# print(a[-1])

# Slicing

# import numpy as np
# a=np.array([1,2,3,4,5,6,7])
# print(a[1:4])
# print(a[::3])
# print(a[:3])
# print(a[2:])
# print(a[::2])

# Shape

# a=np.array([[1,2,3],
#             [4,5,6]])
# print(a.shape)
# print(a.ndim)

# a=np.array([1,2,3,4,5,6])
# print(a.shape)
# print(a.ndim)
# b=a.reshape(2,3)
# print(b)
# b=a.view()
# c=a.copy()
# a[0]=100
# print(b)
# print(c)

# a=np.array([10,20,30,40])
# b=np.array([50,60,70,80])
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)

# a= np.array([[1,2,3],
#              [4,5,6]])
# print(a[1,2])1

# Random function
# print(np.random.randint(1,10))
# print(np.random.rand(3))
# print(np.random.rand(3,3))
# print(np.random.randint(1,9))
# print(np.random.randn(2,3))

# Stacking
# a=np.array([1,2,3])
# b=np.array([6,7,8])
# print(np.stack(((a,b))))