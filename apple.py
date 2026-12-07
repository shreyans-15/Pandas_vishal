import pandas as pd
import numpy as np
import os
from sqlalchemy import create_engine, text, URL
 
df = pd.read_csv("customer_orders.csv", dtype=str)
 
# stored the original number of records for reconciliation.
original_count = len(df)
 
print("Original Data:")
print(df)
 
print("\nOriginal Record Count:", original_count)
 
# remove extra spaces from column names.
df.columns = df.columns.str.strip()
 
# remove double quotes from column names.
df.columns = df.columns.str.replace('"', '', regex=False)
 
# remove double quotes and extra spaces from string values.
for col in df.columns:

    df[col] = df[col].str.replace('"', '', regex=False).str.strip()

 
df.rename(columns={
    "Order_ID": "order_id",
    "Customer_ID": "customer_id",
    "Customer_Name": "customer_name",
    "Email": "email",
    "Order_Date": "order_date",
    "Product_Category": "product_category",
    "Quantity": "quantity",
    "Unit_Price": "unit_price",
    "State": "state"
}, inplace=True)
 

# coerce invalid > NaN
 
quantity_numeric = pd.to_numeric(
    df["quantity"], errors="coerce"
)
 
unit_price_numeric = pd.to_numeric(
    df["unit_price"], errors="coerce"
)

 
date_numeric = pd.to_datetime(
    df["order_date"], errors="coerce"
)
 
duplicate_orders = df["order_id"].duplicated(keep="first")
 
email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
 
invalid_emails = ~df["email"].str.match(
    email_pattern, na=False
)


invalid_dates = date_numeric.isna()
 
null_category = (
    df["product_category"].isna() |
    (df["product_category"] == "")
)
  
invalid_quantity = (
    quantity_numeric.isna() |
    (quantity_numeric <= 0) |
    (quantity_numeric % 1 != 0)
)

invalid_price = (
    unit_price_numeric.isna() |
    (unit_price_numeric <= 0)
)
 

missing_state = (
    df["state"].isna() |
    (df["state"] == "")
)

long_customer_name = df["customer_name"].str.len() > 30
 
 
validation = pd.DataFrame({
 
    "Duplicate Order ID": duplicate_orders,
    "Invalid Email": invalid_emails,
    "Invalid Date": invalid_dates,
    "Null Product Category": null_category,
    "Invalid Quantity": invalid_quantity,
    "Invalid Unit Price": invalid_price,
    "Missing State": missing_state,
    "Name Length Greater Than 30": long_customer_name
 
})
 
 
# identify records that failed at least one validation.
reject_mask = validation.any(axis=1)
 
 
# Extract rejected records before removing them.
rejected = df.loc[reject_mask].copy()
 
 
# Store all rejection reasons for each rejected record.
rejected["rejection_reason"] = validation.loc[
    reject_mask
].apply(
    lambda row: ", ".join(row.index[row].tolist()),
    axis=1
)
 
print("\n========== REJECTED RECORDS ==========")
print(rejected.to_string(index=False))
 
 
# rejected records in a separate CSV file
rejected.to_csv(
    "customer_orders_rejects.csv",
    index=False
)
 
clean_df = df.loc[~reject_mask].copy()
 
 
clean_df.drop_duplicates(
    subset=["order_id"],
    keep="first",
    inplace=True
)
 

clean_df["quantity"] = pd.to_numeric(
    clean_df["quantity"]
)
 
clean_df["unit_price"] = pd.to_numeric(
    clean_df["unit_price"]
)
 
clean_df["order_date"] = pd.to_datetime(
    clean_df["order_date"]
)

 
clean_df["quantity"] = clean_df["quantity"].astype(int)
 
clean_df["email"] = clean_df["email"].str.lower()
 
 
clean_df["customer_name"] = clean_df[
    "customer_name"
].str.title()
 
clean_df["product_category"] = clean_df[
    "product_category"
].str.title()
 
 
clean_df["state"] = clean_df["state"].str.title()
 
 
clean_df["order_amount"] = (
    clean_df["quantity"] *
    clean_df["unit_price"]
)
 
def customer_segment(amount):
 
    if amount >= 50000:
        return "Premium"
 
    elif amount >= 20000:
        return "Gold"
    
    elif amount >= 5000:
        return "Silver"
 
    else:
        return "Standard"
 

clean_df["customer_segment"] = clean_df[
    "order_amount"
].apply(customer_segment)
 
clean_df["unit_price"] = clean_df["unit_price"].round(2)
 
clean_df["order_amount"] = clean_df["order_amount"].round(2)
 
 
clean_df = clean_df[[
    "order_id",
    "customer_id",
    "customer_name",
    "email",
    "order_date",
    "product_category",
    "quantity",
    "unit_price",
    "order_amount",
    "customer_segment",
    "state"
]]
 
 
 
print("\n========== FINAL CLEANED DATA ==========")
print(clean_df.to_string(index=False))
 
 
clean_df.to_csv(
    "customer_orders_cleaned.csv",
    index=False
)
 
 
DB_USER = os.getenv("DB_USER", "root")
 
DB_PASSWORD = os.getenv("DB_PASSWORD", "root")
 
DB_HOST = os.getenv("DB_HOST", "localhost")
 
DB_PORT = int(os.getenv("DB_PORT", "3306"))
 
DB_NAME = "ecommerce"
 
 
server_url = URL.create(
    "mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT
)
 
server_engine = create_engine(server_url)
 
 
# Create the database if it does not already exist.
with server_engine.connect() as conn:
 
    conn.execute(
        text(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
    )
 
 
# Connect to the ecommerce database.
 
database_url = URL.create(
    "mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)
 
engine = create_engine(
    database_url,
    pool_pre_ping=True
)
 
 
# STEP 11: CREATE MYSQL TABLE
 
create_table_query = """
 
CREATE TABLE IF NOT EXISTS customer_orders (
 
    order_id VARCHAR(15) PRIMARY KEY,
 
    customer_id VARCHAR(15) NOT NULL,
 
    customer_name VARCHAR(30) NOT NULL,
 
    email VARCHAR(100) NOT NULL,
 
    order_date DATE NOT NULL,
 
    product_category VARCHAR(30) NOT NULL,
 
    quantity INT,
 
    unit_price DECIMAL(10,2),
 
    order_amount DECIMAL(12,2),
 
    customer_segment VARCHAR(20),
 
    state VARCHAR(50)
 
);
 
"""
 
 
# Execute the table creation query.
 
with engine.begin() as conn:
 
    conn.execute(text(create_table_query))

 
 
load_df = clean_df.copy()
 
load_df["order_date"] = load_df[
    "order_date"
].dt.date
 

load_df.to_sql(
    name="customer_orders",
    con=engine,
    if_exists="append",
    index=False
)
 
 
print("\nData successfully loaded into MySQL!")
 
rejected_count = len(rejected) 
cleaned_count = len(clean_df)
 
duplicate_count = duplicate_orders.sum()
 
with engine.connect() as conn:
 
    loaded_count = conn.execute(
        text("SELECT COUNT(*) FROM customer_orders")
    ).scalar()
 
 
print("\n========== RECONCILIATION REPORT ==========")
print("Original Records:", original_count)
print("Rejected Records:", rejected_count)
print("Duplicate Records:", duplicate_count)
print("Cleaned Records:", cleaned_count)
print("Records Loaded into SQL:", loaded_count)


print("\n========== COUNT DIFFERENCE ==========")
print(
    "Original - Loaded =",
    original_count - loaded_count
)
 
print(
    "Rejected Records =",
    rejected_count
)

 
# QUERY 1: TOP 5 ORDERS BY AMOUNT
 
query1 = """
 
SELECT
    order_id,
    customer_name,
    order_amount
 
FROM customer_orders
 
ORDER BY order_amount DESC
 
LIMIT 5;
 
"""
 
 
# QUERY 2: REVENUE BY CATEGORY
 
query2 = """
 
SELECT
    product_category,
    SUM(order_amount) AS total_revenue
 
FROM customer_orders
 
GROUP BY product_category
 
ORDER BY total_revenue DESC;
 
"""
 
 
# QUERY 3: NUMBER OF ORDERS BY STATE
 
query3 = """
 
SELECT
    state,
    COUNT(*) AS total_orders
 
FROM customer_orders
 
GROUP BY state
 
ORDER BY total_orders DESC;
 
"""
 
 
# QUERY 4: AVERAGE ORDER VALUE BY CUSTOMER SEGMENT
 
query4 = """
 
SELECT
    customer_segment,
    AVG(order_amount) AS average_order_value
 
FROM customer_orders
 
GROUP BY customer_segment
 
ORDER BY average_order_value DESC;
 
"""
 
with engine.connect() as conn:
 
    print("\n========== Top 5 Orders ==========")
    print(pd.read_sql_query(text(query1), conn))
    print("\n========== Revenue by category ==========")
    print(pd.read_sql_query(text(query2), conn))
    print("\n========== Orders by state ==========")
    print(pd.read_sql_query(text(query3), conn))
    print("\n========== Average order value by segment ==========")
    print(pd.read_sql_query(text(query4), conn))
 
 
engine.dispose()
server_engine.dispose()
 
print("\nETL PIPELINE COMPLETED SUCCESSFULLY!")
 