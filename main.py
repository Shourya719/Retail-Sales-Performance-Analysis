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

clean_df.to_csv("data/SampleSuperstore cleaned.csv",index=False)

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
clean_df["Profit/Loss"]=np.select(conditions,choices,default="unknown")
print(clean_df[["Profit", "Profit/Loss"]].head(20)) #to know where is profit and where is loss

print(clean_df["Country"].value_counts()) #all are from united states

print(clean_df["City"].unique())
city_counts=pd.DataFrame(clean_df["City"].value_counts().head(20).items(),columns=["City","Counts"])
print(city_counts)
'''plt.figure(figsize=(8,13))
bars=plt.barh(city_counts["City"],city_counts["Counts"],color="green")
plt.bar_label(bars,padding=4) #to add counts in front of bars
plt.title("Distribution of Cities superstores")
plt.ylabel("Cities")
plt.xlabel("How many superstores are there")
plt.savefig("visualization/Distribution of Cities superstores.png")
plt.show()'''

print(clean_df["State"].unique())
state_counts=pd.DataFrame(clean_df["State"].value_counts().head(20).items(),columns=["State","Counts"])
print(state_counts)
'''plt.figure(figsize=(8,13))
bars=plt.barh(state_counts["State"],state_counts["Counts"],color="red")
plt.bar_label(bars,padding=4) #to add counts in front of bars
plt.title("Distribution of States superstores")
plt.ylabel("States")
plt.xlabel("How many superstores are there")
plt.savefig("visualization/Distribution of States superstores.png")
plt.show()'''

print(clean_df[["Sales","Profit"]].describe()) #both ontains outliers
print(clean_df[["Sales","Profit"]].skew())  #Sales 12.970620,  Profit 7.559882 highly positively skewed
'''plt.boxplot(clean_df["Sales"],orientation="horizontal")#to confirm outliers exist or not
plt.title("box plot of sales")
plt.savefig("visualization/box plot of sales.png")
plt.show()
plt.boxplot(clean_df["Profit"],orientation="horizontal")#to confirm outliers exist or not
plt.title("box plot of profit")
plt.savefig("visualization/box plot of profit.png")
plt.show()
'''
print(clean_df["Quantity"].value_counts().to_string())
print(clean_df["Quantity"].unique())
print(clean_df["Quantity"].value_counts().head(5)) #here are top 5 quantities 
quantity_dist=pd.DataFrame(clean_df["Quantity"].value_counts().items(),columns=["Quant","counts"])
'''plt.figure(figsize=(10,15))
plt.subplot(1,2,1)
plt.bar(quantity_dist["Quant"],quantity_dist["counts"],edgecolor="black")
plt.xlabel("quantities")
plt.ylabel("frequency")
plt.title("bar graph of quantities")
plt.subplot(1,2,2)
plt.pie(x=quantity_dist["counts"].head(10),labels=quantity_dist["Quant"].head(10),autopct="%1.2f%%")
plt.title("pie chart of quantities")
plt.suptitle("Distributiom of Quantities")
plt.savefig("visualization/Distributiom of Quantities.png")
plt.show()'''
print(clean_df["Discount"].value_counts().to_string())
print(clean_df["Discount"].unique())
print(clean_df["Discount"].value_counts().head(5)) #here are top 5 discounts 
discount_dist=pd.DataFrame(clean_df["Discount"].value_counts().head(6).items(),columns=["Disct","counts"])
'''plt.pie(labels=discount_dist["Disct"],x=discount_dist["counts"],autopct="%1.2f%%")
plt.title("pie chart of discounts")
plt.savefig("visualization/Distributiom of Discounts.png")
plt.show()'''

print(clean_df["Sales"].head(15))
print(clean_df["Sales"].sum())# total revenue generated
print(clean_df["Profit"].sum()) #total profit earned
print(clean_df["Quantity"].sum()) #total quantity sold
print("Overall Profit margin =", ((clean_df["Profit"].sum()/clean_df["Sales"].sum())*100))
print(clean_df["Profit/Loss"].value_counts())
print("percentage of loss-making records =",(1870/9990)*100)
print("Expenses =",(clean_df["Sales"].sum()-clean_df["Profit"].sum()))

print("product category that has highest profit, ",clean_df.groupby("Category")[["Sales","Quantity"]].max())
#since all have same max quantity then max profit is in technology
print("product category that has lowest profit, ",clean_df.groupby("Category")[["Sales","Quantity"]].min())
#since all have same min quantity then min profit is in Office Supplies
grouped=clean_df.groupby("Category")[["Profit","Sales"]].sum()
margin=(grouped["Profit"]/grouped["Sales"])*100
print("highest profit margin =",margin.max()) # technology have highest profit margin
group1=clean_df.groupby("Category")["Sales"].sum()
print("category contributes most to total revenue =",group1.max()) #technology category contributes most to total revenue
'''plt.pie(clean_df.groupby("Category")["Profit"].sum(),autopct="%1.2f%%",labels=clean_df.groupby("Category")["Profit"].index)
plt.title("P̲i̲e̲ ̲ch̲a̲r̲t̲ ̲of̲ ̲pr̲o̲f̲i̲t̲ ̲c̲a̲t̲e̲go̲r̲y w̲i̲s̲e̲",color="blue")
plt.savefig("visualization/pie chart of profit category wise.png")
plt.show()'''
print(clean_df.groupby("Sub-Category")["Sales"].max().idxmax()) #max sales in sub category is machines
print(clean_df.groupby("Sub-Category")["Profit"].max().idxmax()) #max profit in sub category is copiers
print(clean_df.groupby("Sub-Category")["Profit"].min().idxmin()) #min profit in sub category is machines
group2=clean_df.groupby("Sub-Category")[["Sales","Profit"]].sum()
margin=(group2["Profit"]/group2["Sales"])*100
print("worst profit margin =",margin.idxmin()) # Tabels have worst profit margin
print(clean_df.groupby("Sub-Category")[["Sales","Profit"]].max().sort_values(by="Sales")) #hence,high-sales sub-categories are not necessarily highly profitable 
# Copiers sub-categories should the business prioritize, because they generate highest profit

print("Region that generates the highest Sales =",clean_df.groupby("Region")["Sales"].max().idxmax()) #Region that generates the highest Sales is South
print("Region that generates the highest profit =",clean_df.groupby("Region")["Profit"].max().idxmax()) #Region that generates the highest profit is central
print("Region that generates the lowest profit =",clean_df.groupby("Region")["Profit"].min().idxmin()) #Region that generates the lowest profit is east
group3=clean_df.groupby("Region")[["Profit","Sales"]].sum()
margin=(group3["Profit"]/group3["Sales"])*100
print("highest profit margin =",margin.idxmax()) # west region have highest profit margin
group4=clean_df.groupby("Region")["Sales"].sum()
'''plt.pie(group4,labels=group4.index,autopct="%1.2f%%") 
plt.show()'''
group5=clean_df.groupby("Region")["Profit"].sum()
'''plt.pie(group5,labels=group5.index,autopct="%1.2f%%")                                                       
plt.show()'''
print(clean_df.groupby(["Region","Category"])["Sales"].sum()) #by looking at output-->in west-Furniture performs best and in north,south,east-technology performs best
print(clean_df.groupby(["Region","Category"])["Profit"].min()) #by looking at output-->in central-office supplies, east-technology, south-technology, west-technology performs worst
print(clean_df.groupby(["Region"])["Profit"].max()) #central region represent the greatest business opportunities,because of max profit

print(clean_df["City"].value_counts().sort_values(ascending=False).head()) #cities have the highest number of dataset records ---
#                                        New York City    915
#                                        Los Angeles      747
#                                        Philadelphia     536
#                                        San Francisco    509
#                                        Seattle          428
print(clean_df.groupby("City")["Sales"].sum().sort_values(ascending=False).head()) #cities generate the highest Sales--
#                                        New York City    256368.161
#                                        Los Angeles      175851.341
#                                        Seattle          119540.742
#                                        San Francisco    112627.692
#                                        Philadelphia     109061.461
print(clean_df.groupby("City")["Profit"].max().sort_values(ascending=False).head()) #cities generate the highest Profit--
#                                        Lafayette      8399.9760
#                                        Seattle        6719.9808
#                                        Newark         5039.9856
#                                        Detroit        4946.3700
#                                        Minneapolis    4630.4755
print(clean_df.groupby("City")["Profit"].max().sort_values().head()) #cities generate the greatest losses--
#                                        Champaign       -182.3520
#                                        Normal          -110.0232
#                                        Littleton        -98.8018
#                                        Ontario          -46.1370
#                                        Commerce City    -32.9292
group6=clean_df.groupby("City")[["Sales","Profit"]].sum()
margin=(group6["Profit"]/group6["Sales"])*100
print(margin.sort_values(ascending=False).head()) #cities have the highest profit margins --
#                                        Atlantic City    50.000000
#                                        Grand Island     50.000000
#                                        New Brunswick    48.454299
#                                        Summerville      48.388755
#                                        Holland          48.352532
city_totals = clean_df.groupby(["City","Region"])[["Sales", "Profit"]].sum().sort_values(by="Sales",ascending=False)
negative_profit_cities = city_totals[city_totals["Profit"] < 0].head()
print(negative_profit_cities) #cities with high Sales but negative Profit--
#                                                                    Sales      Profit
#                                        City         Region                          
#                                        Philadelphia East     109061.4610 -13843.2106
#                                        Houston      Central   64504.7604 -10153.5485
#                                        Chicago      Central   48539.5410  -6654.5688
#                                        Jacksonville South     44713.1830  -2323.8350
#                                        San Antonio  Central   21843.5280  -7299.0502

print(clean_df.groupby("Segment")["Sales"].sum().sort_values(ascending=False).idxmax()) #segment that contributes the highest Sales-- Consumer       1.161011e+06
print(clean_df.groupby("Segment")["Profit"].sum().sort_values(ascending=False).idxmax()) #segment generates the highest total Profit-- Consumer       134084.1119
group7=clean_df.groupby("Segment")[["Sales","Profit"]].sum()
margin=(group7["Profit"]/group7["Sales"])*100
print(margin.idxmax()) #segment has the highest profit margin-- Home Office    14.042241
print(clean_df.groupby("Segment")["Quantity"].sum().sort_values(ascending=False).idxmax()) #segment contributes the most to total Quantity sold-- Consumer       19518
print(clean_df.groupby("Segment")["Profit"].min().idxmin()) #segment generates the greatest losses-- Consumer      -6599.9780
print(clean_df.groupby("Segment")["Category"].value_counts()) #product categories perform best in each segment-- Consumer     Office Supplies    3127,Corporate    Office Supplies    1820,Home Office  Office Supplies    1077

print(clean_df["Ship Mode"].value_counts().idxmax()) #shipping mode is used most frequently-- Standard Class
total_sales_and_profit=clean_df.groupby("Ship Mode")[["Sales","Profit"]].sum()
print(total_sales_and_profit["Sales"].idxmax())
print(total_sales_and_profit["Profit"].idxmax()) #mode generates the highest total Sales and Profit-- Standard Class
margin=(total_sales_and_profit["Profit"]/total_sales_and_profit["Sales"])*100
print(margin.idxmax()) #mode has the highest profit margin-- First Class
print(clean_df.groupby("Ship Mode")["Profit"].min().idxmin()) #mode has the most loss-making orders-- Standard Class

