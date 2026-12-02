# ============================================================
# PYTHON DATA TYPES FOR DATA ANALYTICS
# TOPICS: FLOAT AND BOOLEAN
# ============================================================


# ============================================================
# 1. FLOAT
# ============================================================

# Float means a number that contains a decimal point.
# Floats are commonly used in Data Analytics for:
# - Price
# - Revenue
# - Average
# - Percentage
# - Ratings
# - Profit
# - Temperature
# - Growth rate


# Example 1: Basic Float

product_price = 499.50
rating = 4.7
temperature = 32.5

print(product_price)
print(type(product_price))     # <class 'float'>


# ------------------------------------------------------------
# Example 2: Sales Calculation
# ------------------------------------------------------------

# Product price can contain decimal values,
# so float is useful for price-related calculations.

product_price = 499.50
quantity = 5

total_sales = product_price * quantity

print(total_sales)
# Output: 2497.5


# ------------------------------------------------------------
# Example 3: Average Sales
# ------------------------------------------------------------

# Average values are commonly floats in Data Analytics.

total_sales = 12500
number_of_orders = 8

average_sales = total_sales / number_of_orders

print(average_sales)
# Output: 1562.5


# ------------------------------------------------------------
# Example 4: Percentage Calculation
# ------------------------------------------------------------

# Percentages are very common in analytics.
# Examples:
# Pass Percentage
# Conversion Rate
# Profit Percentage
# Growth Percentage

total_students = 50
passed_students = 42

pass_percentage = (passed_students / total_students) * 100

print(pass_percentage)
# Output: 84.0


# ------------------------------------------------------------
# Example 5: Profit Calculation
# ------------------------------------------------------------

revenue = 75000.50
expenses = 52000.25

profit = revenue - expenses

print(profit)
# Output: 23000.25


# ============================================================
# 2. BOOLEAN
# ============================================================

# Boolean has only two possible values:
# True
# False

# Boolean is written as "bool" in Python.

is_active = True
is_deleted = False

print(is_active)
print(type(is_active))         # <class 'bool'>


# ------------------------------------------------------------
# Example 1: Sales Target
# ------------------------------------------------------------

# Boolean values are very useful for checking conditions.

sales = 85000
target = 75000

target_achieved = sales >= target

print(target_achieved)
# Output: True


# ------------------------------------------------------------
# Example 2: Student Pass / Fail
# ------------------------------------------------------------

marks = 75

is_passed = marks >= 60

print(is_passed)
# Output: True


# ------------------------------------------------------------
# Example 3: High Sales Check
# ------------------------------------------------------------

sales = 45000

high_sales = sales > 50000

print(high_sales)
# Output: False


# ------------------------------------------------------------
# Example 4: Checking Category
# ------------------------------------------------------------

city = "Hyderabad"

is_hyderabad = city == "Hyderabad"

print(is_hyderabad)
# Output: True


# ------------------------------------------------------------
# Example 5: Checking Order Status
# ------------------------------------------------------------

order_status = "Delivered"

is_delivered = order_status == "Delivered"

print(is_delivered)
# Output: True


# ============================================================
# COMPARISON OPERATORS USED WITH BOOLEAN
# ============================================================

# >   Greater than
# <   Less than
# >=  Greater than or equal to
# <=  Less than or equal to
# ==  Equal to
# !=  Not equal to


sales = 60000

print(sales > 50000)      # True
print(sales < 50000)      # False
print(sales >= 60000)     # True
print(sales <= 40000)     # False
print(sales == 60000)     # True
print(sales != 60000)     # False


# ============================================================
# REAL DATA ANALYTICS EXAMPLE
# ============================================================

product = "Laptop"
price = 55000.50
quantity = 3
target = 150000

# Calculate total revenue
revenue = price * quantity

# Check whether target is achieved
target_achieved = revenue >= target

print("Product:", product)
print("Price:", price)
print("Quantity:", quantity)
print("Revenue:", revenue)
print("Target Achieved:", target_achieved)


# ============================================================
# QUICK SUMMARY
# ============================================================

# FLOAT
# -----
# Float = Decimal numbers
#
# Examples:
# 99.5
# 4500.75
# 4.7
#
# Mainly used in Data Analytics for:
# Price, Revenue, Average, Percentage,
# Rating, Profit and Growth Rate.


# BOOLEAN
# -------
# Boolean = True or False
#
# Mainly used in Data Analytics for:
# Conditions
# Filtering
# Validation
# Target checking
# Status checking
# Creating flags
#
# Example:
# Sales >= Target
# Marks >= 60
# City == "Hyderabad"