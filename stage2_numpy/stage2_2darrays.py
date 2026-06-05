import numpy as np

# 2D array — rows and columns like a spreadsheet
scores = np.array([
    [85, 90, 78],   # Veloz99's scores
    [92, 88, 95],   # Ada's scores
    [76, 82, 80]    # Rex's scores
])



print("\nShape:", scores.shape)  # rows x columns

# Accessing data
print("Rex Math's  score:",scores[2][0])
print("Rex English  score:",scores[2][1])
print("Rex   Science : ", scores[2][2])

print("Everyone's Maths scores:", scores[:, 0])   # all rows, column 0
print("Everyone's English scores:", scores[:, 1]) # all rows, column 1
print("Everyone's Science scores:", scores[:, 2]) # all rows, column 2



print("Highest score : ", np.max(scores))

# Math on rows and columns
print("\nAverage per student:", np.mean(scores, axis=1))  # average across columns
print("Average per subject:", np.mean(scores, axis=0))   # average down rows