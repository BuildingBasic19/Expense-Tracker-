# Expense Tracker 💰

A Python CLI app to log, categorize, and view your daily expenses — with persistent storage using JSON.

---

## Features

- Add expenses with a date, category, and amount in INR
- Supports multiple expenses on the same date and category
- View all expenses for any specific date
- Automatically saves and merges data into a JSON file
- Handles missing or corrupted files gracefully with error handling
- Infinite nesting dictionary structure for flexible data storage

---

## Project Structure

```
expense-tracker/
│
├── expense_tracker.py     # Main application file
├── expense.json           # Auto-generated storage file
└── README.md              # Project documentation
```

---

## Requirements

- Python 3.12+
- No external libraries needed — uses only built-in modules (`json`, `collections`)

---

## How to Run

```bash
python expense_tracker.py
```

No installation required.

---

## How It Works

### Adding an Expense
When you run the app, you'll be asked:
1. Whether you want to view expenses or add a new one
2. The date in `dd/mm/yyyy` format
3. The category — Entertainment, Food, Stationary, or Miscellaneous
4. The amount in INR

You can keep adding multiple expenses in one session. When you're done, all entries are saved to `expense.json` at once.

### Viewing Expenses
Choose to view expenses at any point — enter a date and the app prints all logged categories and amounts for that day.

### Storage Format
Data is stored in a clean nested JSON format:

```json
{
    "18/07/2026": {
        "Food": [73, 120],
        "Stationary": [60]
    }
}
```

Each category holds a list of amounts, so multiple purchases in the same category on the same day are all recorded — nothing gets overwritten.

---

## Sample Session

```
do you want to see the Expences: no
Enter date in dd/mm/yyyy: 18/07/2026
Category (Entertainment, Food, Stationary, miscellaneous): Food
Enter the amount in INR: 150
Do you want to add more? (yes/no): no
Thanks!
Expenses saved successfully!
```

---

## Future Plans

- [ ] Show total spending per day
- [ ] Show total spending per category
- [ ] Set a monthly budget and alert when exceeded
- [ ] Filter expenses by category across all dates
- [ ] Export expenses to a CSV file
- [ ] Add a menu-driven interface for better navigation

---

## Author

**Anant Tripathi**
GitHub: [github.com/BuildingBasic19](https://github.com/BuildingBasic19)
LinkedIn: [linkedin.com/in/anant-tripathi1909](https://www.linkedin.com/in/anant-tripathi1909)
