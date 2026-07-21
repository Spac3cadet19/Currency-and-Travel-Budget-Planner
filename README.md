# Currency and Travel Budget Planner

A Streamlit app that helps a traveler plan and track a trip budget. It converts currencies, compares costs between two countries, checks for public holidays at the destination, logs expenses, and generates a downloadable trip report.

Built as a group project for an Advanced Python class, focused on object oriented programming, regular expressions, exception handling, and working with external APIs.

## Features

- Currency conversion between any two currency codes, with a built in fallback rate table so the app works even without an API key
- A comparison tool that shows how far one amount of money goes in two different currencies side by side
- Public holiday warnings for the destination country during the trip dates, using the Nager.Date API
- An expense logger with two input modes: quick add from free text (like "20 euros for dinner") or manual entry with category and date
- A running summary of total spent, remaining budget, and daily spending limit
- Downloadable trip reports in JSON or CSV format
- AI generated travel advice based on the trip's destination and budget, using the Gemini API

## Project Structure

```
.
├── app.py        Streamlit UI: page layout, forms, buttons
├── models.py     Core classes: CurrencyConverter, Expense, TripBudget, BudgetReport
├── utils.py      Helper functions: text parsing, holiday check, travel advice request
└── README.md
```

## Getting Started

**1. Clone the repository**
```
git clone https://github.com/spac3cadet19/currency-and-travel-budget-planner.git
cd currency-and-travel-budget-planner
```

**2. Create and activate a virtual environment**
```
python -m venv venv
```
Windows:
```
venv\Scripts\activate
```
Mac/Linux:
```
source venv/bin/activate
```

**3. Install dependencies**
```
pip install streamlit requests
```

**4. Run the app**
```
streamlit run app.py
```

This opens the app in your browser, usually at `http://localhost:8501`.

## Optional API Keys

The app works fully out of the box using hardcoded fallback exchange rates and does not require any key for the holiday check. Two optional keys unlock extra accuracy:

- **Exchange Rate API key** (from openexchangerates.org) — enter it in the sidebar for live exchange rates instead of the fallback table
- **Gemini API key** — enter it in the sidebar to enable the travel advice feature

Both fields can be left blank and the rest of the app still works.

## Team Workflow

- All changes are made on a feature branch, never pushed directly to `main`
- Open a pull request when a task is ready for review
- At least one teammate must approve a pull request before it can be merged

Basic workflow for contributing:
```
git checkout -b your-name-feature
# make your changes
git add .
git commit -m "clear description of what changed"
git push origin your-name-feature
```
Then open a pull request on GitHub comparing your branch to `main`.

## Team

| Name | Responsibility |
|---|---|
|  | CurrencyConverter class and currency converter section |
|  | Expense and TripBudget classes |
|  | BudgetReport class and download buttons |
|  | Text parsing and expense logger UI |
|  | Holiday check function and holiday warnings section |
|  | Gemini travel advice function and section |
|  | Trip setup form, comparison tool, README, integration testing |

## License

This project was built for educational purposes as part of a university course assignment.
