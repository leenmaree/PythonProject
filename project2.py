import tkinter as tk
from tkinter import simpledialog, messagebox, scrolledtext,Toplevel,Text
import os
from datetime import datetime ,date
from collections import defaultdict
import hashlib
# creating files as constants easier to work with
INVENTORY="inventory.txt"
SALES="sales.txt"
CUSTOMERS="customers.txt"
USERS="users.txt"
LOGS="logs.txt"
ERROR="error.txt"
EXPIRED = "expired.txt"
# removing expired medicines Automatically
today = date.today()
now=datetime.now()
# checks first if the file exist or not , if it does not it throws an exepction 
try: 
    with open(INVENTORY,'r') as file: #open the file 
        lines = file.readlines() #reads all the lines in the file and store them in the lines variable as a list 
    non_expired = [] # list of non-expired items 
    expired =[] # expired items
    expired_count = 0 # count of expired items
    expired_date = None
    for line in lines: #loop on every line in the file
        line = line.strip() #trims every space and newline
        if not line: #skips the line if its empty 
            continue 
        parts = line.split(',') #splits every line according to the comma
        for part in parts: #loop on every line 
            if ':' not in part: # handling if there is colon in the key-value part
                continue
            key,value = part.split(':',1) #splits every key-value according to the colon to store them in variables
            key = key.strip() #removes any space or newline
            value = value.strip()#removes any space or newline
            if key == "Expiry Date": #If the key is "Expiry Date", it parses the value as a date in the format YYYY-MM-DD, and stores it as a date object in expired_date.
                expired_date = datetime.strptime(value,"%Y-%m-%d").date()
        if expired_date is None or expired_date >= today: #checks if the expiry date is bigger than the todays date
            non_expired.append(line + '\n') #if it is,  append it into the list of the non_expired
        else:
            expired_count += 1 #increase the count
            expired.append(line +'\n') #append the expired into the expired list
    if expired_count > 0 : #if there was an expired item 
        with open (INVENTORY , "a") as file: # open with option write on the file 
            file.writelines(non_expired) #write the non expired on the file
        with open(EXPIRED,"a") as file : #open the file expired with option write 
            file.writelines(expired)  #after checking and everthing write them on the expired file         
except FileNotFoundError: #throws a message that the file is not found 
    messagebox.showerror("Error","Could not find the file")
#=================================================================================#
# creation of the main window
root = tk.Tk() #creates a tkinter root window , this is the main gui window
root.title("Pharmacy Management System")#the title of the application 
root.geometry("400x500") #the size of the window 

#Closes the entire GUI application.
def exit_app(): 
    root.destroy() #shuts down the entire application 
#inventory menu
def inventory_menu():
    invMen = tk.Toplevel() #inventory window
    invMen.title("Inventory Management") #title 
    invMen.geometry("400x300")#size

#creation of buttons for the inventory menu

    tk.Button(invMen, text="Add New Medicine", font=("Helvetica", 14), width=25, command=add_medicine).pack(pady=10)
    tk.Button(invMen, text="Update Medicine Details", font=("Helvetica", 14), width=25, command=update_medicine).pack(pady=10)
    tk.Button(invMen, text="Display Current Inventory", font=("Helvetica", 14), width=25, command=display_inventory).pack(pady=10)
#add medicine funcion 
def add_medicine():
    # Name input
    while True:
        name = simpledialog.askstring("Add Medicine", "Enter medicine name:")
        if name is None:
            return  # Cancelled by user
        valid, msg = checkDuplicateName(name)
        if not valid:
            messagebox.showerror("Error", msg)
            continue
        break

    # Quantity input
    while True:
        quantity = simpledialog.askstring("Add Medicine", "Enter quantity:")
        if quantity is None:
            return
        valid, msg = validateQuantity(quantity)
        if not valid:
            messagebox.showerror("Error", msg)
            continue
        break

    # Price input
    while True:
        price = simpledialog.askstring("Add Medicine", "Enter price:")
        if price is None:
            return
        valid, msg = validatePriceAndCost(price)
        if not valid:
            messagebox.showerror("Error", msg)
            continue
        break

    # Expiry date input
    while True:
        expiry_date = simpledialog.askstring("Add Medicine", "Enter expiry date (YYYY-MM-DD):")
        if expiry_date is None:
            return
        valid, msg = validateExpiryDate(expiry_date)
        if not valid:
            messagebox.showerror("Error", msg)
            continue
        break

    # Category input
    while True:
        category = simpledialog.askstring("Add Medicine", "Enter category:")
        if category is None:
            return
        valid, msg = checkDuplicateCategory(category)  # Make sure to define this validation function or adjust as needed
        if not valid:
            messagebox.showerror("Error", msg)
            continue
        break

    # Cost price input
    while True:
        costPrice = simpledialog.askstring("Add Medicine", "Enter cost price:")
        if costPrice is None:
            return
        valid, msg = validatePriceAndCost(costPrice)  # Define this validation function too
        if not valid:
            messagebox.showerror("Error", msg)
            continue
        break

    # Append to inventory.txt in exact format:
    try:
        with open('inventory.txt', 'a') as file:
            file.write(f"Name:{name},Quantity:{quantity},Price:{price},Expiry Date{expiry_date},Category:{category},Cost Price:{costPrice}\n")
    except Exception as e:
        messagebox.showerror("File Error", f"Failed to write to inventory.txt: {e}")
        return

    messagebox.showinfo("Success", f"Medicine '{name}' added successfully!")

#=============================================================================#

#the update function that can update quantity , price , cost price 
def update_medicine():
    name = simpledialog.askstring("Update Medicine", "Enter medicine name :")
    name= name.lower()
#updating 
    updated = False #flag
    newLines = []#store the updated lines to write it on the file later on 

    try:
        #searching for the name in the file
        with open(INVENTORY, "r") as f:
            for line in f: #for each line in the file
                if line.strip() == "":  #if the line is empty skip it 
                    continue
#splitting every line into 6 parts 
                parts = line.strip().split(",") #getting all the parts in the line
                try:
                    nameCheck = parts[0].split("Name:")[1]
                    quantity = parts[1].split("Quantity:")[1]
                    price = parts[2].split("Price:")[1]
                    expiry = parts[3].split("Expiry Date")[1]
                    category = parts[4].split("Category:")[1]
                    costPrice = parts[5].split("Cost Price:")[1]
        
                except Exception as e:
                    newLines.append(line)
                    continue
                tmpName=nameCheck
                nameCheck=nameCheck.lower()
                
                if nameCheck == name: # if the name of the item is found will display a menu 
                    choice = simpledialog.askstring(
                        "Update Field",
                        "What do you want to update?\n"
                        "1 - Quantity\n"
                        "2 - Price\n"
                        "3 - Cost Price\n"
                        "Enter 1, 2, or 3:"
                    )

                    if choice == "1":
                        while True:
                            newQuantiy = simpledialog.askstring("Update Quantity", f"Current: {quantity}\nEnter new quantity:")
                            valid, msg = validateQuantity(newQuantiy)
                            if valid:
                                quantity = newQuantiy
                                break
                            else:
                                messagebox.showerror("Error", msg)
                                error(f"Update quantity error: {msg}")

                    elif choice == "2":
                        while True:
                            newPrice = simpledialog.askstring("Update Price", f"Current: {price}\nEnter new price:")
                    
                            valid, msg = validatePriceAndCost(newPrice)
                            if valid:
                                price = newPrice
                                break
                            else:
                                messagebox.showerror("Error", msg)
                                error(f"Update price error: {msg}")

                    elif choice == "3":
                        while True:
                            newCost = simpledialog.askstring("Update Cost Price", f"Current: {costPrice}\nEnter new cost price:")
                        
                            valid, msg = validatePriceAndCost(newCost, "Cost Price")
                            if valid:
                                costPrice = newCost
                                break
                            else:
                                messagebox.showerror("Error", msg)
                                error(f"Update cost price error: {msg}")

                    else:
                        messagebox.showerror("Error", "Invalid choice.")
                        return

                    updatedLine = f"Name:{tmpName},Quantity:{quantity},Price:{price},Expiry Date{expiry},Category:{category},Cost Price:{costPrice}\n"
                    newLines.append(updatedLine)
                    updated = True
                else:
                    newLines.append(line)

        if updated:
            with open(INVENTORY, "w") as f:
                f.writelines(newLines)
            messagebox.showinfo("Success", f"Medicine '{name}' updated successfully.")
        else:
            messagebox.showwarning("Not Found", f"Medicine '{name}' not found.")
            error(f"Update failed: {name} not found in inventory.")

    except FileNotFoundError:
        messagebox.showerror("Error", "Inventory file not found.")
        error("Inventory file missing during update.")
#==================================================================#
def display_inventory():
    try:
        with open(INVENTORY, "r") as file:
            lines = file.readlines() 

        window = tk.Toplevel()
        window.title("Inventory (List View)")

        listbox = tk.Listbox(window, width=100, height=25)
        listbox.pack(padx=10, pady=10)

        for line in lines:
            if line.strip():  # Skip empty lines
                listbox.insert(tk.END, line.strip())

    except FileNotFoundError:
        messagebox.showerror("Error", "Inventory file not found.")
#=========================================================================#
def topk():
   names = []
   with open('inventory.txt', 'r') as f:
    for line in f:
        line = line.strip()
        fields = line.split(',')
        
        name = fields[0]
        if name.startswith("Name:"):
            Name = name.split(':')[1]
            names.append(Name)
   total = {}
   for name in names:
    total[name] = 0


   with open(SALES, 'r') as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        parts = line.split(',')

        namee = ""
        quantity = 0

        for part in parts:
            if part.startswith("Medicine:"):
                namee = part.split(":")[1]
            elif part.startswith("Quantity:"):
                quantity = int(part.split(":")[1])

        if namee in total:
            total[namee] += quantity


    sortedMeds = sorted(total.items(), key=lambda x: x[1], reverse=True)


    k = simpledialog.askstring("Top k medicines", "Enter the value k:")
    k = int(k)

   
    window = tk.Toplevel()
    window.title("Top k medicines")
    listbox = tk.Listbox(window, width=50, height=25)
    listbox.pack(padx=10, pady=10)

   
    for i, (name, quantity) in enumerate(sortedMeds[:k]):
        line = f"{i + 1}. {name} : {quantity} units"
        listbox.insert(tk.END, line)


#=========================================================================#

#Report menu
def report_menu():
    rep_win = tk.Toplevel() #Reporting window 
    rep_win.title("Reporting")
    rep_win.geometry("400x300")

#creation of buttons for the report menu

    tk.Button(rep_win, text="Display low-stock medicines", font=("Helvetica", 14), width=25, command=display_low_stock).pack(pady=10)
    tk.Button(rep_win, text="List expired medicines", font=("Helvetica", 14), width=25, command=List_expired_medicines).pack(pady=10)
    tk.Button(rep_win, text="Generate sales reports", font=("Helvetica", 14), width=25, command=Generate_sales_reports).pack(pady=10)
    tk.Button(rep_win, text="Sales Analysis", font=("Helvetica", 14), width=25, command=Analyze_sales).pack(pady=10)
    tk.Button(rep_win, text="Profit Clculation", font=("Helvetica", 14), width=25, command=Profit_Calculation).pack(pady=10)
    tk.Button(rep_win, text="Display top k medicines", font=("Helvetica", 14), width=25, command=topk).pack(pady=10)
#===========================================================================================#
#Search menu
def search_menu():
    search_win = tk.Toplevel() #Reporting window 
    search_win.title("Searching")
    search_win.geometry("400x150")
#creation of buttons for the search menu
    tk.Button(search_win, text="Search medicines", font=("Helvetica", 14), width=25, command=Search_medicines).pack(pady=10)
    tk.Button(search_win, text="View customer history", font=("Helvetica", 14), width=25, command=viewPurchaseHistory).pack(pady=10)
#================================================================================================#
def viewPurchaseHistory():
    name = simpledialog.askstring("Search for a customer's name", "Enter the customer's name:")

    linesFound = []

    with open(CUSTOMERS, 'r') as file:
        for line in file:
            if f"Customer's name:{name}" in line:
                linesFound.append(line.strip())

    if not linesFound:
        messagebox.showinfo("Not Found", f"No purchase history found for {name}.")
        return

    window = tk.Toplevel()
    window.title(f"{name}'s Purchase History")
    listbox = tk.Listbox(window, width=100, height=25)
    listbox.pack(padx=10, pady=10)

    for line in linesFound:
        listbox.insert(tk.END, line)
#==================================================================#
#===========================================================#
                  #validation functions#
#===========================================================#

 #helper function 
def error(msg): # this function is to track any error that might happen 
    with open(ERROR, "a") as f: #opens the file as append 
        f.write(msg + "\n") # append the right msg from any error that may occur
#===================================================================#
#validation of price and cost 
def validatePriceAndCost(value):
    try:
        val = float(value) #for better implemnation type casting the value as a float
        if val < 0: # if the value of the price and the cost is negative
            msg = f" cannot be negative." #formats the variable name as a  string 
            error(msg)#appends the error message into the file error
            return False,msg # terminate the function and returns false as a boolean function 
        return True, "" # terminate the fucntion and returns true if its all good 
    except ValueError: #execption 
        msg = f" must be a valid number." #if the price or the cost werenot numbers it throws an error message too 
        error(msg)
        return False, msg
#========================================================================#
#validation of the date
def validateExpiryDate(date):
    try:
        datetime.strptime(date, "%Y-%m-%d") #if the date was written in this format 
        return True, "" 
    except ValueError:
        msg = "Expiry date must be in YYYY-MM-DD format."
        error(msg)
        return False, msg
#========================================================================#
#validation of the name and the category
def checkDuplicateName(name):
    try:
        with open(INVENTORY, "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) >= 6:
                    nameCheck = parts[0].split(":", 1)[1].strip().lower()
                   
                    if nameCheck == name.lower():
                        msg = f"Duplicate entry found for medicine '{name}'."
                        error(msg)
                        return False, msg
        return True, ""
    except FileNotFoundError:
        return True, ""
#========================================================================#
def checkDuplicateCategory(category):
    try:
        with open(INVENTORY, "r") as f: #read from the file
            for line in f:
                parts = line.strip().split(",") #store every part of the line in the parts list 
                if len(parts) >= 6: 
                    categoryCheck = parts[4].split(":",1)[1]
                    if  categoryCheck.lower() == category.lower():
                        msg = f"Duplicate entry found for medicine category '{category}'."
                        error(msg)
                        return False, msg        
        return True, ""
    except FileNotFoundError:
        return True, ""
#========================================================================#
#validate quantity 
def validateQuantity(value):
    if not value.isdigit(): #if the quantity was not a number 
        msg = "Quantity must be a non-negative integer."
        error(msg)
        return False, msg
    if int(value) < 0:
        msg = "Quantity cannot be negative."
        error(msg)
        return False, msg
    return True, ""
#==================================================================#
def display_low_stock():#display medicines which is low stock
    messagebox.showinfo("Display Low Stock Medicines", "Display Low Stock Medicines functionality will be here.")
    while True:
        stock = simpledialog.askinteger("Low Stock", "Enter the edge of low stock:")
        if not stock:
            messagebox.showerror("Error", "Edge of low stock cannot be empty.")
            continue
        break
    medicines = []
    try: 
        with open(INVENTORY,'r') as file:
            for line in file:
                line = line.strip() #to remove any whitespace
                medicine = {}
                parts = line.split(',')
                for part in parts:
                    if ':' not in part:
                        continue
                    key,value = part.split(':',1)
                    key = key.strip()
                    value = value.strip()

                    if key == "Quantity":
                        medicine [key] = int(value)
                    elif key in ["Price" , "Cost Price"]:
                        medicine [key] = float(value)
                    elif key == "Expiry Date":
                        medicine[key] = datetime.strptime(value,"%Y-%m-%d").date()
                    else :
                        medicine[key] = value
                medicines.append(medicine)
    except FileNotFoundError:
        messagebox.showerror("Error","Could not find the file")
    except Exception as e:
         messagebox.showerror("Error","Could not read the file")
    window = tk.Toplevel()
    window.title("Sales Report (List View)")
    listbox = tk.Listbox(window, width=100, height=25)
    listbox.pack(padx=10, pady=10)
    found = False
    for med in medicines:
        if med["Quantity"] < stock:
            listbox.insert(tk.END, med)
            found = True
    if not found:
        messagebox.showinfo("Low Stock Medicines", "No low stock items found.")
#========================================================================#
def List_expired_medicines():
    window = tk.Toplevel()
    window.title(" Report (List View)")
    listbox = tk.Listbox(window, width=100, height=25)
    listbox.pack(padx=10, pady=10)
    try:
        with open (EXPIRED , 'r') as file:
            for line in file:
                listbox.insert(tk.END, line)
    except FileNotFoundError:
        messagebox.showerror("Error","Could not read the file")
#========================================================================#
def Search_medicines():
    messagebox.showinfo("Search Medicines", "Search Medicines functionality will be here.")
    search2_win = tk.Toplevel() #Searching window 
    search2_win.title("Searching")
    search2_win.geometry("400x200")
    tk.Label(search2_win, text="Search for Medicine By:", font=("Helvetica", 14)).pack(pady=10)
    tk.Button(search2_win, text="Name", font=("Helvetica", 14), width=25, command=Search_by_name).pack(pady=10)
    tk.Button(search2_win, text="Category", font=("Helvetica", 14), width=25, command=Search_by_category).pack(pady=10)
#========================================================================#
def Search_by_name():
    search_name = simpledialog.askstring("Search by name","Please enter the medicine name:")
    search_name=search_name.lower()
    ok=False
    tmpLine=""
    with open (INVENTORY , 'r') as file:
        for line in file:
            line = line.strip() 
            parts = line.split(',')
            for part in parts:
                if ':' not in part:
                    continue
                key,value = part.split(':',1)
                key = key.strip()
                value = value.strip()
                if key == "Name":
                    value=value.lower()
                    if value == search_name:
                       ok=True
                       tmpLine=line
                       break
    if ok:
         messagebox.showinfo(f"Medicine you looking for:", tmpLine)
        
    else:
        msg=f"The medicine with name {search_name} was not found"
        messagebox.showinfo("Error",msg)
 #========================================================================#   
def Search_by_category():
    search_category = simpledialog.askstring("Search by category","Please enter the medicine category:")
    search_category=search_category.lower()
    ok=False
    tmpLine=""
    with open (INVENTORY , 'r') as file:
        for line in file:
            line = line.strip() 
            parts = line.split(',')
            for part in parts:
                if ':' not in part:
                    continue
                key,value = part.split(':',1)
                key = key.strip()
                value = value.strip()
                if key == "Category":
                    value=value.lower()
                    if value == search_category:
                        ok=True
                        tmpLine=line
                        break
        if ok:
                    messagebox.showinfo(f"Medicine you looking for:", tmpLine)
                   
        else:
                    msg=f"The medicine with category {search_category} was not found"
                    messagebox.showinfo("Error",msg)
                    
 #========================================================================#                   
def processSales():
    custName =simpledialog.askstring("Process sales", "Enter customer's name:")
    custPhone =simpledialog.askstring("Process sales", "Enter customer's phone:")
    name = simpledialog.askstring("Process sales", "Enter medicine name :")
    name= name.lower()
#updating 
    updated = False #flag
    newLines = []#store the updated lines to write it on the file later on 
    tmpName = ""
    newQuantiy = 0
    cost = 0.0
    try:
        #searching for the name in the file
        with open(INVENTORY, "r") as f:
            for line in f: #for each line in the file
                if line.strip() == "":  #if the line is empty skip it 
                    continue
#splitting every line into 6 parts 
                parts = line.strip().split(",") #getting all the parts in the line
                try:
                    nameCheck = parts[0].split("Name:")[1]
                    quantity = parts[1].split("Quantity:")[1]
                    price = parts[2].split("Price:")[1]
                    expiry = parts[3].split("Expiry Date")[1]
                    category = parts[4].split("Category:")[1]
                    costPrice = parts[5].split("Cost Price:")[1]
        
                except Exception as e:
                    newLines.append(line)
                    continue
                tmpNameLocal = nameCheck
                nameCheck = nameCheck.lower()
                if nameCheck == name: 
                    while True:
                            newQuantiyIn = simpledialog.askstring("Update Quantity", f"Current: {quantity}\nEnter new quantity:")
                            ok=False
                            valid, msg = validateQuantity(newQuantiyIn)
                            if valid:
                                ok=True
                                break
                            if ok:
                             if int(newQuantiyIn) >int(quantity):
                              messagebox.showerror("Error", f"Only {quantity} in stock.")
                              return

                            else:
                             messagebox.showerror("Error", msg)
                            error(f"Purchase quantity error: {msg}")
                    quantity = int(quantity)
                    newQuantiy = int(newQuantiyIn)
                    quantity -= newQuantiy
                    price = float(price)
                    cost = price * newQuantiy
                    tmpName = tmpNameLocal
                    updatedLine = f"Name:{tmpName},Quantity:{quantity},Price:{price},Expiry Date{expiry},Category:{category},Cost Price:{costPrice}\n"
                    newLines.append(updatedLine)
                    updated = True
                else:
                        newLines.append(line)
        if updated:
            with open(INVENTORY, "w") as f:
                f.writelines(newLines)
                with open(CUSTOMERS, "a") as file:
                        file.write(f"Customer's name:{custName},Customer's phone: {custPhone},Medicine Name:{tmpName},Quantity:{newQuantiy},Cost:{cost}\n")
                        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                with open(SALES, "a") as file:
                    file.write(f"{now},Name:{custName},Phone:{custPhone},Medicine:{tmpName},Quantity:{newQuantiy},Price:{price},Cost:{cost:.2f}\n")
                    receipt = (
                        f"--- Receipt ---\n"
                        f"Customer: {custName}\n"
                        f"Phone: {custPhone}\n"
                        f"Date: {now}\n"
                        f"Medicine: {tmpName}\n"
                        f"Quantity: {newQuantiy}\n"
                        f"Price: {price} each\n"
                        f"Total: {cost:.2f}\n"
                        f"------------------"
                    )
                    show_receipt(receipt)
            messagebox.showinfo("Success", f" Purchasing Medicine '{name}' with Quantity {newQuantiy} done successflly.")
        else:
            messagebox.showwarning("Not Found", f"Medicine '{name}' not found.")
            error(f"Purchase failed: {name} not found in inventory.")

    except FileNotFoundError:
        messagebox.showerror("Error", "Inventory file not found.")
        error("Inventory file missing during proccesing sales.")
#========================================================================#               
def show_receipt(receipt):
    win = Toplevel()
    win.title("Receipt")
    t = Text(win, height=15, width=50)
    t.insert("1.0", receipt)
    t.config(state="disabled")
    t.pack(padx=10, pady=10)
#========================================================================#
def Generate_sales_reports():
    messagebox.showinfo("Sales Report", "Generating sales report functionality will be here.")
    window = tk.Toplevel()
    window.title("Sales Report (List View)")
    listbox = tk.Listbox(window, width=100, height=25)
    listbox.pack(padx=10, pady=10)
    while True:
        began_date = simpledialog.askstring("Sales Report", "Enter the beganing date:")
        if began_date is None:
            return
        valid, msg = validateExpiryDate(began_date)
        if not valid:
            messagebox.showerror("Error", msg)
            continue
        break
    while True:
        end_date = simpledialog.askstring("Sales Report", "Enter the ending date:")
        if end_date is None:
            return
        valid, msg = validateExpiryDate(end_date)
        if not valid:
            messagebox.showerror("Error", msg)
            continue
        break
    with open(SALES , 'r') as file:
        try:
            for line in file:
                line = line.strip()
                tmpDate = line.split(' ')[0]#To take the first string after spliting                
                if tmpDate > began_date and tmpDate < end_date:
                    listbox.insert(tk.END, line)
        except FileNotFoundError:
            messagebox.showerror("Error", "Inventory file not found.")
#========================================================================#
#Analize sales (monthly, quarterly, yearly)
def Analyze_sales():
    choice = simpledialog.askstring(
        "Analyze sales",
        "What kind of analysis do you want?\n"
        "1 - Yearly\n"
        "2 - Monthly\n"
        "3 - Quarterly\n"
        "Enter 1, 2, or 3:"
    )
    period = "yearly" if choice == "1" else "monthly" if choice == "2" else "quarterly"
    trends = defaultdict(float)
    try:
        with open(SALES, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    dateL = line.split(",")[0].strip()
                    saleDate = datetime.strptime(dateL, "%Y-%m-%d %H:%M:%S")
                    fields = {kv.split(":")[0].strip(): kv.split(":")[1].strip() for kv in line.split(",") if ":" in kv}
                    price = float(fields.get("Price", 0))
                    quantity = int(fields.get("Quantity", 1))
                    total = price * quantity
                    if period == "yearly":
                        key = str(saleDate.year)
                    elif period == "monthly":
                        key = saleDate.strftime("%Y-%m")
                    else: 
                        quarter = (saleDate.month - 1) // 3 + 1
                        key = f"{saleDate.year} Q{quarter}"
                    trends[key] += total
                except Exception:
                    continue 
#========================================================================# 
        if not trends:
            messagebox.showinfo("No Data", "No sales data available.")
            return
        window = tk.Toplevel()
        window.title(f"Sales Trends ({period.capitalize()})")
        listbox = tk.Listbox(window, width=50, height=25)
        listbox.pack(padx=10, pady=10)
        for period in sorted(trends):
            listbox.insert(tk.END, f"{period} : ${trends[period]:.2f}")
    except FileNotFoundError:
        messagebox.showerror("File Not Found", "sales.txt was not found.")
#========================================================================#
def get_medicine_profit(medicine_name): 
        cost_price = 0.0
        with open(INVENTORY, "r") as inv_file:
            for line in inv_file:
                parts = line.strip().split(",")
                med_data = {}
                for part in parts:
                    if ":" in part:
                        key, value = part.split(":", 1)
                        med_data[key.strip().lower()] = value.strip()
                name = med_data.get("name")
                if name == medicine_name:
                    cost_price = float(med_data.get("cost_price", 0.0))
                    break  
        total_profit = 0.0
        with open(SALES, "r") as sales_file:
            for line in sales_file:
                if f"Medicine:{medicine_name}" in line:
                    parts = line.strip().split(",")
                    quantity = 0
                    price = 0.0
                    for part in parts:
                        if part.startswith("Quantity:"):
                            quantity = int(part.split(":", 1)[1].strip())
                        elif part.startswith("Price:"):
                            price = float(part.split(":", 1)[1].strip())
                    profit = (price - cost_price) * quantity
                    total_profit += profit
        return total_profit
#========================================================================#
def Profit_Calculation():
    choice = simpledialog.askstring(
        "Profit calculations",
        "Choose one of these two\n"
        "1 -Medicine profit\n"
        "2 -All profits in a defined perid\n"
    )
    if int(choice)==1:
            name = simpledialog.askstring("Profit calculation", "Enter the name of the medicine:")
            win = tk.Toplevel()
            win.title("Total profit of medicine {name}")
            totalProfit=get_medicine_profit(name)
            label = tk.Label(win, text=f"Total Profit: {totalProfit:.2f} USD", font=("Arial", 14))
            label.pack(padx=20, pady=20)
    else:
        inven = {}
        with open(INVENTORY, "r") as inv_file:
            for line in inv_file:
                parts = line.strip().split(",")
                medData = {}
                for part in parts:
                    if ":" in part:
                        key, value = part.split(":", 1)
                        medData[key.strip().lower()] = value.strip()
                name = medData.get("name")
                cost_price = float(medData.get("cost_price", 0.0))
                if name:
                    inven[name] = cost_price
        total_profit = 0.0
        with open(SALES, "r") as sales_file:
            for line in sales_file:
                parts = line.strip().split(",")
                med_name = ""
                quantity = 0
                price = 0.0
                for part in parts:
                    if part.startswith("Medicine:"):
                        med_name = part.split(":", 1)[1].strip()
                    elif part.startswith("Quantity:"):
                        quantity = int(part.split(":", 1)[1].strip())
                    elif part.startswith("Price:"):
                        price = float(part.split(":", 1)[1].strip())
                if med_name:
                    cost = inven.get(med_name, 0.0)
                    profit = (price - cost) * quantity
                    total_profit += profit
        win = tk.Toplevel()
        win.title("Total Profit")
        label = tk.Label(win, text=f"💰 Total Profit: {total_profit:.2f} USD", font=("Arial", 14))
        label.pack(padx=20, pady=20)
#========================================================================#
def delete_medicine(username, role):
    med_name = simpledialog.askstring("Delete Medicine", "Enter the medicine name to delete:")
    med_name = med_name.strip().lower()
    found = False
    try:
        with open(INVENTORY, "r") as file:
            lines = file.readlines()
        with open(INVENTORY, "w") as file:
            for line in lines:
                name = line.strip().split(",")[0].lower()
                if name == med_name and not found:
                    found = True
                    # log_action(username, role, f"Deleted medicine: {med_name}")
                    continue  # Skip the line (delete it)
                file.write(line)
        if found:
            messagebox.showinfo("Success", f"Medicine '{med_name}' deleted successfully.")
            with open (LOGS,"a")as f:
                f.write(f"{now}, Medicine deleteted\n")
        else:
            messagebox.showwarning("Not Found", f"Medicine '{med_name}' not found in inventory.")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")
#========================================================================#
def display_logs():
    try:
        with open(LOGS, "r") as file:
            lines = file.readlines() 
        window = tk.Toplevel()
        window.title("Logs")
        listbox = tk.Listbox(window, width=100, height=25)
        listbox.pack(padx=10, pady=10)

        for line in lines:
            if line.strip():  # Skip empty lines
                listbox.insert(tk.END, line.strip())
    except FileNotFoundError:
        messagebox.showerror("Error", "Logs file not found.")
#========================================================================#
#creation of buttons for the main menu    
tk.Label(root, text="Main Menu", font=("Helvetica", 17, "bold")).pack(pady=10)
tk.Button(root, text="Inventory", width=20, font=("Helvetica", 15, "bold"), command=inventory_menu).pack(pady=5)
tk.Button(root, text="Sales", width=20, font=("Helvetica", 15, "bold"), command=processSales).pack(pady=5)
tk.Button(root, text="Search", width=20, font=("Helvetica", 15, "bold"), command=search_menu).pack(pady=5)
tk.Button(root, text="Report", width=20, font=("Helvetica", 15, "bold"), command=report_menu).pack(pady=5)
tk.Button(root, text="Exit", width=20, font=("Helvetica", 15, "bold"), fg="red", command=exit_app).pack(pady=5)
root.mainloop() 
#========================================================================#
# Welcome Window
# Hashing passwords
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
#========================================================================#
# Logging actions
def log_action(username, role, action):
    with open(LOGS, "a") as file:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{timestamp} | {username} | {role} | {action}\n")
#========================================================================#
def welcome_window():
    welcome = tk.Tk()
    welcome.title("Welcome")
    welcome.geometry("400x400")
    label = tk.Label(welcome, text="Welcome to PMS", font=("Helvetica", 20))
    label.pack(pady=30)
    next_button = tk.Button(welcome, text="Next", command=lambda: [welcome.destroy(), login_window()])
    next_button.pack()
    welcome.mainloop()
#========================================================================#
# Login Window
def login_window():
    login = tk.Tk()
    login.title("Login")
    login.geometry("350x250")
    tk.Label(login, text="Username").pack()
    username_entry = tk.Entry(login)
    username_entry.pack()
    tk.Label(login, text="Password").pack()
    password_entry = tk.Entry(login, show="*")
    password_entry.pack()
    #========================================================================#

    def authenticate():
        username = username_entry.get()
        password = hash_password(password_entry.get())
        try:
            with open(USERS, "r") as file:
                for line in file:
                    stored_username, stored_password, role = line.strip().split(",")
                    if username == stored_username and password == stored_password:
                        log_action(username, role, "Login successful")
                        messagebox.showinfo("Login", f"Welcome {role.capitalize()} {username}")
                        login.destroy()

                        if role == "admin":
                         while True:
                            choice = simpledialog.askstring(
                                "Admin Menu",
                                "Choose an action:\n"
                                "1 - Add medicine\n"
                                "2 - Delete medicine\n"
                                "3 - Update medicine\n"
                                "4 - View logs\n"
                                "5 - Report\n"
                                "6 - Logout"
                            )

                            if choice == "1":
                                add_medicine()
                            elif choice == "2":
                                delete_medicine()
                            elif choice == "3":
                                update_medicine()
                            elif choice == "4":
                                display_logs()
                            elif choice == "5":
                                report_menu()
                                log_action(username, role, "Report generated")
                            elif choice == "6" or choice is None:
                                log_action(username, role, "Logout")
                                break
                            else:
                                messagebox.showerror("Invalid Input", "Please choose a valid option.")

                    else:  # Pharmacist
                        while True:
                            choice = simpledialog.askstring(
                                "Pharmacist Menu",
                                "Choose an action:\n"
                                "1 - View inventory\n"
                                "2 - Process sales\n"
                                "3 - Logout"
                            )

                            if choice == "1":
                                display_inventory()
                            elif choice == "2":
                                processSales()
                            elif choice == "3" or choice is None:
                                log_action(username, role, "Logout")
                                break
                            else:
                                messagebox.showerror("Invalid Input", "Please choose a valid option.")
                        return
            messagebox.showerror("Login Failed", "Invalid username or password")
        except Exception as e:
            messagebox.showerror("Error", f"Something went wrong!\n{e}")

    tk.Button(login, text="Login", command=authenticate).pack(pady=10)
    login.mainloop()
 #========================================================================#
welcome_window()