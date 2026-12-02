# ============================================================
# PYTHON DATA TYPES FOR DATA ANALYTICS
# TOPICS: STRING AND INTEGER
# ============================================================


# ============================================================
# 1. STRING
# ============================================================

# String means text data.
# In Python, strings are written inside:
# "double quotes"
# 'single quotes'

# Strings are commonly used in Data Analytics for:
# - Customer names
# - Product names
# - City / State / Country
# - Categories
# - Order status
# - Department names
# - Customer IDs
# - Product IDs


# ------------------------------------------------------------
# Example 1: Basic String
# ------------------------------------------------------------

customer_name = "Gagan"
city = "Hyderabad"
product = "Laptop"

print(customer_name)
print(city)
print(product)

print(type(customer_name))
# Output: <class 'str'>


# ------------------------------------------------------------
# Example 2: Product Information
# ------------------------------------------------------------

# Product names and categories are normally stored as strings.

product_name = "iPhone"
category = "Electronics"
brand = "Apple"

print(product_name)
print(category)
print(brand)


# ------------------------------------------------------------
# Example 3: Customer Information
# ------------------------------------------------------------

customer_name = "Ravi"
customer_city = "Hyderabad"
customer_type = "Premium"

print(customer_name)
print(customer_city)
print(customer_type)


# ------------------------------------------------------------
# Example 4: Order Status
# ------------------------------------------------------------

# Status columns are very common in datasets.

order_status = "Delivered"

print(order_status)

# Other possible values could be:
# "Pending"
# "Shipped"
# "Cancelled"
# "Returned"


# ------------------------------------------------------------
# Example 5: IDs can also be Strings
# ------------------------------------------------------------

# Even though an ID may contain numbers,
# we normally don't perform calculations on IDs.

customer_id = "CUST001"
order_id = "ORD1001"

print(customer_id)
print(order_id)


# ------------------------------------------------------------
# Example 6: Joining Strings
# ------------------------------------------------------------

first_name = "Gagan"
last_name = "Kumar"

full_name = first_name + " " + last_name

print(full_name)

# Output:
# Gagan Kumar


# ------------------------------------------------------------
# Example 7: String Methods
# ------------------------------------------------------------

city = "hyderabad"

print(city.upper())
# HYDERABAD

print(city.capitalize())
# Hyderabad


product = "LAPTOP"

print(product.lower())
# laptop


# ------------------------------------------------------------
# Example 8: Removing Extra Spaces
# ------------------------------------------------------------

# This is useful during data cleaning.

city = "   Hyderabad   "

clean_city = city.strip()

print(clean_city)
# Hyderabad


# ============================================================
# STRING IN DATA ANALYTICS
# ============================================================

# Strings are mainly used for:
#
# Grouping
# Filtering
# Categorizing
# Searching
# Cleaning text
# Creating labels


# Example:

city = "Hyderabad"

is_hyderabad = city == "Hyderabad"

print(is_hyderabad)
# True


# In Pandas, we may use:

# df[df["City"] == "Hyderabad"]

# This means:
# Show only records where City is Hyderabad.


# ============================================================
# 2. INTEGER
# ============================================================

# Integer means a whole number without a decimal point.

# Examples:
# 10
# 25
# 100
# 5000
# -20

# Integers are written as "int" in Python.


# Integers are commonly used in Data Analytics for:
# - Quantity
# - Number of orders
# - Number of customers
# - Age
# - Units sold
# - Stock quantity
# - Number of employees
# - Number of transactions


# ------------------------------------------------------------
# Example 1: Basic Integer
# ------------------------------------------------------------

age = 25
quantity = 5
orders = 100

print(age)
print(quantity)
print(orders)

print(type(age))
# Output: <class 'int'>


# ------------------------------------------------------------
# Example 2: Quantity Sold
# ------------------------------------------------------------

quantity_sold = 25

print(quantity_sold)

# Output:
# 25


# ------------------------------------------------------------
# Example 3: Total Units Sold
# ------------------------------------------------------------

monday_sales = 100
tuesday_sales = 150
wednesday_sales = 200

total_sales = monday_sales + tuesday_sales + wednesday_sales

print(total_sales)

# Output:
# 450


# ------------------------------------------------------------
# Example 4: Stock Calculation
# ------------------------------------------------------------

available_stock = 500
sold_quantity = 120

remaining_stock = available_stock - sold_quantity

print(remaining_stock)

# Output:
# 380


# ------------------------------------------------------------
# Example 5: Number of Customers
# ------------------------------------------------------------

new_customers = 120
existing_customers = 350

total_customers = new_customers + existing_customers

print(total_customers)

# Output:
# 470


# ------------------------------------------------------------
# Example 6: Comparing Integer Values
# ------------------------------------------------------------

sales = 750
target = 500

print(sales > target)

# Output:
# True


# ============================================================
# INTEGER OPERATIONS
# ============================================================

sales1 = 100
sales2 = 50

print(sales1 + sales2)    # Addition
# 150

print(sales1 - sales2)    # Subtraction
# 50

print(sales1 * sales2)    # Multiplication
# 5000

print(sales1 / sales2)    # Division
# 2.0


# ============================================================
# REAL DATA ANALYTICS EXAMPLE
# ============================================================

customer_name = "Kavya"          # String
city = "Hyderabad"               # String
product = "Laptop"               # String

quantity = 3                     # Integer
orders = 5                       # Integer
available_stock = 20             # Integer


# Calculate remaining stock

remaining_stock = available_stock - quantity


print("Customer:", customer_name)
print("City:", city)
print("Product:", product)
print("Quantity:", quantity)
print("Orders:", orders)
print("Remaining Stock:", remaining_stock)


# ============================================================
# QUICK SUMMARY
# ============================================================

# STRING
# ------------------------------------------------------------
# String = Text data
#
# Examples:
# "Gagan"
# "Hyderabad"
# "Laptop"
# "Delivered"
# "CUST001"
#
# Mainly used in Data Analytics for:
# Names
# Cities
# Categories
# Products
# Status
# IDs
# Labels
#
# Strings are useful for:
# Filtering
# Grouping
# Categorization
# Data cleaning


# INTEGER
# ------------------------------------------------------------
# Integer = Whole number without decimal
#
# Examples:
# 10
# 25
# 500
# 10000
#
# Mainly used in Data Analytics for:
# Quantity
# Count
# Age
# Orders
# Customers
# Stock
# Units sold
#
# Integers are useful for:
# Counting
# Addition
# Subtraction
# Comparison
# Aggregation


# ============================================================
# EASY WAY TO REMEMBER
# ============================================================

# STRING = WHAT / WHO / WHERE
#
# "Laptop"       -> What
# "Gagan"        -> Who
# "Hyderabad"    -> Where


# INTEGER = HOW MANY
#
# 5 Customers
# 10 Orders
# 50 Products
# 100 Units Sold