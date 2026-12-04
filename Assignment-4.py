orders = [
    {
        "id": 101,
        "customer": "Ahmed",
        "city": "Alexandria",
        "items": [
            {"name": "Keyboard", "quantity": 1, "price": 700},
            {"name": "Mouse", "quantity": 2, "price": 250}
        ]
    },
    {
        "id": 102,
        "customer": "Sara",
        "city": "Cairo",
        "items": [
            {"name": "Headphones", "quantity": 1, "price": 900}
        ]
    },
    {
        "id": 103,
        "customer": "Ahmed",
        "city": "Alexandria",
        "items": [
            {"name": "USB Cable", "quantity": 3, "price": 100}
        ]
    },
    {
        "id": 104,
        "customer": "Omar",
        "city": "Giza",
        "items": [
            {"name": "Mouse", "quantity": 1, "price": 250},
            {"name": "Monitor", "quantity": 1, "price": 3500}
        ]
    },
    {
        "id": 105,
        "customer": "Mona",
        "city": "Cairo",
        "items": [
            {"name": "Keyboard", "quantity": 1, "price": 700},
            {"name": "USB Cable", "quantity": 2, "price": 100}
        ]
    }
]

# Task 1 — Unique Data (Sets)
unique_customers = {order["customer"] for order in orders}
unique_cities = {order["city"] for order in orders}
unique_products = {item["name"] for order in orders for item in order["items"]}

print("Unique Customers:", ", ".join(unique_customers))
print("Unique Cities:", ", ".join(unique_cities))
print("Unique Products:", ", ".join(unique_products))
print("Number of Customers:", len(unique_customers))
print("Number of Cities:", len(unique_cities))
print("Number of Products:", len(unique_products))

# Task 2 — Order Summary (Tuples & Unpacking)
order_summaries = [
    (order["id"], order["customer"], order["city"])
    for order in orders
]

for order_id, customer, city in order_summaries:
    print(f"{order_id} - {customer} - {city}")

# Task 3 — Calculate Order Prices (Nested Dictionaries)
order_prices = {
    order["id"]: sum(item["quantity"] * item["price"] for item in order["items"])
    for order in orders
}
total_revenue = sum(order_prices.values())

print("Order Prices:")
print(order_prices)
print(f"Total Revenue: {total_revenue} EGP")

# Task 4 — Customer Spending (Dictionaries)
customer_spending = {}
for order in orders:
    customer = order["customer"]
    customer_spending[customer] = customer_spending.get(customer, 0) + order_prices[order["id"]]

for customer, spending in customer_spending.items():
    print(f"{customer}: {spending} EGP")

# Task 5 — Filter Data
expensive_orders = [
    order["id"] for order in orders if order_prices[order["id"]] > 1000
]
cairo_orders = [
    order["id"] for order in orders if order["city"] == "Cairo"
]
high_spending_customers = {
    customer: spending
    for customer, spending in customer_spending.items()
    if spending > 1000
}

print("Expensive Orders:", expensive_orders)
print("Cairo Orders:")
print(cairo_orders)
print("High Spending Customers:")
print(high_spending_customers)

# Task 6 — Customer Ranking (Sorting)
sorted_customers = sorted(
    customer_spending.items(),
    key=lambda x: x[1],
    reverse=True
)

print("========== CUSTOMER RANKING ==========")
print("Rank Customer Total Spending")
print("--------------------------------------")
for rank, (customer, spending) in enumerate(sorted_customers, start=1):
    print(f"{rank} {customer} {spending} EGP")