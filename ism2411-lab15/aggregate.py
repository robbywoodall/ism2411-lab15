import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
cat_revenue = (df.groupby("region")["revenue"]
                 .sum()
                 .sort_values(ascending=False)
                 .reset_index())
print(cat_revenue)
plt.figure(figsize=(10, 5))
plt.bar(cat_revenue["region"], cat_revenue["revenue"], color="#fbbf24")
plt.title("Total Revenue by Region", fontsize=14, fontweight="bold")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()
# The South region generated the highest total revenue at $605,454.95.