import numpy as np

# Creating arrays quickly
zeros = np.zeros((3, 3))      # 3x3 array of zeros
ones = np.ones((2, 4))        # 2x4 array of ones
random = np.random.rand(3, 3) # 3x3 random numbers

print("Zeros:")
print(zeros)

print("\nOnes:")
print(ones)

print("\nRandom:")
print(random)

# Range of numbers
nums = np.arange(0, 20, 2)  # 0 to 20, step 2
print("\nEven numbers:", nums)

# Reshape — change the shape without changing data
reshaped = np.arange(12).reshape(3, 4)  # 12 numbers into 3 rows 4 columns
print("\nReshaped:")
print(reshaped)
print("Shape:", reshaped.shape)