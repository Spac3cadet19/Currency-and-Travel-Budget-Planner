"""
utils.py
Helper functions that don't belong to a specific class:
text parsing with regex, the holiday check, and the travel advice request.
"""

import re
from datetime import datetime
import requests

COUNTRY_CODES = {
    "United States": "US",
    "United Kingdom": "GB",
    "France": "FR",
    "Germany": "DE",
    "Nigeria": "NG",
    "Canada": "CA",
    "Australia": "AU",
    "India": "IN",
    "South Africa": "ZA",
    "Ghana": "GH",
    "Kenya": "KE",
    "China": "CN",
    "Japan": "JP",
}

EXPENSE_CATEGORIES = ["Food", "Transport", "Accommodation", "Activities", "Shopping", "Other"]


def parse_expense_text(text):
    """
    Takes free text like "$50 taxi" or "20 euros for dinner" and returns
    (amount, description). Raises ValueError if no number is found.
    """
    match = re.search(r"(\d+\.?\d*)", text)
    if not match:
        raise ValueError("Could not find a number in that text.")

    amount = float(match.group(1))

    description = text.replace(match.group(1), "")
    description = re.sub(r"[\$\u20ac\u00a3]", "", description)
    description = re.sub(r"\b(usd|eur|gbp|dollars|euros|pounds|naira|ngn)\b", "", description, flags=re.IGNORECASE)
    description = description.strip(" ,.-")
    if not description:
        description = "Expense"

    return amount, description


def get_holidays_in_range(country_code, start_date, end_date):
    """Returns a list of {'name', 'date'} dicts for public holidays in the date range."""
    years_to_check = set([start_date.year, end_date.year])
    matching_holidays = []

    for year in years_to_check:
        try:
            url = f"https://date.nager.at/api/v3/PublicHolidays/{year}/{country_code}"
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            holidays = response.json()
        except requests.exceptions.RequestException:
            continue  # skip this year if the API is unreachable

        for holiday in holidays:
            holiday_date = datetime.strptime(holiday["date"], "%Y-%m-%d").date()
            if start_date <= holiday_date <= end_date:
                matching_holidays.append({"name": holiday["name"], "date": holiday_date})

    return matching_holidays


def get_travel_advice(destination, total_budget, currency, num_days, gemini_key):
    """Sends a prompt to the Gemini API and returns the advice text."""
    prompt = (
        f"Give short, practical travel budgeting advice for a trip to {destination}. "
        f"The traveler has a total budget of {total_budget} {currency} for {num_days} days. "
        f"Keep it to about 4 short bullet points, no long paragraphs."
    )

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={gemini_key}"
    payload = {"contents": [{"parts": [{"text": prompt}]}]}

    response = requests.post(url, json=payload, timeout=15)
    response.raise_for_status()
    result = response.json()

    return result["candidates"][0]["content"]["parts"][0]["text"]