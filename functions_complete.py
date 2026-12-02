# ============================================================
# PYTHON BASICS FOR DATA ANALYTICS - COMPLETE FUNCTIONS NOTES
# Based on the original teaching file, with word-by-word explanations
# Every explanation is a comment, so this .py file can be run.
# ============================================================

# HOW TO READ THE TABLES:
# # WORD / SYMBOL             | WHAT IT MEANS
# The left side shows Python syntax; the right side explains its job.
# Read each explanation first, then run the example beneath it.

# ============================================================
# 1. WHAT IS A FUNCTION?
# ============================================================

# MAIN IDEA: A function is a named, reusable block of code. It runs when you call it.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# def                            | Defines a function
# function name                  | Lets you refer to the reusable code
# ()                             | Holds parameters, if any
# :                              | Starts the function body
# call                           | Runs the function

# STEP-BY-STEP / OUTPUT: Defining a function does not automatically run its body.

# ORIGINAL EXAMPLE (kept runnable):
# A function is a reusable block of code.
#
# Instead of writing the same calculation again and again,
# we can create a function and reuse it.
#
# Functions are created using:
#
# def


# ============================================================
# 2. BASIC FUNCTION
# ============================================================

# MAIN IDEA: A basic function has no parameters. Calling it executes its indented statements.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# def                            | Create a function
# welcome                        | The function's name
# ()                             | No parameters in this example
# :                              | Begin the function body
# print(...)                     | Display the welcome message
# welcome()                      | Call the function; this makes it run

# STEP-BY-STEP / OUTPUT: Output: Welcome to Data Analytics.

# ORIGINAL EXAMPLE (kept runnable):
def welcome():
    print("Welcome to Data Analytics")


# Calling the function

welcome()


# Output:
# Welcome to Data Analytics


# ============================================================
# 3. FUNCTION WITH PARAMETER
# ============================================================

# MAIN IDEA: A parameter is a variable in the function definition; an argument is the actual value passed when calling.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# def                            | Define the function
# show_sales                     | Function name
# sales inside ( )               | Parameter that receives the passed value
# print('Sales:', sales)         | Displays the received value
# show_sales(50000)              | Call with the argument 50000
# show_sales(75000)              | Call again with a different argument

# STEP-BY-STEP / OUTPUT: Output includes Sales: 50000, Sales: 75000, and Sales: 100000.

# ORIGINAL EXAMPLE (kept runnable):
# A parameter receives data into the function.


def show_sales(sales):
    print("Sales:", sales)


show_sales(50000)
show_sales(75000)
show_sales(100000)


# ============================================================
# 4. FUNCTION WITH MULTIPLE PARAMETERS
# ============================================================

# MAIN IDEA: Functions can accept more than one parameter. The supplied arguments match their positions.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# def                            | Define a function
# show_product                   | Function name
# product                        | First parameter, receives Laptop
# sales                          | Second parameter, receives 85000
# ,                              | Separates parameters and arguments
# show_product('Laptop', 85000)  | Call with two arguments
# print(...)                     | Display the product and sales

# STEP-BY-STEP / OUTPUT: Expected output: Product: Laptop and Sales: 85000.

# ORIGINAL EXAMPLE (kept runnable):
def show_product(product, sales):

    print("Product:", product)
    print("Sales:", sales)


show_product("Laptop", 85000)


# ============================================================
# 5. FUNCTION WITH RETURN
# ============================================================

# MAIN IDEA: return sends a value back to the calling code. print() only displays text.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# price                          | First parameter; 5000 in this call
# quantity                       | Second parameter; 4 in this call
# *                              | Multiply price by quantity
# total = ...                    | Store the calculated result
# return total                   | Send the result to the caller
# result = calculate_sales(5000, 4) | Call function and save its returned value
# print(..., result)             | Display the saved result

# STEP-BY-STEP / OUTPUT: Calculation: 5000 * 4 = 20000. Output: Total Sales: 20000.

# ORIGINAL EXAMPLE (kept runnable):
# return sends a result back from the function.


def calculate_sales(price, quantity):

    total = price * quantity

    return total


result = calculate_sales(5000, 4)

print("Total Sales:", result)


# Output:
# Total Sales: 20000


# ============================================================
# 6. PROFIT CALCULATION
# ============================================================

# MAIN IDEA: Profit is revenue minus expenses. The function returns the difference.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# revenue                        | Money earned; 100000 in this call
# expenses                       | Costs; 65000 in this call
# -                              | Subtract expenses from revenue
# profit = ...                   | Store the difference
# return profit                  | Send the difference back
# calculate_profit(100000, 65000) | Run the calculation with actual values

# STEP-BY-STEP / OUTPUT: Output: Profit: 35000.

# ORIGINAL EXAMPLE (kept runnable):
def calculate_profit(revenue, expenses):

    profit = revenue - expenses

    return profit


profit = calculate_profit(100000, 65000)

print("Profit:", profit)


# Output:
# Profit: 35000


# ============================================================
# 7. AVERAGE CALCULATION
# ============================================================

# MAIN IDEA: An average equals the sum divided by the number of items.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# values                         | Parameter receiving a list
# sum(values)                    | Add all the numbers
# len(values)                    | Count the list items
# /                              | Divide total by count
# return average                 | Send the average back
# calculate_average(sales)       | Call the function with the sales list

# STEP-BY-STEP / OUTPUT: For [10000, 15000, 20000, 25000], the sum is 70000 and the average is 17500.0. This assumes the list is not empty.

# ORIGINAL EXAMPLE (kept runnable):
def calculate_average(values):

    total = sum(values)

    average = total / len(values)

    return average


sales = [10000, 15000, 20000, 25000]

average_sales = calculate_average(sales)

print("Average Sales:", average_sales)


# ============================================================
# 8. FUNCTION WITH IF CONDITION
# ============================================================

# MAIN IDEA: A function can use if/else to choose which result to return.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# sales                          | Current sales amount
# target                         | Required sales amount
# if                             | Check a condition
# >=                             | Greater than or equal to
# return 'Target Achieved'       | Return this when the condition is True
# else                           | Use this branch when the condition is False
# return 'Target Not Achieved'   | Return this when the condition is False

# STEP-BY-STEP / OUTPUT: For 85000 and 75000, output is Target Achieved.

# ORIGINAL EXAMPLE (kept runnable):
def check_target(sales, target):

    if sales >= target:
        return "Target Achieved"

    else:
        return "Target Not Achieved"


result = check_target(85000, 75000)

print(result)


# Output:
# Target Achieved


# ============================================================
# 9. CUSTOMER CLASSIFICATION FUNCTION
# ============================================================

# MAIN IDEA: Use if/elif/else to classify customers into categories.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# amount                         | Customer spending amount
# if amount >= 100000:           | Check Platinum first
# elif amount >= 50000:          | Otherwise check Gold
# elif amount >= 25000:          | Otherwise check Silver
# else:                          | Use Regular if none of the checks match
# return                         | Send back the chosen category

# STEP-BY-STEP / OUTPUT: 120000 -> Platinum; 60000 -> Gold; 15000 -> Regular. Conditions are checked from top to bottom.

# ORIGINAL EXAMPLE (kept runnable):
def customer_category(amount):

    if amount >= 100000:
        return "Platinum"

    elif amount >= 50000:
        return "Gold"

    elif amount >= 25000:
        return "Silver"

    else:
        return "Regular"


customer1 = customer_category(120000)
customer2 = customer_category(60000)
customer3 = customer_category(15000)


print(customer1)
print(customer2)
print(customer3)


# Output:
# Platinum
# Gold
# Regular


# ============================================================
# 10. DEFAULT PARAMETER
# ============================================================

# MAIN IDEA: A default parameter supplies a value when the caller does not provide one.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# salary                         | Required parameter
# bonus_percentage=10            | Optional parameter defaulting to 10
# *                              | Multiply salary by percentage
# / 100                          | Convert percentage into a fraction
# calculate_bonus(50000)         | Uses the default 10 percent
# calculate_bonus(50000, 20)     | Overrides the default with 20 percent

# STEP-BY-STEP / OUTPUT: Outputs: 5000.0 and 10000.0.

# ORIGINAL EXAMPLE (kept runnable):
# A parameter can have a default value.


def calculate_bonus(salary, bonus_percentage=10):

    bonus = salary * bonus_percentage / 100

    return bonus


print(calculate_bonus(50000))

# Uses default 10%


print(calculate_bonus(50000, 20))

# Uses 20%


# ============================================================
# 11. FUNCTION USING LIST
# ============================================================

# MAIN IDEA: A single function can compute several summary statistics from a list.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# sales                          | List passed to the function
# sum(sales)                     | Calculate total
# max(sales)                     | Find largest value
# min(sales)                     | Find smallest value
# len(sales)                     | Count the values
# print(...)                     | Display results instead of returning them
# sales_summary(daily_sales)     | Call the function with the daily sales list

# STEP-BY-STEP / OUTPUT: For the given data: total 94000; highest 30000; lowest 9000; average 18800.0. The list must not be empty.

# ORIGINAL EXAMPLE (kept runnable):
def sales_summary(sales):

    total = sum(sales)
    highest = max(sales)
    lowest = min(sales)
    average = total / len(sales)

    print("Total:", total)
    print("Highest:", highest)
    print("Lowest:", lowest)
    print("Average:", average)


daily_sales = [
    12000,
    18000,
    9000,
    25000,
    30000
]


sales_summary(daily_sales)


# ============================================================
# 12. FUNCTION + LOOP + CONDITION
# ============================================================

# MAIN IDEA: Combine a function, a loop, a condition, and append() to collect high sales.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# sales                          | List parameter
# limit                          | Minimum sales amount to keep
# high_sales = []                | Start an empty result list
# for value in sales:            | Visit every sale
# if value >= limit:             | Keep only qualifying values
# high_sales.append(value)       | Add a qualifying value to the result list
# return high_sales              | Send the filtered list back

# STEP-BY-STEP / OUTPUT: With limit 30000, output is [35000, 50000, 42000].

# ORIGINAL EXAMPLE (kept runnable):
def find_high_sales(sales, limit):

    high_sales = []

    for value in sales:

        if value >= limit:
            high_sales.append(value)

    return high_sales


sales = [
    12000,
    35000,
    18000,
    50000,
    9000,
    42000
]


result = find_high_sales(sales, 30000)

print("High Sales:", result)


# Output:
# High Sales: [35000, 50000, 42000]


# ============================================================
# 13. REAL DATA ANALYTICS FUNCTION
# ============================================================

# MAIN IDEA: A reporting function can turn a list into a reusable analysis.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# analyze_sales                  | Name of the reporting function
# sales                          | Input list of numbers
# sum(sales)                     | Total sales
# len(sales)                     | Number of sales
# max(sales)                     | Highest sale
# min(sales)                     | Lowest sale
# print(...)                     | Display the report
# analyze_sales(monthly_sales)   | Run the report on the monthly data

# STEP-BY-STEP / OUTPUT: For the given data: total 280000; average 56000.0; highest 70000; lowest 45000.

# ORIGINAL EXAMPLE (kept runnable):
def analyze_sales(sales):

    total = sum(sales)
    average = total / len(sales)
    highest = max(sales)
    lowest = min(sales)

    print("----- SALES REPORT -----")
    print("Total Sales:", total)
    print("Average Sales:", average)
    print("Highest Sales:", highest)
    print("Lowest Sales:", lowest)


monthly_sales = [
    45000,
    55000,
    62000,
    48000,
    70000
]


analyze_sales(monthly_sales)


# ============================================================
# QUICK SUMMARY
# ============================================================

# def
# ---
# Used to create a function.


# parameter
# ---------
# Variable that receives data into a function.


# argument
# --------
# Actual value passed to a function.


# return
# ------
# Sends a result back from a function.


# Example:
#
# def calculate_profit(revenue, cost):
#     return revenue - cost
#
#
# revenue and cost = PARAMETERS
#
# calculate_profit(100000, 60000)
#
# 100000 and 60000 = ARGUMENTS


# ============================================================
# FUNCTIONS IN DATA ANALYTICS
# ============================================================

# Functions are mainly useful for:
#
# Repeating calculations
# Calculating KPIs
# Calculating averages
# Calculating profit
# Customer classification
# Data cleaning
# Creating reusable analysis
# Automating repetitive tasks


# ============================================================
# EASY WAY TO REMEMBER
# ============================================================

# CONDITION:
#
# "Should I do this?"
#
# if sales > 50000:
#     print("High Sales")


# LOOP:
#
# "Do this for every value."
#
# for sale in sales:
#     print(sale)


# FUNCTION:
#
# "Create this once and reuse it."
#
# def calculate_profit(revenue, cost):
#     return revenue - cost


# ============================================================
# DATA ANALYTICS FLOW
# ============================================================

# DATA
#   |
#   v
# LOOP through data
#   |
#   v
# CHECK conditions
#   |
#   v
# USE functions for calculations
#   |
#   v
# GET analytical results
# ============================================================


# ============================================================
# KEY REMINDERS
# ============================================================
# 1. Read the word-by-word table before each example.
# 2. Predict the output, then run the example to check.
# 3. Change one value and see how the output changes.
# 4. Indentation is meaningful in Python.
