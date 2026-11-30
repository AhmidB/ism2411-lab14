# Self-Assessment
# 1. Filling missing values is the hardest decision for me I would want to know why the values are missing before deciding what to replace them with.
# 2. Yes, my comments explain why I made each cleaning decision so another person can understand my code.
# 3. I did not expect to find a quantity of 9999 ornegative revenue. The large quantity is an error, but negative revenue can represent customer returns.


# Exercise 1
import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

# Unit Price should be a float.
# Order Date should be datetime.
# About 7% of Customer IDs are missing.


# Exercise 2
df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())


# Exercise 3
print(df.shape)

# Drop rows that cannot be identified or dated.
df = df.dropna(subset=["order_id", "order_date"])

# Fill missing quantities to avoid losing sales.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# Keep missing customer IDs because the sales still happened.
print(df.shape)
print(df.isnull().sum())


# Exercise 4
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print("Bad dates:", df["order_date"].isnull().sum())

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)
df["unit_price"] = df["unit_price"].astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)


# Exercise 5
print("Duplicate rows:", df.duplicated().sum())

# Remove duplicates so the same sale is not counted twice.
df = df.drop_duplicates()

print(df.shape)


# Exercise 6
print(df.describe())

# Negative revenue comes from returns.
# A quantity of 9999 is a typing error.
# Remove the error but keep the returns.

df = df[df["quantity_sold"] != 9999]

print(df.describe())

# Exercise 7
df.to_csv("data/clean_sales.csv", index=False)

df = pd.read_csv("data/clean_sales.csv")
df.info()

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
df.info()

print(df.shape)