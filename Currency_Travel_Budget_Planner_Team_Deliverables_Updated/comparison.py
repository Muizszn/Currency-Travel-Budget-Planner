# Project: Currency & Travel Budget Planner

def compare_destinations(destination_a, daily_cost_a, destination_b, daily_cost_b, days, currency="USD"):
    """Compare two destination estimates; both daily costs must share one currency."""
    name_a, name_b = str(destination_a).strip(), str(destination_b).strip()
    if not name_a or not name_b: raise ValueError("Enter both destination names.")
    try: cost_a, cost_b, days = float(daily_cost_a), float(daily_cost_b), int(days)
    except (TypeError, ValueError): raise ValueError("Costs and number of days must be numeric.")
    if cost_a < 0 or cost_b < 0 or days < 1: raise ValueError("Costs cannot be negative and days must be at least one.")
    code = str(currency).strip().upper()
    if len(code) != 3 or not code.isalpha(): raise ValueError("Comparison currency must be a three-letter code.")
    total_a, total_b = round(cost_a * days, 2), round(cost_b * days, 2)
    return {"destination_a": name_a, "destination_b": name_b, "days": days, "currency": code,
            "estimated_total_a": total_a, "estimated_total_b": total_b, "difference": round(abs(total_a-total_b), 2),
            "cheaper_destination": name_a if total_a <= total_b else name_b,
            "currency_note": f"Both daily cost estimates are assumed to be in {code}."}
