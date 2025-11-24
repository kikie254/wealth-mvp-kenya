def compare_investment_vs_rent(property_price: float, annual_rental_income: float, tbill_rate: float = 13.0, years: int = 5) -> dict:
    total_rent = annual_rental_income * years
    rental_yield_pct = (annual_rental_income / property_price) * 100 if property_price else 0
    tbill_value = property_price
    for _ in range(years):
        tbill_value *= (1 + tbill_rate / 100)
    tbill_gain = tbill_value - property_price
    return {
        "rental": {
            "total_income": round(total_rent, 2),
            "annual_yield_pct": round(rental_yield_pct, 2)
        },
        "tbill": {
            "final_value": round(tbill_value, 2),
            "total_gain": round(tbill_gain, 2),
            "annual_rate": tbill_rate
        },
        "recommendation": "T-bill" if tbill_gain > total_rent else "Rental"
    }
