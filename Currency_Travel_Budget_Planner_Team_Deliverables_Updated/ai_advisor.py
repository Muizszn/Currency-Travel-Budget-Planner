import os
import time
import requests

def generate_travel_advice(destination, currency, total_budget, days, expenses=None):
    """Generate practical travel-budget advice using Google's Gemini API."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key: raise RuntimeError("GEMINI_API_KEY is missing. Add it to your .env file.")
    model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
    try: budget, days = float(total_budget), int(days)
    except (TypeError, ValueError): raise ValueError("Budget and trip duration must be numeric.")
    if budget < 0 or days < 1: raise ValueError("Budget cannot be negative and trip duration must be at least one day.")
    prompt = f"""You are a practical travel-budget assistant. Do not claim to know live prices.
Destination: {destination}
Currency: {currency}
Total available budget: {budget:.2f} {currency}
Trip duration: {days} days
Recorded expenses: {expenses or []}
Give average daily budget, suggested spending split, overspending risks, five saving tips, and remind the user to verify current prices and local conditions."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    for attempt in range(3):
        response = requests.post(url, params={"key": api_key}, json={"contents": [{"parts": [{"text": prompt}]}]}, timeout=60)
        if response.status_code == 503 and attempt < 2: time.sleep(2 ** attempt); continue
        if response.status_code == 429: raise RuntimeError("Gemini API quota/rate limit reached. Check your Google AI Studio quota.")
        response.raise_for_status(); break
    data = response.json()
    try: return data["candidates"][0]["content"]["parts"][0]["text"]
    except (KeyError, IndexError, TypeError): raise RuntimeError("Gemini returned no usable advice. Check the configured model and API key.")
