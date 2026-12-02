# ============================================================
# PYTHON DATA TYPES FOR DATA ANALYTICS
# TOPICS: SET AND DICTIONARY
# ============================================================


# ============================================================
# 1. SET
# ============================================================

# A Set is used to store multiple UNIQUE values.
#
# Sets:
# - Do not allow duplicate values
# - Are unordered
# - Are changeable
# - Are written using { }


# ------------------------------------------------------------
# Example 1: Basic Set
# ------------------------------------------------------------

cities = {"Hyderabad", "Chennai", "Bangalore"}

print(cities)
print(type(cities))

# <class 'set'>


# ------------------------------------------------------------
# Example 2: Duplicate Values
# ------------------------------------------------------------

cities = {
    "Hyderabad",
    "Chennai",
    "Hyderabad",
    "Mumbai",
    "Chennai"
}

print(cities)

# Duplicate values are automatically removed.


# ------------------------------------------------------------
# Example 3: Why Sets are Useful in Analytics
# ------------------------------------------------------------

customer_cities = [
    "Hyderabad",
    "Chennai",
    "Hyderabad",
    "Mumbai",
    "Chennai",
    "Hyderabad"
]

unique_cities = set(customer_cities)

print(unique_cities)
print(customer_cities)


# We can also count unique cities.

print(len(unique_cities))


# ------------------------------------------------------------
# Example 4: Adding Values
# ------------------------------------------------------------

cities = {"Hyderabad", "Chennai"}

cities.add("Mumbai")

print(cities)


# ------------------------------------------------------------
# Example 5: Removing Values
# ------------------------------------------------------------

cities = {"Hyderabad", "Chennai", "Mumbai"}

cities.remove("Chennai")

print(cities)


# ------------------------------------------------------------
# Example 6: Finding Common Values
# ------------------------------------------------------------

customers_2025 = {"Gagan", "Ravi", "Kavya", "Priya"}

customers_2026 = {"Gagan", "Kavya", "Arun", "Rahul"}

common_customers = customers_2025.intersection(customers_2026)

print(common_customers)

# Customers appearing in BOTH sets.


# ------------------------------------------------------------
# Example 7: Combining Unique Values
# ------------------------------------------------------------

customers_2025 = {"Gagan", "Ravi", "Kavya"}

customers_2026 = {"Gagan", "Priya", "Rahul"}

all_customers = customers_2025.union(customers_2026)

print(all_customers)

# Combines customers without duplicates.


# ------------------------------------------------------------
# Example 8: Finding Different Values
# ------------------------------------------------------------

customers_2025 = {"Gagan", "Ravi", "Kavya"}

customers_2026 = {"Gagan", "Kavya", "Priya"}

lost_customers = customers_2025.difference(customers_2026)

print(lost_customers)

# Ravi


# ============================================================
# SETS IN DATA ANALYTICS
# ============================================================

# Sets are mainly useful for:
#
# Finding unique values
# Removing duplicates
# Comparing datasets
# Finding common customers
# Finding missing customers
# Finding new customers
# Checking categories


# ============================================================
# 2. DICTIONARY
# ============================================================

# Dictionary stores data in:
#
# KEY : VALUE
#
# format.
#
# Dictionaries are written using { }


# ------------------------------------------------------------
# Example 1: Basic Dictionary
# ------------------------------------------------------------

customer = {
    "name": "Gagan",
    "city": "Hyderabad",
    "age": 25
}

print(customer)
print(type(customer))

# <class 'dict'>


# ------------------------------------------------------------
# Example 2: Accessing Values
# ------------------------------------------------------------

customer = {
    "name": "Gagan",
    "city": "Hyderabad",
    "age": 25
}

print(customer["name"])
# Gagan

print(customer["city"])
# Hyderabad

print(customer["age"])
# 25


# ------------------------------------------------------------
# Example 3: Sales Record
# ------------------------------------------------------------

sale = {
    "product": "Laptop",
    "price": 55000.50,
    "quantity": 2,
    "city": "Hyderabad"
}

print(sale["product"])
print(sale["price"])
print(sale["quantity"])


# ------------------------------------------------------------
# Example 4: Adding New Data
# ------------------------------------------------------------

customer = {
    "name": "Kavya",
    "city": "Hyderabad"
}
print(customer)

customer["age"] = 24

print(customer)


# ------------------------------------------------------------
# Example 5: Updating Data
# ------------------------------------------------------------

customer = {
    "name": "Kavya",
    "city": "Hyderabad"
}

customer["city"] = "Bangalore"

print(customer)


# ------------------------------------------------------------
# Example 6: Removing Data
# ------------------------------------------------------------

customer = {
    "name": "Gagan",
    "city": "Hyderabad",
    "age": 25
}

customer.pop("age")

print(customer)


# ------------------------------------------------------------
# Example 7: keys()
# ------------------------------------------------------------

customer = {
    "name": "Gagan",
    "city": "Hyderabad",
    "age": 25
}

print(customer.keys())

# Shows all column/field names.


# ------------------------------------------------------------
# Example 8: values()
# ------------------------------------------------------------

print(customer.values())

# Shows all values.


# ------------------------------------------------------------
# Example 9: items()
# ------------------------------------------------------------


customer = {
    "name": "Gagan",
    "city": "Hyderabad",
    "age": 25
}
print(customer.items())

# Shows key-value pairs.


# ------------------------------------------------------------
# Example 10: Loop Through Dictionary
# ------------------------------------------------------------

sales = {
    "Laptop": 150000,
    "Mobile": 95000,
    "Tablet": 45000
}

for product, revenue in sales.items():
    print(product, revenue)


# ============================================================
# DICTIONARY IN DATA ANALYTICS
# ============================================================

# Dictionaries are extremely useful for representing
# structured records.


employee = {
    "employee_id": "EMP001",
    "name": "Ravi",
    "department": "Analytics",
    "salary": 65000,
    "active": True
}

print(employee)


# Notice that one dictionary can contain different data types:
#
# "EMP001"       -> String
# "Ravi"         -> String
# "Analytics"    -> String
# 65000          -> Integer
# True           -> Boolean


# ============================================================
# REAL ANALYTICS EXAMPLE
# LIST OF DICTIONARIES
# ============================================================

# This structure is similar to rows and columns
# in an Excel file or database table.

sales_data = [

    {
        "product": "Laptop",
        "quantity": 2,
        "sales": 110000
    },

    {
        "product": "Mobile",
        "quantity": 5,
        "sales": 75000
    },

    {
        "product": "Tablet",
        "quantity": 3,
        "sales": 60000
    }

]


print(sales_data)


# Access first record

print(sales_data[0])


# Access Laptop sales

print(sales_data[0]["sales"])

# Output:
# 110000


# ------------------------------------------------------------
# Calculate Total Sales
# ------------------------------------------------------------

total_sales = 0

for record in sales_data:
    total_sales = total_sales + record["sales"]

print("Total Sales:", total_sales)

# Output:
# Total Sales: 245000


# ============================================================
# SET VS DICTIONARY
# ============================================================

# SET
# ---
# Stores unique values
#
# Example:
# {"Hyderabad", "Chennai", "Mumbai"}
#
# Best for:
# Unique values
# Removing duplicates
# Comparing groups


# DICTIONARY
# ----------
# Stores Key : Value pairs
#
# Example:
#
# {
#     "product": "Laptop",
#     "sales": 50000
# }
#
# Best for:
# Structured records
# API data
# JSON-like data
# Customer information
# Product information
# Analytics records


# ============================================================
# EASY WAY TO REMEMBER
# ============================================================

# SET = UNIQUE VALUES
#
# {"Hyderabad", "Chennai", "Mumbai"}


# DICTIONARY = KEY : VALUE
#
# {
#     "name": "Gagan",
#     "city": "Hyderabad"
# }


# ============================================================
# FINAL SUMMARY
# ============================================================

# LIST
# Multiple values + can change
#
# TUPLE
# Multiple values + cannot change
#
# SET
# Unique values / remove duplicates
#
# DICTIONARY
# Key-value structured data
#
#
# DATA ANALYTICS EXAMPLES:
#
# List       -> Daily sales
# Tuple      -> Fixed quarters
# Set        -> Unique customers
# Dictionary -> Customer/Sales record