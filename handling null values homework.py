#importing libraries
import numpy as np
import pandas as pd
import seaborn as sns

#import the graph and labelling it with the variable d 
d = pd.read_csv("Penguins Data.csv")

#testing if database works by printing only 5 columns
print(d.head())
print(d.isnull().sum())

#Finding all the n/a and nan missing values 
missing_values = ["N/a","na",np.nan]
d = pd.read_csv("Penguins Data.csv",na_values = False)
print(d.isnull().sum())
print(d.isnull().any())
print(d.dropna())
print(d.fillna(10000))
print(d.fillna(method = "ffill"))
print(d.fillna(method = "bfill"))