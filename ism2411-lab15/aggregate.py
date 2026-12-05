# --- Reflection 1 ---
# I think that overall, most people would be able to discern what each graph was trying to represent.
# A few improvements could be adding additional information above bars on bar charts such as dollar amounts.
# --- Reflection 2 ---
# Q1: The South region generated $605,454.95 in total revenue, which was 28.61% above the average 
# regional revenue of $470,758.98, making it the highest-performing region.
# Q2: December generated the highest monthly revenue at $199,684.11, which was 26.48% above the 
# average monthly revenue of $157,883.43.
# Q3: The mean order value of $409.32 was 182.31% higher than the median order value of $144.99,
# indicating a right-skewed distribution and making the median a better representation of a typical 
# order.
# --- Reflection 3 ---
# The most difficult part of this lab was determining how to translate the data and charts into 
# meaningful business findings. Creating the charts became easier as I worked through the assignment,
# but choosing the appropriate chart type, formatting the labels, and calculating percentages for 
# meaningful comparisons required more thought.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
cat_revenue = (df.groupby("region")["revenue"]
                .sum()
                .sort_values(ascending=False)
                .reset_index())
# --- Q1 - Total Revenue by Region ---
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

# --- Q2 - Monthly Revenue Trend ---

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

# --- Q3 - Order Size Distribution ---

plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="revenue", bins=20, color="#34d399", edgecolor="black", alpha=0.8, kde=True)
# Replace histogram with a Seaborn histogram. The Seaborn histogram adds a smooth density curve
# which makes it easier to see the right skew of the revenue data.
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

# --- Q4 - Total Revenue by Product ---

# Which product category generates the most revenue and where should management focus it's marketing efforts?
# This bar chart is easy to read and easily pinpoints the product category with the highest revenue.
product_revenue = (df.groupby("product_category")["revenue"]
                   .sum()
                   .sort_values(ascending=False)
                   .reset_index())

print(product_revenue)

plt.figure(figsize=(10, 5))
plt.bar(product_revenue["product_category"],
         product_revenue["revenue"], color="#8b5cf6")
plt.title("Total Revenue by Product Category",
          fontsize=14, fontweight="bold")
plt.xlabel("Product Category")
plt.ylabel("Revenue $")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print(region_summary)

most_orders = region_summary.loc[region_summary["order_count"].idxmax()]
highest_average = region_summary.loc[region_summary["average_order_value"].idxmax()]

print("Most orders:", most_orders["region"], most_orders["order_count"])
print("Highest average order value:", highest_average["region"],
      f"${highest_average['average_order_value']:,.2f}")
# The South region had the most orders with 1465. The North region had the highest average order value
# with $454.00. If the South region (or any region) had that kind of average, it could increase the 
# companies overall sales.

