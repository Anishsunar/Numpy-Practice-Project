import numpy as np
import pandas as pd
#loading the data set
df = pd.read_csv("hetauda-raw-air-quality.csv")
print(df.head())
# print(df.tail())
"""arr = np.array(df.iloc[0: ,2])
for number in arr:
    if number == " ":
        print("NaN")
    print(number)"""
# replacing " " with nan
df.replace(" ",np.nan, inplace = True)
print(df.head())
# print(df.columns)
#checking the missing values
print("Missing values in each column")
print(df.isnull().sum())
#getting the average and replacing with avg
df.fillna(df.mean(numeric_only=True), inplace=True)
"""df[" pm25"].fillna(df[" pm25"].mean(),inplace = True)
df[" pm10"].fillna(df[" pm10"].mean(),inplace = True)"""
df.replace([np.inf, -np.inf],np.nan, inplace = True)
df.fillna(df.mean(numeric_only=True), inplace = True)
#remove duplicates
df.drop_duplicates(inplace=True)

#replacing negative air quality

df[" pm25"] = df[" pm25"].apply(lambda x: np.nan if x < 0 else x)
df[" pm10"] = df[" pm10"].apply(lambda x: np.nan if x < 0 else x)
df.fillna(df.mean(numeric_only=True), inplace=True)
#handeling outliers
pm25_mean = df[" pm25"].mean()
pm25_std = df[" pm25"].std()
lower_bound = pm25_mean - (3*pm25_std)
lower_bound = pm25_mean + (3*pm25_std)

pm10_mean = df[" pm10"].mean()
pm10_std = df[" pm10"].std()
lower_bound = pm10_mean - (3*pm10_std)
upper_bound = pm10_mean + (3*pm10_std)

#removing  too high and too low
df = df[(df[" pm25"]>= lower_bound) & (df[" pm25"]<= upper_bound) ]

print(df.head())
df.to_csv("Cleaned-hetauda-raw-air-quality.csv",index = False)
print("data cleaning complete! saved as 'Cleaned-hetauda-raw-air-quality.csv'")