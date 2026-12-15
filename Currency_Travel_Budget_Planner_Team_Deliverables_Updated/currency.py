# Project: Currency & Travel Budget Planner
# Assigned Role: Currency Converter

import math
import os
import re
import requests

API_BASE = "https://v6.exchangerate-api.com/v6"

def validate_currency(code):
    """Validate that a currency code consists of three uppercase letters (e.g., NGN, USD, GBP)."""
    if code is None or not str(code).strip():
        raise ValueError("Currency code cannot be empty.")
    cleaned = str(code).strip().upper()
    if not re.fullmatch(r"[A-Z]{3}", cleaned):
        raise ValueError("Currency must be a three-letter code, e.g. NGN, USD or GBP.")
    return cleaned


class CurrencyConverter:
    """Object-oriented client for the ExchangeRate-API service."""

    def __init__(self, api_key=None, timeout=15):
        self.api_key = api_key or os.getenv("EXCHANGERATE_API_KEY")
        self.timeout = timeout

    def get_exchange_rates(self, base_currency):
        """Fetch latest conversion rates for a validated three-letter base currency."""
        base = validate_currency(base_currency)
        if not self.api_key:
            raise RuntimeError("EXCHANGERATE_API_KEY is missing. Add it to your .env file.")

        url = f"{API_BASE}/{self.api_key}/latest/{base}"
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
        except requests.Timeout as exc:
            raise RuntimeError("Exchange-rate request timed out. Please try again.") from exc
        except requests.HTTPError as exc:
            raise RuntimeError(f"Exchange-rate API HTTP error ({response.status_code}).") from exc
        except requests.RequestException as exc:
            raise RuntimeError("Network error while contacting the exchange-rate service.") from exc
        except ValueError as exc:
            raise RuntimeError("Invalid response format received from exchange-rate service.") from exc

        if data.get("result") != "success":
            error_type = data.get("error-type", "Exchange-rate service returned an error.")
            raise RuntimeError(f"API Error: {error_type}")

        rates = data.get("conversion_rates")
        if not isinstance(rates, dict) or not rates:
            raise RuntimeError("No conversion rates were returned by the service.")

        return rates

    def convert(self, amount, from_currency, to_currency):
        """Convert a non-negative amount from source currency to target currency."""
        source = validate_currency(from_currency)
        target = validate_currency(to_currency)

        try:
            value = float(amount)
        except (TypeError, ValueError) as exc:
            raise ValueError("Amount must be a valid number.") from exc

        if not math.isfinite(value):
            raise ValueError("Amount must be a finite number.")
        if value < 0:
            raise ValueError("Amount cannot be negative.")

        if source == target:
            return value

        rates = self.get_exchange_rates(source)
        if target not in rates:
            raise ValueError(f"Unsupported or unavailable target currency: {target}")

        return value * float(rates[target])


def get_exchange_rates(base_currency):
    """Helper function to retrieve exchange rates using default CurrencyConverter settings."""
    return CurrencyConverter().get_exchange_rates(base_currency)


def convert_currency(amount, from_currency, to_currency):
    """Helper function to convert currency using default CurrencyConverter settings."""
    return CurrencyConverter().convert(amount, from_currency, to_currency)