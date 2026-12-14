# Project: Currency & Travel Budget Planner
# Assigned Role: Public Holidays

import re
import requests
from datetime import date
HOLIDAY_API = "https://date.nager.at/api/v3/PublicHolidays"

def get_public_holidays(country_code, year):
    country = str(country_code).strip().upper()
    if not re.fullmatch(r"[A-Z]{2}", country): raise ValueError("Country code must contain two letters, e.g. NG, US or GB.")
    year = int(year)
    if year < 2000 or year > 2100: raise ValueError("Year must be between 2000 and 2100.")
    response = requests.get(f"{HOLIDAY_API}/{year}/{country}", timeout=15)
    if response.status_code == 404: return []
    response.raise_for_status()
    return [{"date": x.get("date"), "name": x.get("localName") or x.get("name"), "english_name": x.get("name"), "type": ", ".join(x.get("types", []))} for x in response.json()]

def find_holidays_in_range(country_code, start_date, end_date):
    """Return public holidays occurring on or between the selected travel dates."""
    start = date.fromisoformat(start_date) if isinstance(start_date, str) else start_date
    end = date.fromisoformat(end_date) if isinstance(end_date, str) else end_date
    if end < start: raise ValueError("Return date cannot be earlier than departure date.")
    found = []
    for year in range(start.year, end.year + 1): found.extend(get_public_holidays(country_code, year))
    return [h for h in found if start <= date.fromisoformat(h["date"]) <= end]
