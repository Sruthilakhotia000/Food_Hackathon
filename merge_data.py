import pandas as pd
import sqlite3

# Load orders
orders = pd.read_csv("orders.csv")

# Load users
users = pd.read_json("users.json")

# Load restaurants from SQL
conn = sqlite3.connect("restaurants.db")
with open("restaurants.sql", "r") as f:
    conn.executescript(f.read())

restaurants = pd.read_sql("SELECT * FROM restaurants", conn)

# Drop unreliable restaurant name from orders
orders = orders.drop(columns=["restaurant_name"])

# Merge datasets
final_df = orders.merge(users, on="user_id", how="left") \
                 .merge(restaurants, on="restaurant_id", how="left")

# Export final dataset
final_df.to_csv("final_food_delivery_dataset.csv", index=False)

print("✅ Final dataset created successfully!")