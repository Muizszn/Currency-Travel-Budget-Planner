# Project: Currency & Travel Budget Planner
# Assigned Role: Travel Budget Calculator

class TripBudget:
    """Stores trip costs and calculates the overall and daily budget."""
    def __init__(self, days, accommodation_per_day, food_per_day, transport_per_day, activities_per_day, other_total=0):
        try:
            self.days = int(days)
            self.costs = {
                "accommodation_per_day": float(accommodation_per_day),
                "food_per_day": float(food_per_day),
                "transport_per_day": float(transport_per_day),
                "activities_per_day": float(activities_per_day),
                "other_total": float(other_total),
            }
        except (TypeError, ValueError):
            raise ValueError("Days and budget amounts must be numeric.")
        if self.days < 1:
            raise ValueError("Trip duration must be at least one day.")
        if any(v < 0 for v in self.costs.values()):
            raise ValueError("Budget amounts cannot be negative.")

    def calculate(self):
        daily = sum(self.costs[k] for k in ("accommodation_per_day", "food_per_day", "transport_per_day", "activities_per_day"))
        categories = {
            "accommodation": self.costs["accommodation_per_day"] * self.days,
            "food": self.costs["food_per_day"] * self.days,
            "transport": self.costs["transport_per_day"] * self.days,
            "activities": self.costs["activities_per_day"] * self.days,
            "other": self.costs["other_total"],
        }
        return {"days": self.days, "daily_total": round(daily, 2),
                "category_totals": {k: round(v, 2) for k, v in categories.items()},
                "total": round(sum(categories.values()), 2),
                "recommended_daily_limit": round(daily * 1.10, 2)}


def calculate_trip_budget(days, accommodation_per_day, food_per_day, transport_per_day, activities_per_day, other_total=0):
    return TripBudget(days, accommodation_per_day, food_per_day, transport_per_day, activities_per_day, other_total).calculate()
