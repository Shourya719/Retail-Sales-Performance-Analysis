import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("data/SampleSuperstore.csv")
clean_df=df.copy()
print(df.head().to_string())
print(df.describe())
print(df.info())
print(df.shape)
print(df.isnull().sum())
print(df.duplicated().sum())

print(df[df.duplicated(keep=False)].to_string()) #935,950  3405,3406  5493,5905   8533,9262  these are indexes of duplicates
clean_df=clean_df.drop(axis=0,index=[950,3406,5905,9262])
clean_df=clean_df.reset_index()
clean_df=clean_df.rename(columns={"index":"index before cleaning"})
print(clean_df["Ship Mode"].unique()) 
print(clean_df["Segment"].unique()) 
print(clean_df["Region"].unique()) 
print(clean_df["Category"].unique()) 
print(clean_df["Sub-Category"].unique()) 
print(clean_df["Ship Mode"].value_counts()) 
print(clean_df["Segment"].value_counts()) 
print(clean_df["Region"].value_counts()) 
print(clean_df["Category"].value_counts()) 
print(clean_df["Sub-Category"].value_counts()) 

#brute force
for i in clean_df["Profit"]:
    if(i==0):
        print("zero found ",i)
    elif(i<0):
        print("neg is",i)
for i in clean_df["Sales"]:
    if(i==0):
        print("zero is",i)
    elif(i<0):
        print("neg is",i)
for i in clean_df["Quantity"]:
    if(i==0):
        print("zeros is",i)
    elif(i<0):
        print("neg is",i)
for i in clean_df["Discount"]:
    if(i==0):
        print("zero is",i)
    elif(i<0):
        print("neg is",i)
for i in clean_df["Postal Code"]:
    if(i==0):
        print("zero found is",i)
    elif(i<0):
        print("neg is",i,)

#optimal way
list=["Sales","Quantity","Discount","Profit","Postal Code"]
for i in list:
    print(clean_df[i].le(0).sum()," of ",i)
    print(clean_df[i].eq(0).sum(),"of",i)
    print(clean_df[i].max(),"of",i)
    print(clean_df[i].min(),"of",i)
    print(clean_df[i].gt(0).sum(),"of",i)

print(clean_df.columns)
print(clean_df["Country"].value_counts()) #all from united states
print(clean_df["City"].unique())
city_counts=pd.DataFrame(clean_df["City"].value_counts())
#print(city_counts.columns)
plt.figure(figsize=(10,20))
plt.bar(clean_df["City"].unique(),city_counts["count"])
plt.title("Distribution of Cities superstore")
plt.xlabel("Cities")
plt.ylabel("How many superstores are there")
plt.xticks(rotation=90)
plt.show()
#print(clean_df["State"].value_counts().to_string())
