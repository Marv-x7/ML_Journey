import pandas as pd

data = {
    "name":  ["Veloz99", "Ada", "Rex", "Bella", "Leo"],
    "score": [85, 92, 56, 78, 45],
    "age":   [14, 20, 18, 16, 22]
}
df = pd.DataFrame(data)
print(df)

# basic filter
print(df[df["score"] > 70])

# two conditions
print(df[(df["score"] > 70) & (df["age"] < 18)])   # score above 70 AND age below 18
print(df[(df["score"] < 60) | (df["age"] > 20)])   # score below 60 OR age above 20

# count
print(df[df["score"] > 70].shape[0])