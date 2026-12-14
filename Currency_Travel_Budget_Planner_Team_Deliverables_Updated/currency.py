# Project: Currency & Travel Budget Planner
# Assigned Role: Currency Converter

import os
import re
import requests

API_BASE = "https://v6.exchangerate-api.com/v6"


def validate_currency(code):
    code = str(code).strip().upper()
    if not re.fullmatch(r"[A-Z]{3}", code):
        raise ValueError("Currency must be a three-letter code, e.g. NGN, USD or GBP.")
    return code


class CurrencyConverter:
    """Object-oriented client for the ExchangeRate-API service."""
    def __init__(self, api_key=None, timeout=15):
        self.api_key = api_key or os.getenv("EXCHANGERATE_API_KEY")
        self.timeout = timeout

    def get_exchange_rates(self, base_currency):
        base = validate_currency(base_currency)
        if not self.api_key:
            raise RuntimeError("EXCHANGERATE_API_KEY is missing. Add it to your .env file.")
        response = requests.get(f"{API_BASE}/{self.api_key}/latest/{base}", timeout=self.timeout)
        response.raise_for_status()
        data = response.json()
        if data.get("result") != "success":
            raise RuntimeError(data.get("error-type", "Exchange-rate service returned an error."))
        return data["conversion_rates"]

    def convert(self, amount, from_currency, to_currency):
        source, target = validate_currency(from_currency), validate_currency(to_currency)
        try:
            value = float(amount)
        except (TypeError, ValueError):
            raise ValueError("Amount must be a number.")
        if value < 0:
            raise ValueError("Amount cannot be negative.")
        if source == target:
            return value
        rates = self.get_exchange_rates(source)
        if target not in rates:
            raise ValueError(f"Unsupported target currency: {target}")
        return value * float(rates[target])


def get_exchange_rates(base_currency):
    return CurrencyConverter().get_exchange_rates(base_currency)


def convert_currency(amount, from_currency, to_currency):
    return CurrencyConverter().convert(amount, from_currency, to_currency)
