# ============================================
# EXPENSE TRACKER
# Uses: nested dict, functions, loops, 
#       try/except, while loop
# ============================================

expenses = {}   # stores all expenses

# predefined categories and subcategories
predefined = {
    "Food"    : ["Breakfast", "Lunch", "Dinner", "Snacks"],
    "Travel"  : ["Bike", "Car", "Plane", "Train"],
    "Shopping": ["Clothes", "Electronics", "Groceries"],
}

# ── Function 1 ────────────────────────────
# Shows category menu and returns selection
def choose_category():
    print("\n --- SELECT CATEGORY --- ")
    
    # get list of category names
    categories = list(predefined.keys())
    
    # show each category with number
    for i, cat in enumerate(categories):
        print(f"{i+1}. {cat}")
    
    # always show create own option at end
    print(f"{len(categories)+1}. Create my own")
    
    choice = input("Choose : ")
    
    # convert to index (user sees 1,2,3 → python needs 0,1,2)
    index = int(choice) - 1
    
    if index < len(categories):
        return categories[index]    # return existing category
    else:
        # user wants new category
        new_cat = input("Enter your category name : ")
        predefined[new_cat] = []    # add empty list for subcategories
        return new_cat

# ── Function 2 ────────────────────────────
# Shows subcategory menu and returns selection
def choose_subcategory(category):
    print("\n --- SELECT SUBCATEGORY --- ")
    
    # get subcategories for chosen category
    sub_categories = predefined[category]
    
    # show each subcategory with number
    for i, sub_cat in enumerate(sub_categories):
        print(f"{i+1}. {sub_cat}")
    
    # always show create own option at end
    print(f"{len(sub_categories)+1}. Create my own")
    
    choice = input("Choose : ")
    index  = int(choice) - 1
    
    if index < len(sub_categories):
        return sub_categories[index]    # return existing subcategory
    else:
        # user wants new subcategory
        new_sub_cat = input("Enter your sub category name : ")
        predefined[category].append(new_sub_cat)   # add to list
        return new_sub_cat

# ── Function 3 ────────────────────────────
# Adds expense amount to nested dictionary
def add_expense(category, sub, amount):
    
    # create category if it doesn't exist
    if category not in expenses:
        expenses[category] = {}
    
    # create subcategory or add to existing
    if sub not in expenses[category]:
        expenses[category][sub] = amount      # first time
    else:
        expenses[category][sub] += amount     # add to existing

    print(f"Added {category} → {sub} → {amount} Rs")

# ── Function 4 ────────────────────────────
# Shows full expense report with totals
def show_report():
    
    # check if any expenses exist
    if len(expenses) == 0:
        print("No expenses yet!")
        return

    grand_total = 0
    print("\n --- EXPENSE REPORT --- ")

    # loop through each category
    for category, subs in expenses.items():
        print(f"\n{category}")
        cat_total = 0
        
        # loop through each subcategory
        for sub, amount in subs.items():
            print(f"   {sub} : {amount} Rs")
            cat_total += amount             # add to category total
        
        print(f"   Subtotal : {cat_total} Rs")
        grand_total += cat_total            # add to grand total
    
    print(f"\nTotal : {grand_total} Rs")

# ── Function 5 ────────────────────────────
# Saves and loads expense data to JSON file

import json
import os

FILE_PATH = "data/expenses.json"

def save_data(expenses):
    # create data folder if not exists
    os.makedirs("data", exist_ok=True)
    
    with open(FILE_PATH, "w") as file:
        json.dump(expenses, file, indent=4)
    print("Data saved successfully!")

def load_data():
    # load data from file if exists
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r") as file:
            return json.load(file)
    return {}   # return empty if no file

# ── Main Program ──────────────────────────

# load saved data on startup
expenses.update(load_data())
print("Previous data loaded")

# main menu loop
while True:
    print("\n=== EXPENSE TRACKER ===")
    print("1. Add Expense")
    print("2. Show Report")
    print("3. Save Data")
    print("4. Quit")

    choice = input("Choose: ")    # input() never raises ValueError

    if choice == '1':
        category = choose_category()
        sub      = choose_subcategory(category)
        
        # try to convert amount to integer
        try:
            amount = int(input("Amount (Rs): "))
        except ValueError:
            print("Invalid amount! Please enter a number.")
            continue    # go back to menu if invalid amount
        
        add_expense(category, sub, amount)

    elif choice == '2':
        show_report()

    elif choice == '3':
        save_data(expenses)

    elif choice == '4':
        save_data(expenses)   # auto save on quit
        print("Goodbye!")
        break
    
    else:
        # handle any other invalid input
        print("Invalid choice! Please enter 1, 2 or 3.")