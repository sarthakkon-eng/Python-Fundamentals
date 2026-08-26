#Making an expense calculator.
print ("this project totals the amount of expenses you have made via basic arithmetic")
item_count = int(input("How many items have you purchased? "))
total_expense = 0
for i in range(item_count):
    item_price = float(input("Enter the price of item {}: ".format(i + 1)))
    total_expense += item_price
print("The total expense for {} items is: ${:.2f}".format(item_count, total_expense))