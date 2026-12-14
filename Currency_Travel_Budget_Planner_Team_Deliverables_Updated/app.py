import streamlit as st
from datetime import date, timedelta
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

from budget import TripBudget, calculate_trip_budget
from comparison import compare_destinations
from currency import CurrencyConverter, convert_currency
from expenses import Expense, add_expense, summarize_expenses
from holidays import get_public_holidays, find_holidays_in_range
from ai_advisor import generate_travel_advice
from storage import BudgetReport, DataStorage, load_json, save_json, export_csv

DATA_DIR = Path(__file__).resolve().parent / "data"
DATA_DIR.mkdir(exist_ok=True)
EXPENSES_FILE, BUDGETS_FILE = DATA_DIR / "expenses.json", DATA_DIR / "budgets.json"
st.set_page_config(page_title="Currency & Travel Budget Planner", page_icon="✈️", layout="wide")
st.title("✈️ Currency & Travel Budget Planner")
st.caption("Plan a trip, convert currencies, track spending and get AI-powered budget guidance.")

try:
    expenses = load_json(EXPENSES_FILE, default=[])
    budgets = load_json(BUDGETS_FILE, default=[])
except (ValueError, OSError) as exc:
    st.error(f"Could not load saved data: {exc}"); expenses, budgets = [], []

tab_budget, tab_currency, tab_expenses, tab_compare, tab_holidays, tab_ai = st.tabs(["Trip Budget", "Currency Converter", "Expense Tracker", "Country Comparison", "Public Holidays", "AI Travel Advisor"])

with tab_budget:
    st.subheader("Plan your trip")
    c1, c2 = st.columns(2)
    with c1:
        destination = st.text_input("Destination", placeholder="e.g. London")
        days = st.number_input("Trip duration (days)", min_value=1, max_value=365, value=7)
        currency_code = st.text_input("Budget currency", value="USD", max_chars=3).upper()
        departure = st.date_input("Departure date", value=date.today(), key="budget_departure")
        return_date = st.date_input("Return date", value=date.today()+timedelta(days=6), key="budget_return")
    with c2:
        accommodation = st.number_input("Accommodation per day", min_value=0.0, value=50.0)
        food = st.number_input("Food per day", min_value=0.0, value=25.0)
        transport = st.number_input("Transport per day", min_value=0.0, value=15.0)
        activities = st.number_input("Activities per day", min_value=0.0, value=20.0)
        other = st.number_input("Other one-time costs", min_value=0.0, value=0.0)
    if st.button("Calculate trip budget", type="primary"):
        try:
            if not destination.strip(): raise ValueError("Enter your destination.")
            if return_date < departure: raise ValueError("Return date cannot be earlier than departure date.")
            result = TripBudget(int(days), accommodation, food, transport, activities, other).calculate()
            record = {"destination": destination.strip(), "currency": currency_code, "departure": departure.isoformat(), "return": return_date.isoformat(), **result}
            st.session_state["latest_budget"] = record
            st.success(f"Estimated trip budget for {destination}: {result['total']:.2f} {currency_code}")
            m1,m2,m3=st.columns(3); m1.metric("Total estimated budget",f"{result['total']:,.2f} {currency_code}"); m2.metric("Daily spending estimate",f"{result['daily_total']:,.2f} {currency_code}"); m3.metric("Daily recommended limit",f"{result['recommended_daily_limit']:,.2f} {currency_code}")
            st.json(record)
        except (ValueError, OSError) as exc: st.error(str(exc))
    if "latest_budget" in st.session_state:
        latest=st.session_state["latest_budget"]
        if st.button("Save this budget"):
            budgets.append(latest); save_json(BUDGETS_FILE,budgets); st.success("Budget saved to data/budgets.json")
        st.download_button("Export latest budget as CSV", BudgetReport([latest]).to_csv_bytes(), "travel_budget.csv", "text/csv")
    if budgets:
        with st.expander("Previously saved budgets"):
            st.dataframe(budgets,use_container_width=True)
            st.download_button("Export all saved budgets", export_csv(budgets), "saved_travel_budgets.csv", "text/csv")

with tab_currency:
    st.subheader("Convert currencies")
    col1,col2,col3=st.columns(3); amount=col1.number_input("Amount",min_value=0.0,value=100.0); source_currency=col2.text_input("From currency",value="NGN",max_chars=3).upper(); target_currency=col3.text_input("To currency",value="USD",max_chars=3).upper()
    if st.button("Convert"):
        try: st.success(f"{amount:,.2f} {source_currency} = {CurrencyConverter().convert(amount,source_currency,target_currency):,.2f} {target_currency}")
        except (ValueError, RuntimeError, OSError) as exc: st.error(f"Conversion failed: {exc}")
        except Exception as exc: st.error(f"Exchange service error: {exc}")

with tab_expenses:
    st.subheader("Record a travel expense")
    with st.form("expense_form",clear_on_submit=True):
        desc=st.text_input("Description",placeholder="e.g. Airport taxi"); category=st.selectbox("Category",["Accommodation","Food","Transport","Activities","Shopping","Other"]); amount=st.number_input("Amount",min_value=0.01,value=10.0); exp_currency=st.text_input("Currency",value="USD",max_chars=3).upper(); exp_date=st.date_input("Date",value=date.today()); submitted=st.form_submit_button("Add expense")
    if submitted:
        try: expenses=add_expense(expenses,desc,category,amount,exp_currency,exp_date.isoformat()); save_json(EXPENSES_FILE,expenses); st.success("Expense saved.")
        except (ValueError,OSError) as exc: st.error(str(exc))
    if expenses:
        st.dataframe(expenses,use_container_width=True); st.write("Totals by currency:",summarize_expenses(expenses)); st.download_button("Download expenses as CSV",export_csv(expenses),"travel_expenses.csv","text/csv")
    else: st.info("No expenses recorded yet.")

with tab_compare:
    st.subheader("Compare two destinations")
    c1,c2=st.columns(2)
    with c1: place_a=st.text_input("Destination A",value="Paris"); cost_a=st.number_input("Estimated daily cost A",min_value=0.0,value=120.0)
    with c2: place_b=st.text_input("Destination B",value="Nairobi"); cost_b=st.number_input("Estimated daily cost B",min_value=0.0,value=65.0)
    compare_days=st.number_input("Number of days",min_value=1,max_value=365,value=7,key="compare_days"); compare_currency=st.text_input("Currency used for BOTH estimates",value="USD",max_chars=3,key="compare_currency").upper()
    if st.button("Compare destinations"):
        try:
            result=compare_destinations(place_a,cost_a,place_b,cost_b,int(compare_days),compare_currency); st.write(result); st.success(f"Lower estimated cost: {result['cheaper_destination']}")
        except ValueError as exc: st.error(str(exc))

with tab_holidays:
    st.subheader("Check whether your travel dates overlap public holidays")
    country=st.text_input("Destination country code (ISO 3166-1 alpha-2)",value="NG",max_chars=2).upper(); h1,h2=st.columns(2)
    with h1: travel_start=st.date_input("Departure date",value=date.today(),key="holiday_start")
    with h2: travel_end=st.date_input("Return date",value=date.today()+timedelta(days=6),key="holiday_end")
    if st.button("Check travel dates"):
        try:
            matches=find_holidays_in_range(country,travel_start,travel_end)
            if matches: st.warning("Public holidays fall within your travel dates. Check possible closures, crowds and price changes."); st.dataframe(matches,use_container_width=True)
            else: st.success("No public holidays were found within your selected travel dates.")
        except (ValueError,OSError) as exc: st.error(f"Holiday lookup failed: {exc}")
        except Exception as exc: st.error(f"Holiday service error: {exc}")

with tab_ai:
    st.subheader("Get AI travel budget advice")
    ai_destination=st.text_input("Travel destination",value="London",key="ai_destination"); ai_currency=st.text_input("Budget currency",value="GBP",max_chars=3,key="ai_currency").upper(); ai_budget=st.number_input("Total available budget",min_value=0.0,value=1000.0); ai_days=st.number_input("Trip duration",min_value=1,max_value=365,value=5,key="ai_days")
    if st.button("Generate travel advice"):
        try: st.markdown(generate_travel_advice(ai_destination,ai_currency,ai_budget,int(ai_days),expenses))
        except Exception as exc: st.error(f"Could not generate advice: {exc}"); st.info("Check GEMINI_API_KEY and GEMINI_MODEL in your local .env file.")

st.divider(); st.caption("Estimates are planning aids, not guaranteed prices. Exchange rates and local costs can change.")
