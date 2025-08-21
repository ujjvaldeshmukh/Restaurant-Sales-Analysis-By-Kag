# Importing the Required Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Importing the dataset
data = pd.read_csv("Sales-Data-Analysis.csv")

data

data.info()                                      # to show some basic informations about the dataset

data.head()

data.Manager

data.Manager.unique()                     # to show all the unique values of the column

data.Manager.nunique()                      # to show count of unique values present in the column

data['Manager'] = data['Manager'].str.strip().str.replace(r'\s+', ' ', regex=True)   # to remove extra spaces in names

data.head(20)

data['Manager'].unique()             # to show all the unique values of the column

data['Manager'].nunique()             # to show count of unique values present in the column

data

data.info()                               # to get some basic info about the dataframe

data.Quantity = data.Quantity.astype(float)  # to change the datatype of a column

data.info()                                  # to get some basic info about the dataframe

data.info()                                  # to get some basic info about the dataframe

data.Quantity

data.Quantity = data.Quantity.astype(int)             # to change the datatype of a column

data['Quantity']

data['Order ID'] = data['Order ID'].astype(int)        # to change the datatype of a column
data['Price'] = data['Price'].astype(float)            # to change the datatype of a column

data.info()                                       # to get some basic info about the dataframe

data.Date = pd.to_datetime(data.Date, format = 'mixed')          # to convert the datatype into datetime format

data.Date.dtype                                # to check the datatype of any column

data.info()

data

# Analyzing the Data
# Q.1) Most Preferred Payment Method ?
data.head()                       # to show top 5 records of the dataframe

data['Payment Method'].unique()                       # to show the unique values of a column

data['Payment Method'].nunique()                      # to show the count of unique values in a column

data['Payment Method'].value_counts()                 # to show the unique values of a column with their counts

data['Payment Method'].value_counts(normalize=True)*100    # to get the result in percentage

data['Payment Method'].value_counts().plot(kind='bar') ;   # to draw the bar graph

# Q.2) Most Selling Product ?
# By Quantity
# By Revenue

# By Quantity

data.head()

data.groupby('Product')['Quantity'].sum()            # to make the group of unique values of a column

data.groupby('Product')['Quantity'].sum().sort_values(ascending=False)   # to sort the result

most_quantity = data.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
most_quantity

type(most_quantity)                   # to the type of the variable

most_quantity = most_quantity.reset_index()     # To convert the index of a Series into a column to form a DataFrame
most_quantity

type(most_quantity)                   # to the type of the variable

plt.figure(figsize = (9,4))
plt.bar(most_quantity['Product'], most_quantity['Quantity'], color = ['red', 'black', 'green', 'yellow', 'cyan'], width=0.4)
plt.title("Most Selling Product - By Quantity")              
plt.xlabel("Product")
plt.ylabel("Quantity");

# By Revenue
data.head()

data['Revenue'] = data['Price'] * data['Quantity']       # to create a new column 'Revenue'

data

data.groupby('Product')['Revenue'].sum().sort_values(ascending = False) # to make the group of unique values of a column

most_revenue = data.groupby('Product')['Revenue'].sum().sort_values(ascending = False)
most_revenue

most_revenue = most_revenue.reset_index()         # To convert the index of a Series into a column to form a DataFrame
most_revenue

plt.figure(figsize=(9, 4))
plt.bar(most_revenue['Product'], most_revenue['Revenue'], color = ['green', 'red', 'black', 'yellow', 'cyan'], width = 0.3);
plt.title("Most Selling Product - By Revenue")       # setting the title       
plt.xlabel("Product")                                # setting the x-axis label
plt.ylabel("Revenue");                               # setting the y-axis label

# Q.3) Which city had maximum revenue or Which Manager earned maximum revenue

data

data.City.unique()                       # to check the unique values of the column 'City'

data.City.nunique()                      # to check the count of unique values of the column 'City'

data.groupby('City')['Revenue'].sum().sort_values(ascending=False)   # using groupby on 'City' & 'Revenue' column

data.Manager.nunique()                   # to check the count of unique values of the column 'Manager'

data.Manager.unique()                   # to check the unique values of the column 'Manager'

data.groupby('Manager')['Revenue'].sum().sort_values(ascending=False)   # using groupby on 'Manager' & 'Revenue' column

# Q.4) Date wise revenue
data.head()

data.Date.dtype

data.info()

data.plot('Date', 'Revenue', color='red', linewidth=2, figsize=(9,4)) 
plt.title("Date wise Revenue")                        # setting the title
plt.xlabel("Date")                                    # setting the x-axis label
plt.ylabel("Revenue")                                 # setting the y-axis label
plt.show()

# Q.5) Average Revenue
data.head()

data['Revenue'].mean()

# Q.6) Average Revenue of November & December month
data.head()

data['Month'] = data['Date'].dt.month              # creating a new column showing Month only
data

m11 = data[data['Month'] == 11]          # filtering the records with month '11'
m11

m11.Revenue.mean()                           # to show the mean revenue

m12 = data[data.Month == 12]                  # filtering the records with month '12'
m12

m12.Revenue.mean()                                  # to show the mean revenue

# Q.7) Standard Deviation of Revenue and Quantity?
data['Quantity'].std()

data['Revenue'].std()

# Q.8) Variance of Revenue and Quantity ?
data['Quantity'].var()

data['Revenue'].var()

# Q.9) Is revenue increasing or decreasing over time?
data.head()

m11 = data[data['Month'] == 11]          # filtering the records with month '11'
m11

m11['Revenue'].sum()

m12 = data[data.Month == 12]                  # filtering the records with month '12'
m12

m12.Revenue.sum()

# Q.10) Average 'Quantity Sold' & 'Average Revenue' for each product ?
data.head()

data.groupby('Product')[['Quantity', 'Revenue']].agg({'Quantity':'mean', 'Revenue':'mean'})  # using agg() with groupby()
