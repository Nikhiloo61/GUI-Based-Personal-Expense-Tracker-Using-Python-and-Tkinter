import os
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from tkcalendar import DateEntry

expenses = []
filename = "expenses.txt"
categories = ["Food", "Transport", "Shopping", "Bills", "Entertainment", "Other"]

# Load existing data
def load_expenses():
    global expenses
    expenses = []
    if os.path.exists(filename):
        with open(filename, "r") as f:
            for line in f:
                date, category, desc, amount = line.strip().split("|")
                expenses.append({"date": date, "category": category, "desc": desc, "amount": float(amount)})

# Save all data
def save_expenses():
    with open(filename, "w") as f:
        for e in expenses:
            f.write(f"{e['date']}|{e['category']}|{e['desc']}|{e['amount']}\n")

# Add expense
def add_expense():
    def submit():
        date = date_entry.get()
        category = category_var.get()
        desc = desc_entry.get() or "No description"
        try:
            amount = float(amount_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Invalid amount!")
            return
        expenses.append({"date": date, "category": category, "desc": desc, "amount": amount})
        save_expenses()
        messagebox.showinfo("Success", "Expense added!")
        add_window.destroy()

    add_window = tk.Toplevel(root)
    add_window.title("Add Expense")
    add_window.geometry("300x400")

    tk.Label(add_window, text="Date (DD/MM/YYYY):").pack(pady=5)
    date_entry = DateEntry(add_window, date_pattern='dd/mm/yyyy')
    date_entry.pack(pady=5)

    tk.Label(add_window, text="Category:").pack(pady=5)
    category_var = tk.StringVar()
    category_menu = ttk.Combobox(add_window, textvariable=category_var, values=categories, state="readonly")
    category_menu.pack(pady=5)
    category_menu.current(0)

    tk.Label(add_window, text="Description:").pack(pady=5)
    desc_entry = tk.Entry(add_window)
    desc_entry.pack(pady=5)

    tk.Label(add_window, text="Amount (₹):").pack(pady=5)
    amount_entry = tk.Entry(add_window)
    amount_entry.pack(pady=5)

    tk.Button(add_window, text="Add", command=submit).pack(pady=10)

# View all expenses
def view_all():
    view_window = tk.Toplevel(root)
    view_window.title("All Expenses")
    view_window.geometry("800x400")

    tree = ttk.Treeview(view_window, columns=("Date", "Category", "Description", "Amount"), show="headings")
    tree.heading("Date", text="Date")
    tree.heading("Category", text="Category")
    tree.heading("Description", text="Description")
    tree.heading("Amount", text="Amount")
    tree.pack(fill=tk.BOTH, expand=True)

    total = 0
    for e in expenses:
        tree.insert("", tk.END, values=(e['date'], e['category'], e['desc'], f"₹{e['amount']:.2f}"))
        total += e['amount']

    tk.Label(view_window, text=f"Total: ₹{total:.2f}", font=("Arial", 12, "bold")).pack(pady=10)

# View by category
def view_by_category():
    def show_category():
        category = category_var.get()
        filtered = [e for e in expenses if e["category"] == category]
        if not filtered:
            messagebox.showinfo("Info", "No expenses in this category.")
            return

        total = sum(e["amount"] for e in filtered)
        result = f"Expenses in {category}:\n"
        for e in filtered:
            result += f"{e['date']} - {e['desc']} - ₹{e['amount']:.2f}\n"
        result += f"Total = ₹{total:.2f}"
        messagebox.showinfo("Expenses", result)

    cat_window = tk.Toplevel(root)
    cat_window.title("View by Category")
    cat_window.geometry("400x150")

    tk.Label(cat_window, text="Select Category:").pack(pady=10)
    category_var = tk.StringVar()
    category_menu = ttk.Combobox(cat_window, textvariable=category_var, values=categories, state="readonly")
    category_menu.pack(pady=5)
    category_menu.current(0)

    tk.Button(cat_window, text="View", command=show_category).pack(pady=10)

# Delete expense
def delete_expense():
    if not expenses:
        messagebox.showinfo("Info", "No expenses to delete.")
        return

    delete_window = tk.Toplevel(root)
    delete_window.title("Delete Expense")
    delete_window.geometry("1000x400")

    tree = ttk.Treeview(delete_window, columns=("Index", "Date", "Category", "Description", "Amount"), show="headings")
    tree.heading("Index", text="#")
    tree.heading("Date", text="Date")
    tree.heading("Category", text="Category")
    tree.heading("Description", text="Description")
    tree.heading("Amount", text="Amount")
    tree.pack(fill=tk.BOTH, expand=True)

    for i, e in enumerate(expenses, 1):
        tree.insert("", tk.END, values=(i, e['date'], e['category'], e['desc'], f"₹{e['amount']:.2f}"))

    def delete_selected():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select an expense to delete.")
            return
        item = tree.item(selected[0])
        index = int(item['values'][0]) - 1
        deleted = expenses.pop(index)
        save_expenses()
        messagebox.showinfo("Deleted", f"Deleted: {deleted['desc']} (₹{deleted['amount']})")
        delete_window.destroy()

    tk.Button(delete_window, text="Delete Selected", command=delete_selected).pack(pady=10)

# Main window
root = tk.Tk()
root.title("💰 Simple Expense Tracker 💰")
root.geometry("400x300")

load_expenses()

tk.Label(root, text="💰 SIMPLE EXPENSE TRACKER 💰", font=("Arial", 16, "bold")).pack(pady=20)

tk.Button(root, text="1. Add Expense", command=add_expense, width=20).pack(pady=5)
tk.Button(root, text="2. View All", command=view_all, width=20).pack(pady=5)
tk.Button(root, text="3. View by Category", command=view_by_category, width=20).pack(pady=5)
tk.Button(root, text="4. Delete Expense", command=delete_expense, width=20).pack(pady=5)
tk.Button(root, text="5. Exit", command=root.quit, width=20).pack(pady=5)

root.mainloop()
