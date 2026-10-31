# Write a Python program to read a CSV file using Pandas and display the first five rows of the dataset.

import matplotlib.pyplot as plt
import pandas as pd
df = pd.read_csv('C:\\Users\\Asus\\Desktop\\GitHub\\GenAI-tt\\data.csv')
print(df.head(5))

# Write a Python program to display basic information about a CSV dataset such as shape, columns, and data types using Pandas.
print("Shape of the dataset:", df.shape)
print("Columns in the dataset:", df.columns)
print("Data types of the columns:\n", df.dtypes)
print("Basic information about the dataset:\n", df.info())
print("Summary statistics of the dataset:\n", df.describe())
# Write a Python program to select a single column and multiple columns from a CSV file using Pandas.
single_column = df['Name']
multiple_columns = df[['Name', 'Age']]
print("Single column (Name):\n", single_column)
print("Multiple columns (Name and Age):\n", multiple_columns)
# Write a Python program to filter rows from a CSV file where a numeric column value is greater than a given threshold.
threshold = 30
filtered_rows = df[df['Age'] > threshold]
print("Filtered rows (Age > 30):\n", filtered_rows)
# Write a Python program to sort a CSV dataset based on a column using Pandas and display the sorted result.
sorted_df = df.sort_values(by='Age')
print("Sorted dataset by Age:\n", sorted_df)
# Write a Python program to handle missing values in a CSV file using Pandas (detect and replace missing values).
print("Missing values in each column:\n", df.isnull().sum())
df = df.fillna(0)  # Replace missing values with 0
# Write a Python program to create a line plot using Matplotlib to visualize data from a Pandas DataFrame.

plt.plot(df['Age'], df['Name'])
plt.xlabel('Age')
plt.ylabel('Name')
plt.title('Age vs Name')
plt.show()
# Write a Python program to generate a bar chart using Matplotlib for grouped data obtained using Pandas.
df.groupby('Age').size().plot(kind='bar')
plt.xlabel('Age')
plt.ylabel('Count')
plt.title('Count of Names by Age')
plt.show()
# Write a Python program to visualize the distribution of a numerical column from a CSV file using a histogram.
df['Age'].plot(kind='hist', bins=10)
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.title('Distribution of Age')
plt.show()
# Write a Python program that reads a CSV file, performs data analysis using Pandas, and visualizes the results using multiple Matplotlib plots.
df = pd.read_csv('C:\\Users\\Asus\\Desktop\\GitHub\\GenAI-tt\\data.csv')
# Data Analysis
print("Shape of the dataset:", df.shape)
print("Columns in the dataset:", df.columns)
print("Data types of the columns:\n", df.dtypes)
print("Missing values in each column:\n", df.isnull().sum())
print("Summary statistics of the dataset:\n", df.describe())
# Visualization
plt.figure(figsize=(12, 8))
plt.subplot(2, 2, 1)
plt.plot(df['Age'], df['Name'])
plt.xlabel('Age')
plt.ylabel('Name')
plt.title('Age vs Name')
plt.subplot(2, 2, 2)
df.groupby('Age').size().plot(kind='bar')   
plt.xlabel('Age')
plt.ylabel('Count')
plt.title('Count of Names by Age')
plt.subplot(2, 2, 3)
df['Age'].plot(kind='hist', bins=10)
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.title('Distribution of Age')
plt.tight_layout()
plt.show()
