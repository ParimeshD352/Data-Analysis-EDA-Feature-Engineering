import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_excel('flight_price.xlsx')
print(df.info())

# feature engineering and eda]

# first we will seperate the date , month and year and make three new columns

df['Date'] = df['Date_of_Journey'].str.split('/').str[0].astype(int)
df['Month'] = df['Date_of_Journey'].str.split('/').str[1].astype(int)
df['Year'] = df['Date_of_Journey'].str.split('/').str[2].astype(int)

df.drop('Date_of_Journey', axis=1, inplace=True)
# print(df.head())
# print(df.info())

# Similarly we will seperate the arrival time on basis of hours and minutes

df['Arrival_Time'] = df['Arrival_Time'].apply(lambda x: x.split(' ')[0])

df['Arrival_Hours'] = df['Arrival_Time'].str.split(":").str[0].astype(int)
df['Arrival_Minutes'] = df['Arrival_Time'].str.split(":").str[1].astype(int)

# print(df.head())

df.drop("Arrival_Time", axis=1, inplace=True)

df['Dep_Hours'] = df['Dep_Time'].str.split(':').str[0].astype(int)
df['Dep_Minutes'] = df['Dep_Time'].str.split(':').str[1].astype(int)

df.drop('Dep_Time', axis=1, inplace=True)

df['Total_Stops'] = df['Total_Stops'].map({'non-stop':0, '1 stop':1, '2 stops': 2, '3 stops': 3, '4 stops': 4})

print(df['Total_Stops'])


# Now we will convert the categorical value into the machine ready numerical value

from sklearn.preprocessing import OneHotEncoder

encoder = OneHotEncoder()

encoded_df = encoder.fit_transform(df[['Airline', 'Source', 'Destination']]).toarray()

newData = pd.DataFrame(encoded_df, columns=encoder.get_feature_names_out())

df = pd.concat([df, newData], axis=1)

print(df.info())