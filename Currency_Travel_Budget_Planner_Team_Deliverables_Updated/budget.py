# Project: Currency & Travel Budget Planner
# Assigned Role: Travel Budget Calculator

import math


class TripBudget:
    """Calculates the overall and daily trip budget."""

    def __init__(self, days, accommodation_per_day, food_per_day,
                 transport_per_day, activities_per_day, other_total=0):

        try:
            if float(days) != int(float(days)):
                raise ValueError("Trip duration must be a whole number.")

            self.days = int(days)

            self.costs = {
                "accommodation_per_day": float(accommodation_per_day),
                "food_per_day": float(food_per_day),
                "transport_per_day": float(transport_per_day),
                "activities_per_day": float(activities_per_day),
                "other_total": float(other_total)
            }

        except (TypeError, ValueError, OverflowError):
            raise ValueError("Days and budget amounts must be numeric.")

        if self.days < 1:
            raise ValueError("Trip duration must be at least one day.")

        for amount in self.costs.values():
            if not math.isfinite(amount) or amount < 0:
                raise ValueError("Budget amounts must be valid and non-negative.")

    def calculate(self):
        """Calculates daily expenses and total trip cost."""

        daily = (
            self.costs["accommodation_per_day"]
            + self.costs["food_per_day"]
            + self.costs["transport_per_day"]
            + self.costs["activities_per_day"]
        )

        categories = {
            "accommodation": self.costs["accommodation_per_day"] * self.days,
            "food": self.costs["food_per_day"] * self.days,
            "transport": self.costs["transport_per_day"] * self.days,
            "activities": self.costs["activities_per_day"] * self.days,
            "other": self.costs["other_total"]
        }

        return {
            "days": self.days,
            "daily_total": round(daily, 2),
            "category_totals": {
                key: round(value, 2) for key, value in categories.items()
            },
            "total": round(sum(categories.values()), 2),
            "recommended_daily_limit": round(daily * 1.10, 2)
        }


def calculate_trip_budget(days, accommodation_per_day, food_per_day,
                          transport_per_day, activities_per_day, other_total=0):

    budget = TripBudget(
        days,
        accommodation_per_day,
        food_per_day,
        transport_per_day,
        activities_per_day,
        other_total
    )

    return budget.calculate()