import pandas as pd
import numpy as np
arr = np.array([1, 2, 3, 4])
print(arr)
print(arr[2])
print(arr[2:3])
print(type(arr))
ar = np.array([[1, 2, 3], [4, 5, 6]])
for x in ar:
    print(x)
for m in ar:
    for n in m:
        print(n)
arr1 = np.array([1, 3, 5])
arr2 = np.array([2, 4, 6])
arrr = np.concatenate((arr1, arr2))
print(arrr)
arr = np.array([1, 2, 3, 4, 3, 5, 6, 3])
newarr = np.array_split(arr, 3)
print(newarr)
x = np.where(arr == 3)
print(x)
newar = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])
print(newar.shape)
newaar = arr.reshape(4, 2)
print(newaar)

data = {'Name': ['John', 'Anna', 'Peter', 'Linda'],
        'Age': [28, 24, 35, 32],
        "City": ['New York', 'Paris', 'Berlin', 'London'],
        'Qualification': ['Bachelors', 'Masters', 'PhD', 'Bachelors']}
df = pd.DataFrame(data)
print(df[['Name', 'Qualification']])

df = pd.read_csv('C:\\Users\\Asus\\Desktop\\GitHub\\GenAI-tt\\data.csv')
print(df)
