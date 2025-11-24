import os, json
PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(PROJECT_ROOT, '..', 'data')
os.makedirs(DATA_DIR, exist_ok=True)
personas = [
    {
      "name": "County Clerk Caroline",
      "payslip": { "gross": 95000, "net": 62000, "sacco": 7000, "loan_deduction": 12000 },
      "snapshot": { "assets": 200000, "liabilities": 850000, "monthly_expenses": 58000 }
    },
    {
      "name": "Dr. Kamau",
      "payslip": { "gross": 180000, "net": 130000, "sacco": 0, "loan_deduction": 0 },
      "snapshot": { "assets": 500000, "liabilities": 0, "monthly_expenses": 90000 }
    },
    {
      "name": "Subaru Samuel",
      "payslip": { "gross": 160000, "net": 115000, "sacco": 5000, "loan_deduction": 0 },
      "snapshot": { "assets": 400000, "liabilities": 0, "monthly_expenses": 100000 }
    },
    {
      "name": "Apartment Angela",
      "payslip": { "gross": 220000, "net": 160000, "sacco": 10000, "loan_deduction": 0 },
      "snapshot": { "assets": 3000000, "liabilities": 0, "monthly_expenses": 120000 }
    },
    {
      "name": "SACCO Max",
      "payslip": { "gross": 140000, "net": 95000, "sacco": 18000, "loan_deduction": 12000 },
      "snapshot": { "assets": 900000, "liabilities": 1200000, "monthly_expenses": 70000 }
    }
]
with open(os.path.join(DATA_DIR, 'demo_personas.json'), 'w', encoding='utf-8') as f:
    json.dump(personas, f, indent=2)
print('Wrote', os.path.join(DATA_DIR, 'demo_personas.json'))
