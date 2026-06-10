import pandas as pd

data = {
    "patient":   ["James", "Sarah", "Mike", "Zara", "Tunde", "Amaka"],
    "age":       [45, 32, 67, 28, 54, 41],
    "temperature": [37.2, 38.9, 36.8, 39.5, 37.1, 38.3],
    "heartrate": [72, 95, 68, 110, 75, 88],
    "city":      ["Lagos", "Abuja", "Kano", "Lagos", "Ibadan", "Abuja"]
}

df = pd.DataFrame(data)

print("Full Dataframe:")
print(df)

print("\nShape: ", df.shape)

print("\nBasic stats:")
print(df.describe())

print(df[df["temperature"] > 38])

print(df[df["city"] == "Lagos"])

print("Heartrate:")
print(df["heartrate"])

print("Average heartrate:")
print(df["heartrate"].mean())

# find the maximum age
oldest_age = df["age"].max()  # gives 67
# filter the row where age equals that maximum
print(df[df["age"] == oldest_age])

print(df.head(3))
# count how many patients are from Abuja
print(df[df["city"] == "Abuja"].shape[0])

print("Bobola is smart")