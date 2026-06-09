import pandas as pd

# it used to read data from the csv
df = pd.read_csv("output.csv")

# it is used  to print head of dataset

print(df.head())
print(df.head(10))
# it is used to print the last data of the dataset of from the bottom
print(df.tail())
print(df.tail(3))

# this is used to return the rows and columns numbers in dataset
print(df.shape)

# this is used to return the rows in the dataset
print('Number of rows ', df.shape[0])
# this used to return the number of columns in dataset
print('Number of columns', df.shape[1])
#this is used to print all the information about the dataset
print(df.info())
# this is used find the null values in the dataset but returns only boolean values
print(df.isnull())
# false means no null values true means null values present
# this is used to return values null values by row wise
print(df.isnull().sum(axis=0))
# this is used to return null values by column wise
print(df.isnull().sum(axis=1))
# this gets overall statistics about the dataset it wil return statistics of numerical values
print(df.describe())
# if we want statistics about all columns then we use
print(df.describe(include='all'))
# if we to find unique value from an columns eg gender column
print(df['Gender'].unique())
# finding the number of unique values in column or gender column
print(df['Gender'].nunique())
# Display count of unique values in gender column
print(df['Gender'].value_counts())
# find total number of students having marks between 90 to 100 using between method

# this weil return boolean only
print(df['Marks']>=90)
# this returns actual values
print(df[df['Marks']>=90])
# tell how many students
print("the total number of students above 90 marks is :",len(df[df['Marks']>=90]))
# this will also return same as above
print("the total number of students above 90 marks is : ",sum(df['Marks'].between(90,100)))

# Finding average marks
# printing theaverage marks or returns average marks
print("The average of students marks : ",
df['Marks'].mean())

# finding the maximum marks of student
print("The maximum marks of an students is : ", df['Marks'].max())

# Apply Method
# we create function name
def mark(x):
  return x/2
# we call the fucntion here to half our marks
print(df['Marks'].apply(mark))

# adding new column or feature in the dataset
df['Half_marks'] = df['Marks'].apply(mark)
print(df)

# find length of strings in column
print(df['Student'].apply(len))

# here we are converting male = 1 female = 0
print(df['Gender'].map({'Male':1, 'Female':0}))

# added an new column or feature name Male_female

df['Male_Female'] = df['Gender'].map({'Male': 1, 'Female':0})

print(df)

# Removing or dropping an column
df.drop('Male_Female',axis=1)
print(df.head())

