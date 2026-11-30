import os
import pandas as pd
import matplotlib.pyplot as plt
os.makedirs("outputs",exist_ok=True)
df=pd.read_csv("data/sales_data.csv")
df["Order_Date"]=pd.to_datetime(df["Order_Date"])
df=df.drop_duplicates().dropna(subset=["Order_ID","Order_Date","Sales","Profit"])
df["Month"]=df["Order_Date"].dt.to_period("M").astype(str)
print("Rows:",len(df)); print("Total sales:",round(df["Sales"].sum(),2)); print("Total profit:",round(df["Profit"].sum(),2)); print("Profit margin:",round(df["Profit"].sum()/df["Sales"].sum()*100,2),"%"); print("Avg sales per line:",round(df["Sales"].mean(),2))
monthly=df.groupby("Month",as_index=False)["Sales"].sum(); monthly.to_csv("outputs/monthly_sales.csv",index=False); monthly.plot(x="Month",y="Sales",kind="line",figsize=(12,5),title="Monthly Sales Trend"); plt.xticks(rotation=60); plt.tight_layout(); plt.savefig("outputs/monthly_sales.png"); plt.close()
category=df.groupby("Category",as_index=False).agg(Sales=("Sales","sum"),Profit=("Profit","sum")); category.to_csv("outputs/category_performance.csv",index=False); category.plot(x="Category",y="Sales",kind="bar",figsize=(8,5),title="Sales by Category"); plt.tight_layout(); plt.savefig("outputs/category_sales.png"); plt.close()
region=df.groupby("Region",as_index=False).agg(Sales=("Sales","sum"),Profit=("Profit","sum")); region.to_csv("outputs/regional_performance.csv",index=False); region.plot(x="Region",y=["Sales","Profit"],kind="bar",figsize=(8,5),title="Regional Sales and Profit"); plt.tight_layout(); plt.savefig("outputs/regional_performance.png"); plt.close()
top=df.groupby("Product",as_index=False).agg(Sales=("Sales","sum"),Profit=("Profit","sum")).sort_values("Sales",ascending=False); top.to_csv("outputs/top_products.csv",index=False)
print("\nTop products:\n",top.head(10)); print("\nCategory performance:\n",category.sort_values("Sales",ascending=False)); print("\nRegional performance:\n",region.sort_values("Profit",ascending=False))
