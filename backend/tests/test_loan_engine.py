from app.services.loan_engine import calculate_amortization
def test_amortization_basic():
    schedule = calculate_amortization(100000, 12, 12)
    assert len(schedule) == 12
    assert round(sum(p['principal'] + p['interest'] for p in schedule),2) == round(schedule[0]['payment']*12,2)
