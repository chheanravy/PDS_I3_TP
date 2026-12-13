# TP03 - Programming for Data Science - Group 1
# Members: [Add and verify all group member names]

from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent

# Problem 1: School Shop Prices

# Step 1: Read the CSV as a Series indexed by product.
prices = pd.read_csv(DATA / "prices.csv", index_col="product")["price"]
print(prices)

# Step 2: Select the pen by label and count the products.
print("Price of a pen:", prices["pen"])
print("Number of products:", len(prices))

# Step 3: Find the most expensive and cheapest products.
print("Most expensive:", prices.idxmax(), prices.max())
print("Cheapest      :", prices.idxmin(), prices.min())

# Step 4: Calculate the mean and filter prices strictly above it.
mean = prices.mean()
print("Mean price:", round(mean, 2))
print("Above the mean:", prices[prices > mean].index.tolist())

# Step 5: Convert the pen price to riel using the exercise rate and discount all products by 10%.
print("Pen in riel:", prices["pen"] * 4100)
print("After 10% off:", (prices * 0.9).round(2).tolist())

# Discussion
# 1. What changes if ["price"] is removed?
# A DataFrame is two-dimensional, even with one column; selecting a single column by name produces a one-dimensional Series.
# 2. How does prices * 0.9 work without a for loop?
# The scalar is broadcast to every element of the Series using vectorised arithmetic.
# 3. Why do prices["pen"] and prices.iloc[1] agree?
# The first uses the product label and the second uses zero-based position. Pen is the second product in this file; reordering can change the positional result.

# Problem 2: A Week at the Café

# Step 1: Read the cups Series with day labels and preview three days.
sales = pd.read_csv(DATA / "cafe_sales.csv", index_col="day")["cups"]
print(sales.head(3))

# Step 2: Compute total, mean and median cups sold.
print("Total :", sales.sum())
print("Mean :", round(sales.mean(), 1))
print("Median:", sales.median())

# Step 3: Find busy days and count quiet days.
busy = sales[sales >= 150]
print("Busy days :", busy.index.tolist())
print("Quiet days:", (sales < 100).sum())

# Step 4: Sort descending and select the three best days.
top3 = sales.sort_values(ascending=False).head(3)
print("Top 3:", top3.to_dict())

# Step 5: Compute the weekend share of the weekly total.
weekend = sales[["Sat", "Sun"]].sum()
print("Weekend share:", round(weekend / sales.sum() * 100, 1), "%")

# Discussion
# 1. What happens without index_col="day"?
# The default index is 0 to 6; it is less informative because the day names are not the labels of the cups Series.
# 2. Why does (sales < 100).sum() count days?
# The comparison produces a Boolean Series; True counts as 1 and False as 0, giving two quiet days.
# 3. How do head(3) and sorting before head(3) differ?
# The first returns the first three original rows (Mon, Tue, Wed); the second returns the highest three values (Sat, Sun, Fri).
