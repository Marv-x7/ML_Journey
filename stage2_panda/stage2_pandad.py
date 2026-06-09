import pandas as pd

# A DataFrame is like an Excel spreadsheet in Python
data = {
    "name":    ["Veloz99", "Ada", "Rex", "Bella", "Leo"],
    "age":     [14, 20, 18, 16, 22],
    "score":   [85, 92, 76, 88, 78],
    "city":    ["Osogbo", "Lagos", "Abuja", "Kano", "Ibadan"]
}

# pd.DataFrame turns a dictionary into a table
df = pd.DataFrame(data)

# prints the entire table
print("Full DataFrame:")
print(df)

# head(3) shows only the first 3 rows — useful for big datasets
print("\nFirst 3 rows:")
print(df.head(3))

# shape — how many rows and columns (rows, columns)
print("\nShape:", df.shape)

# columns — list of all column names
print("\nColumn names:", df.columns.tolist())

# describe() — automatic statistics for every number column
# shows count, mean, min, max, and percentiles
print("\nBasic stats:")
print(df.describe())

# accessing one column — like scores[:, 2] in numpy but with a name
print("\nAll scores:")
print(df["score"])

# filtering rows — only students who scored above 80
print("\nStudents above 80:")
print(df[df["score"] > 80])

# accessing one specific value
print("\nVeloz99's city:", df["city"][0])