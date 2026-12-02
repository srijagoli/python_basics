# ============================================================
# PYTHON BASICS FOR DATA ANALYTICS
# TOPIC: CONDITIONAL STATEMENTS
# ============================================================


# ============================================================
# 1. WHAT ARE CONDITIONAL STATEMENTS?
# ============================================================

# Conditional statements are used to make decisions.
#
# They check whether a condition is True or False
# and execute code based on the result.
#
# Main conditional statements:
#
# if
# if - else
# if - elif - else
# nested if


# ============================================================
# 2. SIMPLE IF STATEMENT
# ============================================================

# Syntax:
#
# if condition:
#     code to execute


sales = 75000

if sales > 50000:
    print("High Sales")


# Output:
# High Sales


# ============================================================
# 3. IF - ELSE
# ============================================================

# if executes when the condition is True.
# else executes when the condition is False.


sales = 40000

if sales >= 50000:
    print("Target Achieved")
else:
    print("Target Not Achieved")


# Output:
# Target Not Achieved


# ============================================================
# 4. IF - ELIF - ELSE
# ============================================================

# elif means "else if".
#
# It is used when we have multiple conditions.


sales = 75000

if sales >= 100000:
    print("Excellent Sales")

elif sales >= 50000:
    print("Good Sales")

else:
    print("Low Sales")


# Output:
# Good Sales


# ============================================================
# 5. ANALYTICS EXAMPLE - CUSTOMER CATEGORY
# ============================================================

purchase_amount = 65000

if purchase_amount >= 100000:
    customer_type = "Platinum"

elif purchase_amount >= 50000:
    customer_type = "Gold"

elif purchase_amount >= 25000:
    customer_type = "Silver"

else:
    customer_type = "Regular"


print("Customer Type:", customer_type)


# Output:
# Customer Type: Gold


# ============================================================
# 6. COMPARISON OPERATORS
# ============================================================

# >     Greater than
# <     Less than
# >=    Greater than or equal to
# <=    Less than or equal to
# ==    Equal to
# !=    Not equal to


revenue = 85000

print(revenue > 50000)       # True
print(revenue < 50000)       # False
print(revenue == 85000)      # True
print(revenue != 85000)      # False


# ============================================================
# 7. USING AND
# ============================================================

# "and" means BOTH conditions must be True.


sales = 80000
rating = 4.5

if sales >= 50000 and rating >= 4:
    print("Top Performing Product")


# Output:
# Top Performing Product


# ============================================================
# 8. USING OR
# ============================================================

# "or" means at least ONE condition must be True.


city = "Hyderabad"

if city == "Hyderabad" or city == "Bangalore":
    print("South Region")


# Output:
# South Region


# ============================================================
# 9. USING NOT
# ============================================================

# "not" reverses a Boolean condition.


is_cancelled = False

if not is_cancelled:
    print("Process the Order")


# Output:
# Process the Order


# ============================================================
# 10. CHECKING STRING VALUES
# ============================================================

order_status = "Delivered"

if order_status == "Delivered":
    print("Order Completed")

else:
    print("Order Pending")


# ============================================================
# 11. NESTED IF
# ============================================================

# Nested if means:
# an if statement inside another if statement.


sales = 90000
rating = 4.8

if sales >= 50000:

    print("Sales Target Achieved")

    if rating >= 4.5:
        print("Excellent Product Rating")


# ============================================================
# 12. REAL DATA ANALYTICS EXAMPLE
# ============================================================

product = "Laptop"
sales = 125000
target = 100000


if sales > target:
    performance = "Above Target"

elif sales == target:
    performance = "Target Achieved"

else:
    performance = "Below Target"


print("Product:", product)
print("Sales:", sales)
print("Target:", target)
print("Performance:", performance)


# ============================================================
# QUICK SUMMARY
# ============================================================

# if
# ----
# Checks one condition.


# if - else
# ---------
# Chooses between two possibilities.


# if - elif - else
# ----------------
# Checks multiple conditions.


# and
# ---
# Both conditions must be True.


# or
# --
# At least one condition must be True.


# not
# ---
# Reverses True / False.


# ============================================================
# CONDITIONAL STATEMENTS IN DATA ANALYTICS
# ============================================================

# Mainly used for:
#
# Sales classification
# Customer segmentation
# Target achievement
# Pass / Fail
# Risk classification
# Product performance
# Order status
# Employee performance
# Creating categories and flags