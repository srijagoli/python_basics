# ============================================================
# PYTHON DATA TYPES FOR DATA ANALYTICS
# TOPICS: LIST AND TUPLE
# ============================================================


# ============================================================
# 1. LIST
# ============================================================

# A List is used to store multiple values in one variable.
#
# Lists are:
# - Ordered
# - Changeable (Mutable)
# - Allow duplicate values
# - Written using square brackets [ ]


# ------------------------------------------------------------
# Example 1: Basic List
# ------------------------------------------------------------

sales = [1000, 1500, 2000, 1800, 2500]

print(sales)
print(type(sales))

# Output:
# [1000, 1500, 2000, 1800, 2500]
# <class 'list'>


# ------------------------------------------------------------
# Example 2: String Values in a List
# ------------------------------------------------------------

cities = ["Hyderabad", "Chennai", "Bangalore", "Mumbai"]

print(cities)


# ------------------------------------------------------------
# Example 3: Accessing List Values
# ------------------------------------------------------------

sales = [1000, 1500, 2000, 1800, 2500]

print(sales[0])
# 1000

print(sales[1])
# 1500

print(sales[-4])
# 1500


# Index positions:
#
# Value:     1000   1500   2000   1800   2500
# Index:       0      1      2      3      4
# Negative:   -5     -4     -3     -2     -1


# ------------------------------------------------------------
# Example 4: List Slicing
# ------------------------------------------------------------

sales = [1000, 1500, 2000, 1800, 2500]

print(sales[1:4])

# Output:
# [1500, 2000, 1800]


# First 3 values

print(sales[:3])

# [1000, 1500, 2000]


# Last 2 values

print(sales[-2:])

# [1800, 2500]


# ------------------------------------------------------------
# Example 5: Adding Data
# ------------------------------------------------------------

sales = [1000, 1500, 2000]

sales.append(2500)

print(sales)

# [1000, 1500, 2000, 2500]


# ------------------------------------------------------------
# Example 6: Removing Data
# ------------------------------------------------------------

sales = [1000, 1500, 2000, 2500]

sales.remove(1500)

print(sales)

# [1000, 2000, 2500]


# ------------------------------------------------------------
# Example 7: Updating Data
# ------------------------------------------------------------

sales = [1000, 1500, 2000]

sales[1] = 1800

print(sales)

# [1000, 1800, 2000]


# This proves that Lists are CHANGEABLE.


# ------------------------------------------------------------
# Example 8: Number of Values
# ------------------------------------------------------------

sales = [1000, 1500, 2000, 2500]

print(len(sales))

# 4


# ------------------------------------------------------------
# Example 9: Useful Analytics Functions
# ------------------------------------------------------------

sales = [1200, 1500, 1100, 2200, 1800]

print(sum(sales))
# Total Sales = 7800

print(max(sales))
# Highest Sale = 2200

print(min(sales))
# Lowest Sale = 1100

print(len(sales))
# Number of records = 5


average_sales = sum(sales) / len(sales)

print(average_sales)

# Average Sales = 1560.0


# ------------------------------------------------------------
# Example 10: Looping Through Data
# ------------------------------------------------------------

sales = [1200, 1500, 1800]

for value in sales:
    print(value)


# ============================================================
# LISTS IN DATA ANALYTICS
# ============================================================

# Lists are useful for storing:
#
# Daily Sales
# Customer Names
# Product Names
# Prices
# Quantities
# Ratings
# Monthly Revenue
# Temporary analysis results


daily_sales = [12000, 15000, 11000, 18000, 22000]

total_sales = sum(daily_sales)
highest_sales = max(daily_sales)
lowest_sales = min(daily_sales)
average_sales = total_sales / len(daily_sales)

print("Total:", total_sales)
print("Highest:", highest_sales)
print("Lowest:", lowest_sales)
print("Average:", average_sales)


# ============================================================
# 2. TUPLE
# ============================================================

# A Tuple is also used to store multiple values.
#
# Tuples are:
# - Ordered
# - Unchangeable (Immutable)
# - Allow duplicates
# - Written using parentheses ( )


# ------------------------------------------------------------
# Example 1: Basic Tuple
# ------------------------------------------------------------

months = ("Jan", "Feb", "Mar", "Apr")

print(months)
print(type(months))

# <class 'tuple'>


# ------------------------------------------------------------
# Example 2: Accessing Tuple Values
# ------------------------------------------------------------

months = ("Jan", "Feb", "Mar", "Apr")

print(months[0])
# Jan

print(months[3])
# Mar

print(months[-1])
# Apr


# ------------------------------------------------------------
# Example 3: Tuple Slicing
# ------------------------------------------------------------

months = ("Jan", "Feb", "Mar", "Apr", "May")

print(months[1:4])

# ('Feb', 'Mar', 'Apr')


# ------------------------------------------------------------
# Example 4: Tuple Cannot Be Changed
# ------------------------------------------------------------

months = ("Jan", "Feb", "Mar")

# This will produce an ERROR:
#
# months[0] = "January"
#
# Because Tuple is immutable / unchangeable.


# ------------------------------------------------------------
# Example 5: Duplicate Values
# ------------------------------------------------------------

ratings = (5, 4, 5, 3, 5, 4)

print(ratings)

# Tuples allow duplicate values.


# ------------------------------------------------------------
# Example 6: count()
# ------------------------------------------------------------

ratings = (5, 4, 5, 3, 5)

print(ratings.count(5))

# Output:
# 3


# ------------------------------------------------------------
# Example 7: index()
# ------------------------------------------------------------

departments = ("Sales", "HR", "IT", "Finance")

print(departments.index("HR"))

# Output:
# 2


# ============================================================
# TUPLES IN DATA ANALYTICS
# ============================================================

# Tuples are useful when values should remain fixed.
#
# Examples:
# - Month names
# - Quarter names
# - Fixed categories
# - Coordinate values
# - Database records
# - Configuration values


quarters = ("Q1", "Q2", "Q3", "Q4")

print(quarters)


# ============================================================
# LIST VS TUPLE
# ============================================================

# LIST
# ----
# Written using [ ]
# Changeable
# Ordered
# Allows duplicates
#
# Example:
# sales = [100, 200, 300]


# TUPLE
# -----
# Written using ( )
# Unchangeable
# Ordered
# Allows duplicates
#
# Example:
# quarters = ("Q1", "Q2", "Q3", "Q4")


# ============================================================
# EASY WAY TO REMEMBER
# ============================================================

# LIST = Data can change
#
# Example:
# Daily sales can change
# Customer list can change
# Product list can change


# TUPLE = Data should remain fixed
#
# Example:
# Quarters
# Fixed categories
# Configuration values