
import pandas as p

d = {
    'Name': ['Dev', 'Harvi', 'Rushika', 'Shreyas'],
    'Age': [18, 19, 18, 20],
    'Marks': [85, 90, 75, 95]
}

a = p.DataFrame(d)

print("Original Data:")
print(a)

print("\nFiltering:")
print(a[a['Marks'] > 80])

print("\nGrouping:")
print(a.groupby('Age')['Marks'].mean())

print("\nSorting:")
print(a.sort_values(by='Marks'))
