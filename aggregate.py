import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)
print("Exercise 1:")
print(region_revenue)
plt.figure(figsize=(8, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()
top_region = region_revenue.iloc[0]
print(f"The {top_region['region']} region generated the most revenue at ${top_region['revenue']:,.2f}.")
# The South region generated the highest total revenue at $577,070.57.
df["month"] = df["order_date"].dt.month
monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()
print("\nExercise 2:")
print(monthly_revenue)
plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue["month"], monthly_revenue["revenue"],
         marker="o", color="steelblue")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()
peak_month = monthly_revenue.loc[monthly_revenue["revenue"].idxmax()]
average_revenue = monthly_revenue["revenue"].mean()
percent_above = (
    (peak_month["revenue"] - average_revenue) / average_revenue
) * 100
print(f"Peak month: {int(peak_month['month'])}")
print(f"Peak revenue: ${peak_month['revenue']:,.2f}")
print(f"Average monthly revenue: ${average_revenue:,.2f}")
print(f"Percentage above average: {percent_above:.2f}%")
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="revenue", bins=20,
             color="steelblue", kde=True)
# Exercise 5: Seaborn adds a density curve using kde=True making the shape of the
#distribution easier to identify.
plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()
mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print("\nExercise 3:")
print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")
print(f"Skewness: {df['revenue'].skew():.2f}")
# The distribution is right-skewed, with a mean of $388.70 and a median of $143.00
# The median better represents a  typical order because large orders pull the mean
#upward
category_revenue = df.groupby("product_category")["revenue"].mean().reset_index()
category_revenue = category_revenue.sort_values("revenue")
print("\nExercise 4:")
print(category_revenue)
#a horizontal bar chart makes it easier to compare average order values across
#categories and read category names.
plt.figure(figsize=(10, 6))
plt.barh(category_revenue["product_category"],
         category_revenue["revenue"], color="teal")
plt.title("Average Order Value by Product Category")
plt.xlabel("Average Order Value ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()
region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)
print("\nExercise 6:")
print(region_summary)
most_orders = region_summary.loc[
    region_summary["order_count"].idxmax()
]
highest_aov = region_summary.loc[
    region_summary["average_order_value"].idxmax()
]
print(f"Most orders: {most_orders['region']}")
print(f"Order count: {most_orders['order_count']}")
print(f"Highest average order value: {highest_aov['region']}")
print(f"Average order value: ${highest_aov['average_order_value']:,.2f}")
# The South region had the most orders at 1,465.
# The North region had the highest average order value at $423.57.
#self assessment
#1. each chart has labeled axes and a title that helps communicate its findings.
#bar charts makes things easy to read and the line chart shows change over time
#historgam shows distirbution over dollar values
#2. south region generated $577,070.57 in revenue which was approximately 28.92%
#above the average regional revenue. December generated $195,214.59 in revenue, which was
#was 30.3% above averaeg monthly revenue. The mean order value was $388.70 about
#T171.82% higher than the median of $143.00. This indicates that large orders pull the
#average upward.
#3. a hcallenging part of this lap was deciding which chart to use for each business
#question
