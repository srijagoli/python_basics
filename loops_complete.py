# ============================================================
# PYTHON BASICS FOR DATA ANALYTICS - COMPLETE LOOPS NOTES
# Based on the original teaching file, with word-by-word explanations
# Every explanation is a comment, so this .py file can be run.
# ============================================================

# HOW TO READ THE TABLES:
# # WORD / SYMBOL             | WHAT IT MEANS
# The left side shows Python syntax; the right side explains its job.
# Read each explanation first, then run the example beneath it.

# ============================================================
# 1. WHAT IS A LOOP?
# ============================================================

# MAIN IDEA: A loop repeats a block of instructions. A for loop visits each item; a while loop repeats while a condition is True.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# loop                           | Repeats the indented instructions
# for                            | Visits items one at a time
# while                          | Repeats while a condition is True

# STEP-BY-STEP / OUTPUT: A loop does not automatically print anything. print() is what displays a value.

# ORIGINAL EXAMPLE (kept runnable):
# A loop is used to repeat a block of code.
#
# Instead of writing the same code many times,
# we can use loops.
#
# Main loops in Python:
#
# 1. for loop
# 2. while loop


# ============================================================
# 2. BASIC FOR LOOP
# ============================================================

# MAIN IDEA: The list stores all sales. The loop variable receives one value at a time. A set stores unique items, so duplicates are already gone before looping.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# sales                          | The entire list of sales values
# for                            | Starts a loop
# value                          | Current item; first 10000, then 15000, and so on
# in                             | Gets items from the collection
# sales after in                 | Collection being visited
# :                              | Starts the indented loop body
# print(value)                   | Displays the current value
# x = [...]                      | Creates a list; duplicates stay
# y = {...}                      | Creates a set; duplicates are removed
# for z in y                     | Visits each unique set item; order is not guaranteed

# STEP-BY-STEP / OUTPUT: The loop does not remove duplicates. A list keeps them; a set removes duplicates when constructed.

# ORIGINAL EXAMPLE (kept runnable):
sales = [10000, 15000, 20000, 25000]

for value in sales:
    print(value)


# Output:
# 10000
# 15000
# 20000
# 25000

x = [1, 1, 2, 3, 5, 8, 13] # list

y = {1, 1, 2, 3, 5, 8, 13} # set



for z in y:
    print(z)


# ============================================================
# 3. LOOP THROUGH CUSTOMER NAMES
# ============================================================

# MAIN IDEA: Each customer name becomes the variable customer in turn.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# customers                      | List of four customer names
# for                            | Starts the loop
# customer                       | One name from the list at a time
# in customers                   | Gets names from the customers list
# print(customer)                | Displays the current name

# STEP-BY-STEP / OUTPUT: Expected output: Ravi, Kavya, Priya, Arun, each on a new line.

# ORIGINAL EXAMPLE (kept runnable):
customers = ["Ravi", "Kavya", "Priya", "Arun"]

for customer in customers:
    print(customer)


# ============================================================
# 4. LOOP THROUGH CITIES
# ============================================================

# MAIN IDEA: Printing the list and printing one item inside the loop are different.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# cities                         | The complete list of cities
# print(cities)                  | Prints the full list once
# for city in cities:            | Visits one city at a time
# city                           | Temporary name for the current city
# print(city)                    | Prints one city per iteration

# STEP-BY-STEP / OUTPUT: Expected output: the list once, followed by each city on its own line.

# ORIGINAL EXAMPLE (kept runnable):
cities = ["Hyderabad", "Chennai", "Bangalore"]
print(cities)
for city in cities:
    print(city)
  


# ============================================================
# 5. FOR LOOP WITH CONDITION
# ============================================================

# MAIN IDEA: The loop checks every sale. Only values meeting the condition are printed.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# for value in sales:            | Visit each sale
# if                             | Check a condition
# value                          | Current sales amount
# >=                             | Greater than or equal to
# 20000                          | Minimum amount to pass the check
# print(value)                   | Only runs when the condition is True

# STEP-BY-STEP / OUTPUT: 12000: no; 25000: yes; 8000: no; 35000: yes; 15000: no.

# ORIGINAL EXAMPLE (kept runnable):
sales = [12000, 25000, 8000, 35000, 15000]

for value in sales:

    if value >= 20000:
        print(value)


# Output:
# 25000
# 35000


# This is useful for finding high sales values.


# ============================================================
# 6. CALCULATING TOTAL USING LOOP
# ============================================================

# MAIN IDEA: An accumulator remembers the running sum between iterations. Start from zero if you want the sum of sales only.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# total = 0                      | Create a running total starting at zero
# for value in sales:            | Take each sales amount
# total                          | The old running total
# =                              | Assign the new result
# total + value                  | Old total plus the current sale
# print(..., total)              | Display the final total after the loop

# STEP-BY-STEP / OUTPUT: Trace: 0 -> 10000 -> 25000 -> 45000 -> 70000. IMPORTANT FIX: original file started at 100 but claimed 70000; that code would actually print 70100.

# ORIGINAL EXAMPLE (kept runnable):
sales = [10000, 15000, 20000, 25000]

total = 0

for value in sales:
    total = total + value


print("Total Sales:", total)


# Output:
# Total Sales: 70000


# ============================================================
# 7. COUNTING VALUES USING LOOP
# ============================================================

# MAIN IDEA: A counter adds ONE for every item matching the condition; it does not add the sales amount.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# count = 0                      | Start the number of matches at zero
# for value in sales:            | Visit every sale
# if value >= 20000:             | Check whether this sale is high
# count = count + 1              | Increase the number of matches by one
# print(..., count)              | Show the number of matching records

# STEP-BY-STEP / OUTPUT: Trace: 12000 no (0), 25000 yes (1), 8000 no (1), 35000 yes (2), 22000 yes (3).

# ORIGINAL EXAMPLE (kept runnable):
sales = [12000, 25000, 8000, 35000, 22000]

count = 0

for value in sales:

    if value >= 20000:
        count = count + 1


print("High Sales Count:", count)


# Output:
# High Sales Count: 3


# ============================================================
# 8. USING RANGE()
# ============================================================

# MAIN IDEA: range() supplies integers for a loop. The stop number is excluded.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# range(5)                       | Produces 0, 1, 2, 3, 4
# range(1, 6)                    | Produces 1, 2, 3, 4, 5
# range                          | Creates a range of integers
# number                         | Current integer
# print(number)                  | Displays the current integer

# STEP-BY-STEP / OUTPUT: Extra pattern: range(start, stop, step). Example: range(2, 8, 2) produces 2, 4, 6.

# ORIGINAL EXAMPLE (kept runnable):
# range() generates a sequence of numbers.


for number in range(5):
    print(number)


# Output:
# 0
# 1
# 2
# 3
# 4


# ------------------------------------------------------------
# range(start, stop)
# ------------------------------------------------------------

for number in range(1, 6):
    print(number)


# Output:
# 1
# 2
# 3
# 4
# 5


# ============================================================
# 9. BREAK
# ============================================================

# MAIN IDEA: break ends the loop immediately when the target is found.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# for value in sales:            | Check sales in order
# if value == 50000:             | Check whether the current sale equals 50000
# ==                             | Compare values; it does not assign
# print('Target Found')          | Display the message when the target is found
# break                          | Exit the loop completely
# print(value)                   | Prints only when the break was not reached

# STEP-BY-STEP / OUTPUT: Output: 10000, 15000, Target Found. Later sales are not visited.

# ORIGINAL EXAMPLE (kept runnable):
# break is used to stop a loop.


sales = [10000, 15000, 50000, 20000, 30000]

for value in sales:

    if value == 50000:
        print("Target Found")
        break

    print(value)


# The loop stops when 50000 is found.


# ============================================================
# 10. CONTINUE
# ============================================================

# MAIN IDEA: continue skips the rest of the current iteration but the loop continues with the next item.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# if value == 0:                 | Check whether the current sale is zero
# continue                       | Skip the rest of this iteration
# print(value)                   | Print only nonzero sales

# STEP-BY-STEP / OUTPUT: Output: 10000, 15000, 25000. Contrast: break stops the entire loop.

# ORIGINAL EXAMPLE (kept runnable):
# continue skips the current iteration
# and moves to the next value.


sales = [10000, 0, 15000, 0, 25000]

for value in sales:

    if value == 0:
        continue

    print(value)


# Output:
# 10000
# 15000
# 25000


# ============================================================
# 11. WHILE LOOP
# ============================================================

# MAIN IDEA: A while loop checks its condition before each repetition. Update the counter so the loop can finish.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# count = 1                      | Set the initial counter
# while                          | Repeat while a condition is True
# count <= 5                     | Check whether count is at most five
# :                              | Start the indented loop body
# print(count)                   | Display the current count
# count = count + 1              | Increase count so the condition eventually becomes False

# STEP-BY-STEP / OUTPUT: Trace: print 1, 2, 3, 4, 5. When count becomes 6, stop. Without the update this example would run forever.

# ORIGINAL EXAMPLE (kept runnable):
# while repeats code as long as
# the condition remains True.


count = 1

while count <= 5:

    print(count)

    count = count + 1


# Output:
# 1
# 2
# 3
# 4
# 5


# ============================================================
# 12. LOOP THROUGH DICTIONARY
# ============================================================

# MAIN IDEA: A dictionary stores key-value pairs. items() lets you access both together.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# sales                          | Dictionary mapping product names to revenue
# { }                            | Dictionary braces
# : inside dictionary            | Separates a key from its value
# sales.items()                  | Produces each (key, value) pair
# product                        | Current dictionary key
# revenue                        | Current value belonging to that key
# print(product, revenue)        | Displays both items

# STEP-BY-STEP / OUTPUT: Expected output: Laptop 120000; Mobile 85000; Tablet 45000.

# ORIGINAL EXAMPLE (kept runnable):
sales = {
    "Laptop": 120000,
    "Mobile": 85000,
    "Tablet": 45000
}


for product, revenue in sales.items():

    print(product, revenue)


# Output:
#
# Laptop 120000
# Mobile 85000
# Tablet 45000


# ============================================================
# 13. REAL DATA ANALYTICS EXAMPLE
# ============================================================

# MAIN IDEA: Combine summing, counting, and averaging to make a small sales report.

# WORD / SYMBOL                  | MEANING
# --------------------------------|---------------------------------------------
# total_sales = 0                | Initialize the sum
# high_sales_count = 0           | Initialize the count
# for value in sales:            | Visit each sales amount
# total_sales + value            | Add this amount to the sum
# if value >= 20000:             | Check whether it is a high sale
# high_sales_count + 1           | Count this qualifying record
# len(sales)                     | Number of values in the list
# /                              | Divide to calculate the average

# STEP-BY-STEP / OUTPUT: Results: total 94000, average 18800.0, high-sales count 2.

# ORIGINAL EXAMPLE (kept runnable):
sales = [12000, 18000, 9000, 25000, 30000]


total_sales = 0
high_sales_count = 0


for value in sales:

    total_sales = total_sales + value

    if value >= 20000:
        high_sales_count = high_sales_count + 1


average_sales = total_sales / len(sales)


print("Total Sales:", total_sales)
print("Average Sales:", average_sales)
print("High Sales Count:", high_sales_count)


# ============================================================
# QUICK SUMMARY
# ============================================================

# for loop
# --------
# Used to go through a collection of values.


# while loop
# ----------
# Runs while a condition is True.


# range()
# -------
# Generates numbers.


# break
# -----
# Stops the loop.


# continue
# --------
# Skips the current iteration.


# ============================================================
# LOOPS IN DATA ANALYTICS
# ============================================================

# Mainly used for:
#
# Processing multiple records
# Checking sales values
# Counting records
# Calculating totals
# Applying conditions
# Processing customers
# Processing products
# Iterating through datasets


# ============================================================
# KEY REMINDERS
# ============================================================
# 1. Read the word-by-word table before each example.
# 2. Predict the output, then run the example to check.
# 3. Change one value and see how the output changes.
# 4. Indentation is meaningful in Python.
