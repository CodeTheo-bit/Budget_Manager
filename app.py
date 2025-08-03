import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

# ---------------- DATABASE SETUP ---------------- #
conn = sqlite3.connect('expenses.db')
c = conn.cursor()
c.execute('''
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT,
        amount REAL,
        category TEXT,
        note TEXT,
        date TEXT
    )
''')
conn.commit()

# ---------------- FUNCTIONS ---------------- #
def add_transaction():
    t_type = type_var.get()
    amount = amount_entry.get()
    category = category_var.get()
    note = note_entry.get()

    if not amount or not category:
        messagebox.showwarning("Missing Fields", "Fill all fields!")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Invalid Input", "Amount must be a number!")
        return

    date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    c.execute('INSERT INTO transactions (type, amount, category, note, date) VALUES (?, ?, ?, ?, ?)',
              (t_type, amount, category, note, date))
    conn.commit()
    messagebox.showinfo("Success", "Transaction added!")
    amount_entry.delete(0, tk.END)
    note_entry.delete(0, tk.END)
    refresh_transactions()

def refresh_transactions():
    for row in tree.get_children():
        tree.delete(row)

    c.execute('SELECT * FROM transactions ORDER BY date DESC')
    for row in c.fetchall():
        tree.insert('', tk.END, values=row[1:])  # skip ID

# ---------------- GUI SETUP ---------------- #
root = tk.Tk()
root.title("Personal Budget & Expense Manager")

# ---- Inputs ---- #
type_var = tk.StringVar(value='expense')
category_var = tk.StringVar()

tk.Label(root, text="Type").grid(row=0, column=0)
tk.OptionMenu(root, type_var, "income", "expense").grid(row=0, column=1)

tk.Label(root, text="Amount").grid(row=1, column=0)
amount_entry = tk.Entry(root)
amount_entry.grid(row=1, column=1)

tk.Label(root, text="Category").grid(row=2, column=0)
tk.OptionMenu(root, category_var, "Food", "Travel", "Rent", "Shopping", "Others").grid(row=2, column=1)

tk.Label(root, text="Note").grid(row=3, column=0)
note_entry = tk.Entry(root)
note_entry.grid(row=3, column=1)

tk.Button(root, text="Add Transaction", command=add_transaction).grid(row=4, columnspan=2, pady=10)

# ---- Transactions Table ---- #
tree = ttk.Treeview(root, columns=('Type', 'Amount', 'Category', 'Note', 'Date'), show='headings')
for col in tree['columns']:
    tree.heading(col, text=col)
tree.grid(row=5, column=0, columnspan=2)

refresh_transactions()

root.mainloop()
