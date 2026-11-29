import pandas as p

d = p.read_csv("input.csv")

print("Data from CSV file:")
print(d)

d.to_csv("output.csv", index=False)

print("Data written successfully.")