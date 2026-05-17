import json
import customtkinter as ctk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import datetime
import pandas as pd
import os

USERS_FILE = 'C:/Users/Pranav/Files/Code/projects/Expensify/users.json'
EXPENSES_FILE = 'C:/Users/Pranav/Files/Code/projects/Expensify/expenses.json'

def load_json(file_name):
    try:
        with open(file_name, 'r') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_json(data, file_name):
    with open(file_name, 'w') as file:
        json.dump(data, file, indent=4)

def register_user(username, password):
    users = load_json(USERS_FILE)
    for user in users:
        if user['username'] == username:
            return False
    users.append({'username': username, 'password': password})
    save_json(users, USERS_FILE)
    return True

def login_user(username, password):
    users = load_json(USERS_FILE)
    for user in users:
        if user['username'] == username and user['password'] == password:
            return True
    return False

def add_expense(username, date, category, amount, description):
    expenses = load_json(EXPENSES_FILE)
    expense_id = len(expenses) + 1
    expenses.append({
        'id': expense_id,
        'username': username,
        'date': date,
        'category': category,
        'amount': amount,
        'description': description
    })
    save_json(expenses, EXPENSES_FILE)

def view_expenses(username):
    expenses = load_json(EXPENSES_FILE)
    user_expenses = [exp for exp in expenses if exp['username'] == username]
    return user_expenses

def export_to_excel(username):
    expenses = view_expenses(username)
    if expenses:
        df = pd.DataFrame(expenses)
        file_path = f"{username}_expenses.xlsx"
        df.to_excel(file_path, index=False)
        os.startfile(file_path)  # This will open the Excel file (works on Windows)
    else:
        messagebox.showinfo("Info", "No expenses to export.")


class ExpenseManagerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Expense Tracker")

        # Calculate the screen width and height
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        # Set window width and height (make it bigger)
        window_width = 1000
        window_height = 650

        # Calculate x and y coordinates for the Tkinter window to center it
        x = (screen_width // 2) - (window_width // 2)
        y = (screen_height // 2) - (window_height // 2)

        self.geometry(f"{window_width}x{window_height}+{x}+{y}")

        self.username = None

        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.pack(padx=20, pady=20, fill="both", expand=True)

        self.create_main_menu()


    def create_main_menu(self):
        self.clear_frame(self.main_frame)
        buttonfont = ctk.CTkFont(family="Lucida Sans", size=12)
        title = ctk.CTkFont(family="Lucida Sans", size=40, weight="bold")
        ctk.CTkLabel(self.main_frame, text="Expensify", font = title).pack(pady=100)
        ctk.CTkButton(self.main_frame, text="Register", command=self.show_register_frame, font=buttonfont).pack()
        ctk.CTkButton(self.main_frame, text="Login", command=self.show_login_frame, font=buttonfont).pack(pady=10)
        ctk.CTkButton(self.main_frame, text="Exit", command=self.quit, font=buttonfont).pack()
        
    def clear_frame(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()

    def show_register_frame(self):
        self.clear_frame(self.main_frame)
        ctk.CTkLabel(self.main_frame, text="Register").pack(pady=100)
        username_entry = ctk.CTkEntry(self.main_frame)
        username_entry.pack(pady=10)
        password_entry = ctk.CTkEntry(self.main_frame, show="*")
        password_entry.pack()
        ctk.CTkButton(self.main_frame, text="Register", command=lambda: self.register(username_entry.get(), password_entry.get())).pack(pady=10)
        ctk.CTkButton(self.main_frame, text="Back", command=self.create_main_menu).pack()

    def register(self, username, password):
        if register_user(username, password):
            messagebox.showinfo("Success", "Registration successful.")
            self.create_main_menu()
        else:
            messagebox.showerror("Error", "Username already exists.")

    def show_login_frame(self):
        self.clear_frame(self.main_frame)

        ctk.CTkLabel(self.main_frame, text="Login").pack(pady=100)
        username_entry = ctk.CTkEntry(self.main_frame)
        username_entry.pack(pady=10)
        password_entry = ctk.CTkEntry(self.main_frame, show="*")
        password_entry.pack()
        ctk.CTkButton(self.main_frame, text="Login", command=lambda: self.login(username_entry.get(), password_entry.get())).pack(pady=10)
        ctk.CTkButton(self.main_frame, text="Back", command=self.create_main_menu).pack()

    def login(self, username, password):
        if login_user(username, password):
            self.username = username
            self.show_user_frame()
        else:
            messagebox.showerror("Error", "Login failed.")

    def show_user_frame(self):
        self.clear_frame(self.main_frame)

        ctk.CTkLabel(self.main_frame, text="Dashboard").pack(pady=100)
        ctk.CTkButton(self.main_frame, text="Add Expense", command=self.show_add_expense_frame).pack()
        ctk.CTkButton(self.main_frame, text="View Expenses", command=self.show_view_expenses_frame).pack(pady=10)
        ctk.CTkButton(self.main_frame, text="View Expense Graph", command=self.show_expense_graph).pack()
        ctk.CTkButton(self.main_frame, text="Export to Excel", command=lambda: export_to_excel(self.username)).pack(pady=10)
        ctk.CTkButton(self.main_frame, text="Logout", command=self.logout).pack()



    def logout(self):
        self.username = None
        self.create_main_menu()

    def show_add_expense_frame(self):
        self.clear_frame(self.main_frame)

        ctk.CTkLabel(self.main_frame, text="Add Expense").pack(pady=80)
        ctk.CTkLabel(self.main_frame, text="Date (YYYY-MM-DD)").pack()
        date_entry = ctk.CTkEntry(self.main_frame)
        date_entry.pack()
        ctk.CTkLabel(self.main_frame, text="Category").pack()
        category_entry = ctk.CTkEntry(self.main_frame)
        category_entry.pack()
        ctk.CTkLabel(self.main_frame, text="Amount").pack()
        amount_entry = ctk.CTkEntry(self.main_frame)
        amount_entry.pack()
        ctk.CTkLabel(self.main_frame, text="Description").pack()
        description_entry = ctk.CTkEntry(self.main_frame)
        description_entry.pack()
        ctk.CTkButton(self.main_frame, text="Add", command=lambda: self.add_expense(date_entry.get(), category_entry.get(), amount_entry.get(), description_entry.get())).pack(pady=10)
        ctk.CTkButton(self.main_frame, text="Back", command=self.show_user_frame).pack()

    def add_expense(self, date, category, amount, description):
        try:
            amount = float(amount)
            add_expense(self.username, date, category, amount, description)
            messagebox.showinfo("Success", "Expense added.")
            self.show_user_frame()
        except ValueError:
            messagebox.showerror("Error", "Invalid amount.")

    def show_view_expenses_frame(self):
        self.clear_frame(self.main_frame)

        expenses = view_expenses(self.username)
        if expenses:
            # Create the Scrollable Frame widget
            scrollable_frame = ctk.CTkScrollableFrame(self.main_frame, width=500, height=550)
            scrollable_frame.pack(fill="both", expand=True, padx=20, pady=20)

            headers = ["ID", "Date", "Category", "Amount", "Description", "Actions"]
            for col, header in enumerate(headers):
                ctk.CTkLabel(scrollable_frame, text=header, width=100, anchor="w").grid(row=0, column=col, padx=5, pady=5)

            for row, expense in enumerate(expenses, start=1):
                ctk.CTkLabel(scrollable_frame, text=expense['id'], width=100, anchor="w").grid(row=row, column=0, padx=5, pady=5)
                ctk.CTkLabel(scrollable_frame, text=expense['date'], width=100, anchor="w").grid(row=row, column=1, padx=5, pady=5)
                ctk.CTkLabel(scrollable_frame, text=expense['category'], width=100, anchor="w").grid(row=row, column=2, padx=5, pady=5)
                ctk.CTkLabel(scrollable_frame, text=expense['amount'], width=100, anchor="w").grid(row=row, column=3, padx=5, pady=5)
                ctk.CTkLabel(scrollable_frame, text=expense['description'], width=100, anchor="w").grid(row=row, column=4, padx=5, pady=5)
                ctk.CTkButton(scrollable_frame, text="Edit", command=lambda e=expense: self.show_edit_expense_frame(e)).grid(row=row, column=5, padx=5, pady=5)
        else:
            ctk.CTkLabel(self.main_frame, text="No expenses found.", text_color='white').pack(pady=10)

        ctk.CTkButton(self.main_frame, text="Back", command=self.show_user_frame).pack(pady=10)

    def show_edit_expense_frame(self, expense):
        self.clear_frame(self.main_frame)

        ctk.CTkLabel(self.main_frame, text="Edit Expense").pack(pady=80)
        ctk.CTkLabel(self.main_frame, text="Date (YYYY-MM-DD)").pack()
        date_entry = ctk.CTkEntry(self.main_frame)
        date_entry.insert(0, expense['date'])
        date_entry.pack()
        ctk.CTkLabel(self.main_frame, text="Category").pack()
        category_entry = ctk.CTkEntry(self.main_frame)
        category_entry.insert(0, expense['category'])
        category_entry.pack()
        ctk.CTkLabel(self.main_frame, text="Amount").pack()
        amount_entry = ctk.CTkEntry(self.main_frame)
        amount_entry.insert(0, expense['amount'])
        amount_entry.pack()
        ctk.CTkLabel(self.main_frame, text="Description").pack()
        description_entry = ctk.CTkEntry(self.main_frame)
        description_entry.insert(0, expense['description'])
        description_entry.pack()
        ctk.CTkButton(self.main_frame, text="Update", command=lambda: self.update_expense(expense['id'], date_entry.get(), category_entry.get(), amount_entry.get(), description_entry.get())).pack(pady=10)
        ctk.CTkButton(self.main_frame, text="Back", command=self.show_view_expenses_frame).pack()

    def update_expense(self, expense_id, date, category, amount, description):
        try:
            amount = float(amount)
            expenses = load_json(EXPENSES_FILE)
            for expense in expenses:
                if expense['id'] == expense_id:
                    expense['date'] = date
                    expense['category'] = category
                    expense['amount'] = amount
                    expense['description'] = description
                    break
            save_json(expenses, EXPENSES_FILE)
            messagebox.showinfo("Success", "Expense updated.")
            self.show_view_expenses_frame()
        except ValueError:
            messagebox.showerror("Error", "Invalid amount.")

    def show_expense_graph(self):
        self.clear_frame(self.main_frame)

        expenses = view_expenses(self.username)
        if expenses:
            # Organize expenses by month
            monthly_expenses = {}
            for expense in expenses:
                date = datetime.datetime.strptime(expense['date'], '%Y-%m-%d')
                month = date.strftime('%Y-%m')
                if month not in monthly_expenses:
                    monthly_expenses[month] = 0
                monthly_expenses[month] += expense['amount']

            # Sort months
            sorted_months = sorted(monthly_expenses.keys())

            # Prepare data for plotting
            months = sorted_months
            amounts = [monthly_expenses[month] for month in sorted_months]

            # Plotting the graph
            fig, ax = plt.subplots()
            hex_color = '#2B2B2B'
            fig.patch.set_facecolor(hex_color)  # Set figure background color to black
            ax.set_facecolor(hex_color)
            ax.plot(months, amounts, marker='o', color='white')
            ax.set_xlabel('Month', color='white')
            ax.set_ylabel('Expenses', color='white')
            ax.set_title('Yearly Expenses', color='white')

        # Set tick parameters to white
            ax.tick_params(axis='x', colors='white')
            ax.tick_params(axis='y', colors='white')
            ax.grid(color='gray')

            # Create a canvas and add the plot to it
            canvas = FigureCanvasTkAgg(fig, master=self.main_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=20)
        else:
            ctk.CTkLabel(self.main_frame, text="No expenses found.", text_color='white').pack(pady=10)

        ctk.CTkButton(self.main_frame, text="Back", command=self.show_user_frame).pack(pady=10)

if __name__ == "__main__":
    app = ExpenseManagerApp()
    app.mainloop()