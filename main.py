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
categories=["Sales","Quantity","Discount","Profit","Postal Code"]
for i in categories:
    print(clean_df[i].le(0).sum()," is less than equal to 0 of ",i)
    print(clean_df[i].eq(0).sum(),"is equal to 0 of",i)
    print(clean_df[i].max(),"is max of",i)
    print(clean_df[i].min(),"is min of",i)
    print(clean_df[i].gt(0).sum(),"is greater than 0 of",i)

#brute force
temp=pd.DataFrame(clean_df["Profit"].le(0).items(),columns=["index","boolean_value"])
print(temp)
profit_status=[]
for value in temp["boolean_value"]:
    if(value==True):
        profit_status.append("either 'No Profit' or 'Loss'")
    else:
        profit_status.append("Profit")
clean_df["Profit/Loss"]= profit_status
print(clean_df[["Profit","Profit/Loss"]].to_string()) #to know where is profit and where is loss

#optimal way
conditions=[
    clean_df["Profit"]<0,
    clean_df["Profit"]==0,
    clean_df["Profit"]>0]
choices=["Loss","No Profit","Profit"]
clean_df["Profit/Loss"]=np.select(conditions,choices)
print(clean_df[["Profit", "Profit/Loss"]].head(20)) #to know where is profit and where is loss

print(clean_df["Country"].value_counts()) #all are from united states

print(clean_df["City"].unique())
city_counts=pd.DataFrame(clean_df["City"].value_counts().head(20).items(),columns=["City","Counts"])
print(city_counts)
plt.figure(figsize=(8,13))
bars=plt.barh(city_counts["City"],city_counts["Counts"],color="green")
plt.bar_label(bars,padding=4) #to add counts in front of bars
plt.title("Distribution of Cities superstores")
plt.ylabel("Cities")
plt.xlabel("How many superstores are there")
plt.savefig("visualization/Distribution of Cities superstores.png")
plt.show()

print(clean_df["State"].unique())
state_counts=pd.DataFrame(clean_df["State"].value_counts().head(20).items(),columns=["State","Counts"])
print(state_counts)
plt.figure(figsize=(8,13))
bars=plt.barh(state_counts["State"],state_counts["Counts"],color="red")
plt.bar_label(bars,padding=4) #to add counts in front of bars
plt.title("Distribution of States superstores")
plt.ylabel("States")
plt.xlabel("How many superstores are there")
plt.savefig("visualization/Distribution of States superstores.png")
plt.show()


