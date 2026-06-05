import numpy as np

scores = np.array([
    [72, 85, 90, 68],   # Veloz99
    [88, 92, 78, 95],   # Ada
    [65, 70, 80, 75],   # Rex
    [90, 88, 92, 85],   # Bella
    [78, 65, 70, 88]    # Leo
])

# 1. Shape
print("Shape of the array:", scores.shape)

# 2. Bella's scores
print("Bella's scores:", scores[3, :])

# 3. Everyone's Science scores (column 2)
print("Science scores:", scores[:, 2])

# 4. Average per student
print("Average per student:", np.mean(scores, axis=1))

# 5. Average per subject
print("Average per subject:", np.mean(scores, axis=0))

# 6. Highest and lowest
print("Highest score:", np.max(scores))
print("Lowest score:", np.min(scores))

# 7. Scores above 85
print("Scores above 85:", scores[scores > 85])

# 8. Count scores above 85
print("Count above 85:", np.sum(scores > 85))

# 9. Zeros array same shape
zeros = np.zeros(scores.shape)
print("Zeros array:\n", zeros)

# 10. Total sum
print("Total marks in exam:", np.sum(scores))