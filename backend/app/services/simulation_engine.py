from .loan_engine import calculate_amortization
from .investment_engine import compare_investment_vs_rent
from .opportunity_cost import opportunity_cost_loan_vs_tbill

def run_simulation(scenario: str, params: dict):
    if scenario == "car_loan_vs_save":
        return opportunity_cost_loan_vs_tbill(
            loan_amount=params.get("car_price", 2500000),
            loan_rate=18.0,
            tbill_rate=13.0,
            months=params.get("loan_term_months", 60)
        )
    elif scenario == "mortgage_vs_tbill":
        return compare_investment_vs_rent(
            property_price=params.get("property_price", 5000000),
            annual_rental_income=params.get("annual_rent", 300000),
            tbill_rate=params.get("tbill_rate", 13.0),
            years=params.get("years", 5)
        )
    elif scenario == "10m_apartment_vs_invest":
        return opportunity_cost_loan_vs_tbill(
            loan_amount=10000000,
            loan_rate=params.get("loan_rate", 15.0),
            tbill_rate=params.get("tbill_rate", 13.0),
            months=params.get("months", 120)
        )
    else:
        raise ValueError("Unknown scenario")
