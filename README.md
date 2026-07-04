# 💰 Personal Expense Analyzer

A Python-based command-line application that reads expense data from a CSV file and provides useful insights into spending habits. The program analyzes monthly expenses, category-wise spending, highest expense areas, month-to-month changes, and budget usage. It also generates visual charts using Matplotlib.

## ✨ Features

* Calculate total spending
* View monthly spending
* Analyze spending by category
* Identify highest expense areas
* Display top individual expenses
* Compare month-to-month spending changes
* Check monthly budget limits
* Generate budget warnings
* Create spending charts using Matplotlib
* Handle large CSV datasets

## 🛠️ Technologies Used

* Python
* Pandas
* Matplotlib
* CSV

## 📁 Project Structure

```text
personal-expense-analyzer/
│
├── data/
│   └── sample_expenses.csv
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## 📊 Dataset

The project uses a CSV file containing 1,000 sample expense records.

The dataset includes the following columns:

* `expense_id` — Unique ID for each expense
* `date` — Date of the transaction
* `category` — Expense category
* `description` — Description of the expense
* `amount` — Amount spent
* `payment_method` — Method of payment
* `expense_type` — Need or want
* `notes` — Additional information about the expense

Example:

```csv
expense_id,date,category,description,amount,payment_method,expense_type,notes
244,2023-01-01,Transport,Bus,100,UPI,Want,
972,2023-01-02,Travel,Train Ticket,19880,Credit Card,Need,One-time purchase
73,2023-01-05,Health,Pharmacy,3910,Debit Card,Need,One-time purchase
```

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR-REPOSITORY-URL
```

### 2. Open the project folder

```bash
cd personal-expense-analyzer
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the program

```bash
python main.py
```

## 📋 Program Menu

When the program starts, the following menu is displayed:

```text
==================================================
       PERSONAL EXPENSE ANALYZER
==================================================
1. View total spending
2. View monthly spending
3. View spending by category
4. View highest expense areas
5. View month-to-month changes
6. Check budget warnings
7. Generate charts
8. Exit
==================================================
```

## 📈 Visualizations

The program uses Matplotlib to generate:

* A horizontal bar chart showing spending by category
* A line chart showing monthly spending trends

## ⚠️ Budget Warnings

The program allows users to enter a monthly budget and provides three types of budget status:

* 🟢 Within budget
* 🟡 80% or more of the budget used
* 🔴 Budget exceeded

## 🧠 Concepts Practiced

This project demonstrates the use of:

* Python functions
* Loops and conditional statements
* Exception handling
* File handling
* CSV data processing
* Pandas DataFrames
* Data grouping and aggregation
* Percentage calculations
* Matplotlib data visualization

## 🔮 Future Improvements

* Add payment method analysis
* Add needs vs wants analysis
* Export analysis reports
* Allow users to add new expenses
* Add category-specific budgets
* Add more visualizations
* Build a graphical user interface
* Store expense data in a database

## 📄 License

This project is open source and available for educational purposes.

## 👤 Author

Created as part of my Python and data analysis learning journey.
