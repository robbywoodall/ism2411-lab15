import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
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

df['month'] = df['order_date'].dt.month
monthly = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="#60a5fa", linewidth=2)
plt.title("Monthly Revenue Trend", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()

average_revenue = monthly["revenue"].mean()
peak_revenue = monthly["revenue"].max()
peak_month = monthly.loc[monthly["revenue"].idxmax(), "month"]

percent_above = ((peak_revenue - average_revenue) / average_revenue) * 100

print(monthly)
print(f"Average monthly revenue: ${average_revenue:,.2f}")
print(f"Peak month: {peak_month}")
print(f"Peak revenue: ${peak_revenue:,.2f}")
print(f"Percentage above average: {percent_above:.2f}%")

# December had the highest revenue at $199,684.11, which was 26.48% above the average monthly revenue.

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="#34d399", edgecolor="black", alpha=0.8)
plt.title("Order Size Distribution", fontsize=14, fontweight="bold")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")
# The distribution is right-skewed, so you should use the median to represent a typical order because
# unusually large orders pull the mean upward.