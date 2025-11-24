from .loan_engine import calculate_amortization

def opportunity_cost_loan_vs_tbill(loan_amount: float, loan_rate: float, tbill_rate: float = 13.0, months: int = 60) -> dict:
    loan_schedule = calculate_amortization(loan_amount, loan_rate, months)
    total_loan_interest = sum(month['interest'] for month in loan_schedule)
    years = months / 12
    tbill_final = loan_amount * ((1 + tbill_rate / 100) ** years)
    tbill_gain = tbill_final - loan_amount
    net_opportunity_cost = total_loan_interest - tbill_gain
    return {
        "loan_interest_paid": round(total_loan_interest, 2),
        "tbill_gain": round(tbill_gain, 2),
        "net_opportunity_cost": round(net_opportunity_cost, 2),
        "better_option": "Invest in T-bills" if net_opportunity_cost > 0 else "Take the loan"
    }
