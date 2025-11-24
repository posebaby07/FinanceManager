import tkinter as tk
from tkinter import ttk, messagebox
from finance_classes import FinanceManager, Transaction, TransactionType


class FinanceApp:
    def __init__(self, master: tk.Tk):
        self.master = master
        self.master.title("Учет личных финансов")
        self.master.geometry("850x600")

        self.manager = FinanceManager()

        self.amount_entry = None
        self.category_entry = None
        self.type_var = None
        self.date_entry = None
        self.desc_entry = None
        self.balance_label = None
        self.tree = None

        self.create_ui()

    def create_ui(self):
        input_frame = ttk.LabelFrame(self.master, text="Добавить операцию", padding=10)
        input_frame.pack(fill=tk.X, padx=10, pady=10)

        # Сумма
        ttk.Label(input_frame, text="Сумма:").grid(row=0, column=0)
        self.amount_entry = ttk.Entry(input_frame)
        self.amount_entry.grid(row=0, column=1, padx=5)

        # Категория
        ttk.Label(input_frame, text="Категория:").grid(row=1, column=0)
        self.category_entry = ttk.Entry(input_frame)
        self.category_entry.grid(row=1, column=1, padx=5)

        # Тип операции — ДОХОД / РАСХОД
        ttk.Label(input_frame, text="Тип операции:").grid(row=0, column=2)
        self.type_var = tk.StringVar(value="income")
        ttk.Radiobutton(input_frame, text="Доход", variable=self.type_var, value="income").grid(row=0, column=3)
        ttk.Radiobutton(input_frame, text="Расход", variable=self.type_var, value="expense").grid(row=0, column=4)

        # Дата
        ttk.Label(input_frame, text="Дата (ГГГГ-ММ-ДД):").grid(row=2, column=0)
        self.date_entry = ttk.Entry(input_frame)
        self.date_entry.grid(row=2, column=1, padx=5)

        # Описание
        ttk.Label(input_frame, text="Описание:").grid(row=3, column=0)
        self.desc_entry = ttk.Entry(input_frame)
        self.desc_entry.grid(row=3, column=1, padx=5)

        # Кнопки
        btn_frame = ttk.Frame(input_frame)
        btn_frame.grid(row=4, column=0, columnspan=5, pady=10)

        ttk.Button(btn_frame, text="Добавить", command=self.add_transaction).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Удалить", command=self.delete_transaction).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Аналитика", command=self.show_analytics).pack(side=tk.LEFT, padx=5)

        # Баланс
        balance_frame = ttk.LabelFrame(self.master, text="Баланс", padding=10)
        balance_frame.pack(fill=tk.X, padx=10)
        self.balance_label = ttk.Label(balance_frame, text="", font=("Arial", 12, "bold"))
        self.balance_label.pack()
        self.update_balance()

        # Таблица
        table_frame = ttk.LabelFrame(self.master, text="История операций", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        columns = ("date", "category", "type", "amount", "description")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        self.tree.heading("date", text="Дата")
        self.tree.heading("category", text="Категория")
        self.tree.heading("type", text="Тип")
        self.tree.heading("amount", text="Сумма")
        self.tree.heading("description", text="Описание")
        self.tree.pack(fill=tk.BOTH, expand=True)

        self.update_table()

    def add_transaction(self):
        try:
            amount = float(self.amount_entry.get())
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректную сумму!")
            return

        category = self.category_entry.get()
        date = self.date_entry.get()
        desc = self.desc_entry.get()

        trans_type = TransactionType.INCOME if self.type_var.get() == "income" else TransactionType.EXPENSE

        t = Transaction(amount, category, trans_type, date, desc)
        self.manager.add_transaction(t)

        self.update_table()
        self.update_balance()
        self.clear_inputs()

    def delete_transaction(self):
        sel = self.tree.selection()
        if not sel:
            return
        idx = self.tree.index(sel[0])
        self.manager.delete_transaction(idx)
        self.update_table()
        self.update_balance()

    def show_analytics(self):
        summary = self.manager.get_category_summary()
        win = tk.Toplevel(self.master)
        win.title("Аналитика")
        win.geometry("300x300")

        for cat, amount in summary.items():
            color = "green" if amount >= 0 else "red"
            ttk.Label(win, text=f"{cat}: {amount:.2f}", foreground=color).pack(anchor="w")

    def update_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for t in self.manager.transactions:
            self.tree.insert("", tk.END, values=(
                t.date,
                t.category,
                t.trans_type.value,
                t.amount,
                t.description
            ))

    def update_balance(self):
        bal = self.manager.get_balance()
        color = "green" if bal >= 0 else "red"
        self.balance_label.config(text=f"Баланс: {bal:.2f}", foreground=color)

    def clear_inputs(self):
        self.amount_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = FinanceApp(root)
    root.mainloop()
