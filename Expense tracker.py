import json
from collections import defaultdict

# The magic definition for infinite nesting levels
def infinite_dict():
    return defaultdict(infinite_dict)

# Initialize the dictionary ONCE globally
expence_file_content = infinite_dict()

def Expense_entry():
    A = input("do you want to see the Expences")
    if A == 'yes':
        Expence_caller()
    else:
        date = input("Enter date in dd/mm/yyyy: ")
        category = input("Category (Entertainment, Food, Stationary, miscellaneous): ")
        amount = int(input("Enter the amount in INR: "))
    
        # Safely assign to the infinite dictionary without overwriting it
        # We use a list append so you can have multiple expenses on the same day/category
        if not isinstance(expence_file_content[date][category], list):
            expence_file_content[date][category] = []
        
        expence_file_content[date][category].append(amount)

def Expence_logging():
    # 1. Read existing file data
    try:
        with open('expense.json', 'r') as file:
            data = json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        data = {}

    # 2. Merge our new expenses into the loaded file data
    for date, categories in expence_file_content.items():
        if date not in data:
            data[date] = {}
        for category, amounts in categories.items():
            if category not in data[date]:
                data[date][category] = []
            # Combine the old list of amounts with new amounts
            data[date][category].extend(amounts)

    # 3. Write everything back safely
    with open('expense.json', 'w') as file:
        json.dump(data, file, indent=4)
    print("Expenses saved successfully!")
    Expence_caller()
    
def Expence_caller():
    Expence_date_request = input('Enter the date for which you want to veiw your expense DD/MM/YYYY : ')
    with open('expense.json','r') as file:
        Access_data = json.load(file)
        print(Access_data[Expence_date_request])


def main():
    # Use a while loop to handle adding multiple entries continuously
    while True:
        Expense_entry()
        
        # FIXED: Correct way to check for multiple valid string inputs
        ask_user = input("Do you want to add more? (yes/no): ").strip().lower()
        if ask_user != "yes":
            print("Thanks!")
            break  # Exit the loop if user says anything other than "yes"
            
    # Log everything to the file after the loop finishes
    Expence_logging()

if __name__ == '__main__':
    main()
