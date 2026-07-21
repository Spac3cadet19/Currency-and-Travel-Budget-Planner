"""
models.py
Holds the core classes for the Currency and Travel Budget Planner:
CurrencyConverter, Expense, TripBudget, and BudgetReport.
"""

import re
import json
import csv
import io
import requests

# Hardcoded fallback rates so the app works even with no API key.
# Each value is "how many units of this currency equal 1 USD".
FALLBACK_RATES = {
    "USD": 1.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "JPY": 157.0,
    "NGN": 1550.0,
    "CAD": 1.36,
    "AUD": 1.50,
    "INR": 83.0,
    "ZAR": 18.5,
    "GHS": 15.0,
    "KES": 129.0,
    "CNY": 7.2,
}


class CurrencyConverter:
    """Checks currency codes, looks up rates, and converts between currencies."""

    def __init__(self, api_key=None):
        self.api_key = api_key
        self.code_pattern = re.compile(r"^[A-Z]{3}$")

    def is_valid_code(self, code):
        if not code:
            return False
        return bool(self.code_pattern.match(code.strip().upper()))

    def get_rate(self, currency_code):
        currency_code = currency_code.strip().upper()

        if not self.is_valid_code(currency_code):
            raise ValueError("Currency code must be 3 uppercase letters, like USD.")

        if self.api_key:
            try:
                url = f"https://openexchangerates.org/api/latest.json?app_id={self.api_key}"
                response = requests.get(url, timeout=5)
                response.raise_for_status()
                rates = response.json().get("rates", {})
                if currency_code in rates:
                    return rates[currency_code]
            except requests.exceptions.RequestException:
                pass  # fall back quietly if the API call fails

        if currency_code in FALLBACK_RATES:
            return FALLBACK_RATES[currency_code]

        raise ValueError(f"No rate available for {currency_code}, try a common currency like USD or EUR.")

    def convert(self, amount, from_code, to_code):
        from_rate = self.get_rate(from_code)
        to_rate = self.get_rate(to_code)
        amount_in_usd = amount / from_rate
        return amount_in_usd * to_rate


class Expense:
    """Holds the details of a single expense."""

    def __init__(self, description, category, amount, expense_date):
        self.description = description
        self.category = category
        self.amount = amount
        self.date = expense_date

    def to_dict(self):
        return {
            "description": self.description,
            "category": self.category,
            "amount": self.amount,
            "date": str(self.date),
        }


class TripBudget:
    """Tracks the trip details, the expense list, and daily spending math."""

    def __init__(self, destination, start_date, end_date, total_budget, currency):
        self.destination = destination
        self.start_date = start_date
        self.end_date = end_date
        self.total_budget = total_budget
        self.currency = currency
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def total_spent(self):
        return sum(e.amount for e in self.expenses)

    def remaining_budget(self):
        return self.total_budget - self.total_spent()

    def number_of_days(self):
        days = (self.end_date - self.start_date).days + 1
        return max(days, 1)

    def daily_limit(self):
        return self.total_budget / self.number_of_days()

    def daily_limit_remaining(self):
        return self.remaining_budget() / self.number_of_days()


class BudgetReport:
    """Turns a TripBudget into downloadable JSON or CSV text."""

    def __init__(self, trip):
        self.trip = trip

    def to_json(self):
        data = {
            "destination": self.trip.destination,
            "start_date": str(self.trip.start_date),
            "end_date": str(self.trip.end_date),
            "currency": self.trip.currency,
            "total_budget": self.trip.total_budget,
            "total_spent": self.trip.total_spent(),
            "remaining_budget": self.trip.remaining_budget(),
            "expenses": [e.to_dict() for e in self.trip.expenses],
        }
        return json.dumps(data, indent=2)

    def to_csv(self):
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["Description", "Category", "Amount", "Date"])
        for e in self.trip.expenses:
            writer.writerow([e.description, e.category, e.amount, e.date])
        return output.getvalue()