CURRENCY & TRAVEL BUDGET PLANNER

SETUP
1. Install Python.
2. Open this folder in VS Code.
3. Open the VS Code terminal and run: pip install -r requirements.txt
4. Copy .env.example and rename the copy to .env.
5. Put your own API keys in .env (never upload .env to GitHub or share it).
6. Run: streamlit run app.py

FEATURES ADDED
- OOP classes: CurrencyConverter, TripBudget, Expense, BudgetReport, DataStorage.
- Date-range public holiday warning, including trips spanning two calendar years.
- Save calculated budgets in data/budgets.json.
- Export one budget or all saved budgets to CSV.
- Comparison currency is shown and shared by both estimates.
- Currency and expense codes validated with regular expressions.

NOTES
- Country comparison uses daily estimates entered by the user; it does not fetch live destination prices.
- Currency conversion and holiday checks need internet access.
- AI advice needs a working Gemini API key/model and internet access.
- Saved JSON data is local to this project folder.
