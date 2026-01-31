import pandas as pd

df = pd.read_csv("final_food_delivery_dataset.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

#---------------------------------------------------------
#---------------------------------------------------------
#Data Analysis

#Order trends Over time  
orders_over_time = df.groupby(
    df["order_date"].dt.to_period("M")
)["order_id"].count()

print("\nOrder trends over time:")
print(orders_over_time)


#User Behaviour Patterns
orders_per_user = df.groupby("user_id")["order_id"].count()
avg_order_value = df.groupby("user_id")["total_amount"].mean()
print("\nTop active users:")
print(orders_per_user.sort_values(ascending=False).head())
print("\nHigh value users:")
print(avg_order_value.sort_values(ascending=False).head())


#City-Wise and Cuisine-wise Performance
city_revenue = df.groupby("city")["total_amount"].sum()
cuisine_revenue = df.groupby("cuisine")["total_amount"].sum()
print("\nCity-wise revenue:")
print(city_revenue.sort_values(ascending=False))
print("\nCuisine-wise revenue:")
print(cuisine_revenue.sort_values(ascending=False))


#Membership Impact
membership_orders = df.groupby("membership")["order_id"].count()
membership_avg_spend = df.groupby("membership")["total_amount"].mean()
print("\nOrders by membership:")
print(membership_orders)
print("\nAverage spend by membership:")
print(membership_avg_spend)


#Revenue distribution
monthly_revenue = df.groupby(
    df["order_date"].dt.to_period("M")
)["total_amount"].sum()

print("\nMonthly revenue:")
print(monthly_revenue)

#---------------------------------------------------------
#---------------------------------------------------------
#MCQ's

### Q1: Which city has the highest total revenue (total_amount) from Gold members?
gold_city_revenue = (
    df[df["membership"] == "Gold"]
    .groupby("city")["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

print(gold_city_revenue)


### Q2: Which cuisine has the highest average order value across all orders?
avg_order_by_cuisine = (
    df.groupby("cuisine")["total_amount"]
    .mean()
    .sort_values(ascending=False)
)

print(avg_order_by_cuisine)


### Q3: How many distinct users placed orders worth more than ₹1000 in total (sum of all their orders)?
user_total_spend = df.groupby("user_id")["total_amount"].sum()

count_users = (user_total_spend > 1000).sum()
print("Users spending > 1000:", count_users)


### Q4: Which restaurant rating range generated the highest total revenue?
bins = [3.0, 3.5, 4.0, 4.5, 5.0]
labels = ["3.0–3.5", "3.6–4.0", "4.1–4.5", "4.6–5.0"]

df["rating_range"] = pd.cut(df["rating"], bins=bins, labels=labels, include_lowest=True)

rating_revenue = (
    df.groupby("rating_range")["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

print(rating_revenue)


### Q5: Among Gold members, which city has the highest average order value?
gold_city_avg = (
    df[df["membership"] == "Gold"]
    .groupby("city")["total_amount"]
    .mean()
    .sort_values(ascending=False)
)

print(gold_city_avg)


### Q6: Which cuisine has the lowest number of distinct restaurants but still contributes significant revenue?
restaurant_count = df.groupby("cuisine")["restaurant_id"].nunique()
revenue_by_cuisine = df.groupby("cuisine")["total_amount"].sum()

summary = pd.DataFrame({
    "restaurants": restaurant_count,
    "revenue": revenue_by_cuisine
}).sort_values("restaurants")

print(summary)


### Q7: What percentage of total orders were placed by Gold members? (Rounded to nearest integer)
total_orders = df["order_id"].nunique()
gold_orders = df[df["membership"] == "Gold"]["order_id"].nunique()

percentage = round((gold_orders / total_orders) * 100)
print("Gold order percentage:", percentage, "%")


### Q8 : Which restaurant has the highest average order value but less than 20 total orders?
restaurant_stats = (
    df.groupby("restaurant_name")
    .agg(
        avg_order_value=("total_amount", "mean"),
        order_count=("order_id", "count")
    )
)

filtered = restaurant_stats[restaurant_stats["order_count"] < 20] 
filtered_sorted=filtered.sort_values("avg_order_value", ascending=False)

top_restaurant=filtered_sorted.head(1).index[0]

print("Restaurant with highest average order value(less than 20 orders):",top_restaurant)


### Q9: Which combination contributes the highest revenue?
combo_revenue = (
    df.groupby(["membership", "cuisine"])["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

print(combo_revenue)


## Q10: During which quarter of the year is the total revenue highest?
df["quarter"] = df["order_date"].dt.to_period("Q")

quarter_revenue = (
    df.groupby("quarter")["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

print(quarter_revenue)


#---------------------------------------------------------
#---------------------------------------------------------
# Numerical Answers

## Q1: How many total orders were placed by users with Gold membership?
gold_orders_count = df[df["membership"] == "Gold"]["order_id"].count()
print("Total orders by Gold members:", gold_orders_count)

## Q2: What is the total revenue (rounded to nearest integer) generated from orders placed in Hyderabad city?
hyderabad_revenue = df[df["city"] == "Hyderabad"]["total_amount"].sum()
print("Total revenue from Hyderabad:", round(hyderabad_revenue))

## Q3: How many distinct users placed at least one order?
distinct_users = df["user_id"].nunique()
print("Distinct users with at least one order:", distinct_users)

## Q4: What is the average order value (rounded to 2 decimals) for Gold members?
gold_avg_order = df[df["membership"] == "Gold"]["total_amount"].mean()
print("Average order value for Gold members:", round(gold_avg_order, 2))

## Q5: How many orders were placed for restaurants with rating ≥ 4.5?
high_rating_orders = df[df["rating"] >= 4.5]["order_id"].count()
print("Orders for restaurants with rating ≥ 4.5:", high_rating_orders)


## Q6: How many orders were placed in the top revenue city among Gold members only?
# Step 1: Find top revenue city among Gold members
gold_city_revenue = df[df["membership"] == "Gold"].groupby("city")["total_amount"].sum()
top_gold_city = gold_city_revenue.idxmax()

# Step 2: Count orders in that city among Gold members
orders_in_top_gold_city = df[(df["membership"] == "Gold") & (df["city"] == top_gold_city)]["order_id"].count()

print("Orders in top revenue city among Gold members:", orders_in_top_gold_city)