"""
Exercise 1 (Lists):
Write a program to hold a small database of food items and their costs
using two lists.
"""
food_items = ["Apple", "Banana", "Carrot", "Bread", "Milk", "Eggs"]
costs      = [0.50,    0.30,     0.20,     1.10,    0.90,   2.40]

def print_bill():
    for i in range(len(food_items)):
        print(f"{food_items[i]} - {costs[i]}")

def print_sum_costs():
    total_cost = sum(costs)
    print(f"Total cost: {total_cost}")

print("bill:")
print_bill()
print_sum_costs()

