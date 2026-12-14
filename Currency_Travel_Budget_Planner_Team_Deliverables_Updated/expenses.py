# Project: Currency & Travel Budget Planner
# Assigned Role: Expense Tracker

from datetime import date
import re

class Expense:
    """Represents one validated travel expense."""
    def __init__(self, description, category, amount, currency, expense_date=None):
        self.description = str(description).strip()
        self.category = str(category).strip()
        self.currency = str(currency).strip().upper()
        if not self.description: raise ValueError("Expense description cannot be empty.")
        if not self.category: raise ValueError("Expense category cannot be empty.")
        if not re.fullmatch(r"[A-Z]{3}", self.currency): raise ValueError("Currency must be a three-letter code, e.g. USD.")
        try: self.amount = float(amount)
        except (TypeError, ValueError): raise ValueError("Expense amount must be numeric.")
        if self.amount <= 0: raise ValueError("Expense amount must be greater than zero.")
        self.expense_date = str(expense_date or date.today().isoformat())
        try: date.fromisoformat(self.expense_date)
        except ValueError: raise ValueError("Expense date must use YYYY-MM-DD format.")

    def to_dict(self):
        return {"description": self.description, "category": self.category, "amount": round(self.amount, 2), "currency": self.currency, "date": self.expense_date}


def add_expense(expenses, description, category, amount, currency, expense_date=None):
    item = Expense(description, category, amount, currency, expense_date).to_dict()
    return list(expenses or []) + [item]


def summarize_expenses(expenses):
    totals = {}
    for item in expenses or []:
        code = item["currency"]
        totals[code] = totals.get(code, 0.0) + float(item["amount"])
    return {code: round(total, 2) for code, total in totals.items()}
