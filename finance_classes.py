import csv
from enum import Enum
from typing import List


class TransactionType(Enum):
    INCOME = "Доход"
    EXPENSE = "Расход"


class Transaction:
    def __init__(
        self,
        amount: float,
        category: str,
        trans_type: TransactionType,
        date: str,
        description: str = ""
    ):
        self.amount = amount
        self.category = category
        self.trans_type = trans_type
        self.date = date
        self.description = description


class FinanceManager:
    def __init__(self, filename: str = "transactions.csv"):
        self.filename = filename
        self.transactions: List[Transaction] = []
        self.load_from_file()

    def add_transaction(self, transaction: Transaction) -> None:
        self.transactions.append(transaction)
        self.save_to_file()

    def delete_transaction(self, index: int) -> None:
        if 0 <= index < len(self.transactions):
            del self.transactions[index]
            self.save_to_file()

    def get_balance(self) -> float:
        income = sum(t.amount for t in self.transactions if t.trans_type == TransactionType.INCOME)
        expenses = sum(t.amount for t in self.transactions if t.trans_type == TransactionType.EXPENSE)
        return income - expenses

    def get_category_summary(self) -> dict:
        summary = {}
        for t in self.transactions:
            if t.category not in summary:
                summary[t.category] = 0

            if t.trans_type == TransactionType.INCOME:
                summary[t.category] += t.amount
            else:
                summary[t.category] -= t.amount

        return summary

    def save_to_file(self) -> None:
        with open(self.filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Amount", "Category", "Type", "Date", "Description"])

            for t in self.transactions:
                writer.writerow([
                    t.amount,
                    t.category,
                    t.trans_type.value,
                    t.date,
                    t.description
                ])

    def load_from_file(self) -> None:
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    trans_type = TransactionType.INCOME if row["Type"] == "Доход" else TransactionType.EXPENSE

                    transaction = Transaction(
                        amount=float(row["Amount"]),
                        category=row["Category"],
                        trans_type=trans_type,
                        date=row["Date"],
                        description=row["Description"]
                    )
                    self.transactions.append(transaction)
        except FileNotFoundError:
            self.transactions = []
