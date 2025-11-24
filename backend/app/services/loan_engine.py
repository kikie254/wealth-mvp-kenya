from typing import List, Dict

def calculate_amortization(gross_loan: float, annual_rate: float, months: int) -> List[Dict]:
    if months <= 0:
        raise ValueError('months must be > 0')
    monthly_rate = annual_rate / 12 / 100
    if monthly_rate == 0:
        monthly_payment = gross_loan / months
    else:
        monthly_payment = gross_loan * (monthly_rate * (1 + monthly_rate)**months) / ((1 + monthly_rate)**months - 1)
    balance = gross_loan
    schedule = []
    for month in range(1, months + 1):
        interest = balance * monthly_rate
        principal = monthly_payment - interest
        balance -= principal
        schedule.append({
            "month": month,
            "payment": round(monthly_payment, 2),
            "principal": round(principal, 2),
            "interest": round(interest, 2),
            "balance": round(max(balance,0.0), 2)
        })
    return schedule
