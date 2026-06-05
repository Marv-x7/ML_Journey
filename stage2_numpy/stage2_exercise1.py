import numpy as np

temps = np.array([36.6, 37.1, 36.8, 38.2, 36.5, 37.8, 36.9])

print("Average temperature:", np.mean(temps))
print("All temps above 37:", temps[temps > 37])
print("High temps count:", np.sum(temps > 37))