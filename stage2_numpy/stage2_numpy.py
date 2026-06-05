import numpy as np

# A numpy array is like a list but WAY more powerful
normal_list = [1, 2, 3, 4, 5]        # regular Python list
numpy_array = np.array([1, 2, 3, 4, 5])  # numpy array

print("List:", normal_list)
print("Array:", numpy_array)

# The magic — math on entire arrays at once
print("\n--- Math on whole array at once ---")
print("x2:", numpy_array * 2)
print("+10:", numpy_array + 10)
print("squared:", numpy_array ** 2)

# This is why ML uses numpy — imagine doing this on 1 million numbers
scores = np.array([85, 90, 78, 92, 88, 76, 95])
print("\n--- Student scores ---")
print("Average:", np.mean(scores))
print("Highest:", np.max(scores))
print("Lowest:", np.min(scores))
print("Total:", np.sum(scores))