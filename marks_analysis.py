import pandas as pd
import matplotlib.pyplot as plt
# reading the csv file
df = pd.read_csv("Student.csv")
# calculating average
df["Average"] = (df["Maths"] + df["Physics"] + df["English"]) / 3

print("Student Data:\n")
print(df)

# searching topper
topper = df.loc[df["Average"].idxmax()]

print("\nTopper:")
print(topper["Name"], "-", round(topper["Average"], 2))

# Plot average marks
plt.bar(df["Name"], df["Average"])
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.title("Student Average Marks")
plt.show()