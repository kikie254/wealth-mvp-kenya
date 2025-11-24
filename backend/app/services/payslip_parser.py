import csv
from io import StringIO

def parse_payslip_csv(content: str) -> dict:
    f = StringIO(content)
    reader = csv.DictReader(f)
    row = next(reader)
    mapping = {
        "gross_pay": float(row.get("Gross Pay", 0) or 0),
        "net_pay": float(row.get("Net Pay", 0) or 0),
        "PAYE": float(row.get("PAYE", 0) or 0),
        "NSSF": float(row.get("NSSF", 0) or 0),
        "NHIF": float(row.get("NHIF", 0) or 0),
        "SACCO": float(row.get("SACCO", 0) or 0),
        "Loan Deduction": float(row.get("Loan Deduction", 0) or 0),
        "Allowances": float(row.get("Allowances", 0) or 0)
    }
    return mapping
