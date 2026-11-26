import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/orders_clean.csv", parse_dates=["order_date"])

print("Mean:", df["order_value"].mean())
print("Median:", df["order_value"].median())
print("Std:", df["order_value"].std())
sales_by_region = df.groupby("region")["order_value"].sum().sort_values(ascending=False)
print("\nSales by region:\n", sales_by_region)
print("\nCategory counts:\n", df["category"].value_counts())
print("\nRegion vs category:\n", pd.crosstab(df["region"], df["category"]))

plt.figure(figsize=(8, 5))
sns.histplot(df["order_value"], bins=20, kde=True , color = "Purple")
plt.title("Distribution of Order Values")
plt.xlabel("Order Value"); plt.ylabel("Number of Orders")
plt.tight_layout(); plt.savefig("output/histogram_order_value.png"); plt.close()

plt.figure(figsize=(8, 5))
sns.barplot(x=sales_by_region.index, y=sales_by_region.values , color = "Green")
plt.title("Total Sales by Region")
plt.xlabel("Region"); plt.ylabel("Total Sales")
plt.tight_layout(); plt.savefig("output/bar_sales_by_region.png"); plt.close()

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="delivery_days", y="order_value" , color = "pink") 
plt.title("Order Value vs Delivery Days")
plt.xlabel("Delivery Days"); plt.ylabel("Order Value")
plt.tight_layout(); plt.savefig("output/scatter_value_vs_delivery.png"); plt.close()
