===========================================
    Pharmacy Management System (PMS)
===========================================

 Description:
----------------
[Efficient pharmacy operations require accurate tracking of inventory, sales, and customer data. 
Automating these tasks using Python reduces human error and enhances user experience through an interactive interface. 
This assignment involves designing and implementing a Pharmacy Management System (PMS) using Python and text-based data storage]

 Authors:
--------------
- Name 1 – [Leen Maree]
- Name 2 – [Sarah Jack]
Course: [ENCS3130 Linux Laboratory]
University: [Birzeit University]
Semester: [Second Semester, 2024/2025]

 Project Files:
------------------
- [PMS.py]         → [Python file that is a part of the Pharmacy Management System (PMS) project. It handles operations like inventory control, sales processing, reporting and analytics, customer tracking, search functionality, and user authentication with activity logging]
- [inventory.txt]  → [Stores medicine details: name, quantity, price, expiry date, category,Cost Price]
- [sales.txt]      → [Stores sales transactions: date,customer's name, medicine name, quantity, price, Cost]
- [customers.txt]  → [Stores sales transactions: date, medicine name, quantity, total price]
- [exipred.txt]    → [Stores the exipred medicines]
- [users.txt]      → [has the login credentials — username, password, role]
- [error.txt]      → [Logs errors and invalid operations]
- [logs.txt]       → [Logs errors and invalid operations]
- [README.txt]     → This documentation file


 Project Functions:
------------------
-[exit_app] → [shuts down the entire application]
-[inventory_menu] → [display inventory operations in window]
-[add_medicine] → [adding new medicine to the inventory file]
-[update_medicine] → [updating medicine's quantity , price , cost price]
-[display_inventory ] → [display the inventory file in ListBox]
-[topk] → [displat the top k medicines in ListBox]
-[report_menu] → [display report operations in window]
-[search_menu] → [display search operations in window]
-[viewPurchaseHistory] → [shows purchase history (sales operations that the purchase do it)]
-[error] → [track any error that might happen]
-[validatePriceAndCost] → [checks if the user enter a valid price or cost]
-[validateExpiryDate] → [checks if the user enter a valid date]
-[checkDuplicateName] → [check if the name if medicine is already exist (avoid duplication)]
-[checkDuplicateCategory] → [check if the category if medicine is already exist (avoid duplication)]
-[validateQuantity] → [checks if the user enter a valid quantity]
-[display_low_stock] → [display the low stock medicine by an edge entering by the user]
-[List_expired_medicines] → [display the expired medicine which stored in the expired file]
-[Search_medicines] → [open window to change the user between searching by name or category]
-[Search_by_name] → [searching for a medicine by its name]
-[Search_by_category] → [searching for a medicine by its category]
-[processSales] → [making the sale operation]
-[show_receipt] → [show the recipt resulting from the sale operation]
-[Generate_sales_reports] → [Generates sales reports for a given period]
-[Analyze_sales] → [alyzes sales over defined periods (monthly, quarterly, yearly) and displayit in ListBox]
-[get_medicine_profit] → [calculate the profit of the medicine]
-[Profit_Calculation] → [List a menu to choose which profite you need (for a medicine/total profit) and calculates the choice]
-[delete_medicine] → [deleting medicine by its name]
-[display_logs] → [display the logs file in ListBox]
-[hash_password] → [Hashing passwords]
-[log_action]  → [making the logging actions]
-[ welcome_window] → [open a window to welcome user]
-[login_window] → [open a window to start entering to the system as user]

 Technologies Used:
----------------------
- Programming Language: [Python]
- Compiler/Interpreter: [CPython]
- OS/Platform: [MAC -> Leen / windows -> Sarah]

 How to Compile and Run:
---------------------------
1. Open any workspace thet supports python (VS code for example)
2. Open PMS.py file 
3. Run the program by clicking the run button

Usage Instructions:
-----------------------
[Explain how the program works, what the user should input, and what the expected output is.]

Data Handling:
------------------
[The data is stored by redirecting it to .txt files 
and loaded by reading and parsing the contents of these files using standard file I/O operations in Python. ]