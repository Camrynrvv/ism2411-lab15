import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load data
df = pd.read_csv("data/clean_sales.csv")

# Convert date column
df["order_date"] = pd.to_datetime(df["order_date"])

# Create revenue if needed
if "revenue" not in df.columns:
    df["revenue"] = df["unit_price"] * df["quantity_sold"]

# Create month column
df["month"] = df["order_date"].dt.month

# Make sure charts folder exists
os.makedirs("charts", exist_ok=True)

# Q1 Revenue by Region
# Business Question:
# Which region generates the most revenue?


region_rev = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

plt.figure(figsize=(8,5))
# Seaborn automatically applies cleaner styling
# and requires less formatting code than matplotlib.
sns.barplot(
    data=region_rev,
    x="region",
    y="revenue")
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top_region = region_rev.iloc[0]
print(
    f"Top region: {top_region['region']} generated "
    f"${top_region['revenue']:,.2f} in revenue."
)

# ==================================================
# Q2 Monthly Revenue Trend
# Business Question:
# How does revenue change throughout the year?
# ==================================================

monthly_rev = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
)

plt.figure(figsize=(8, 5))
plt.plot(
    monthly_rev.index,
    monthly_rev.values,
    marker="o",
    linewidth=2
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(True)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_month = monthly_rev.idxmax()
peak_revenue = monthly_rev.max()
avg_revenue = monthly_rev.mean()
percent_above = ((peak_revenue - avg_revenue) / avg_revenue) * 100

print(
    f"Peak month: {peak_month} with "
    f"${peak_revenue:,.2f} revenue, "
    f"{percent_above:.1f}% above average."
)

# ==================================================
# Q3 Order Size Distribution
# Business Question:
# What is the distribution of order revenue?
# ==================================================

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="skyblue", edgecolor="black")
plt.title("Order Revenue Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")

if mean_order > median_order:
    print(
        "The distribution is right-skewed, meaning a few large orders "
        "increase the average. Business analysts may prefer the median "
        "because it is less affected by extreme values."
    )
elif mean_order < median_order:
    print(
        "The distribution is left-skewed, meaning unusually small orders")

    # ==================================================
# Q4 Custom Chart
# Business Question:
# Which product category generates the most revenue?
#
# A bar chart is appropriate because we are comparing
# revenue across discrete categories.
# ==================================================

category_rev = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))
plt.bar(
    category_rev.index,
    category_rev.values,
    color="green"
)
plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

# ==================================================
# Q6 Multiple Aggregations
# ==================================================

agg_df = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("revenue", "count")
    )
)

print("\nRegion Aggregations")
print(agg_df)

agg_df["average_order_value"] = (
    agg_df["total_revenue"] /
    agg_df["order_count"]
)

print("\nHighest order count region:")
print(agg_df["order_count"].idxmax())

print("\nHighest average order value region:")
print(agg_df["average_order_value"].idxmax())