import re

def parse_bill(text):
    data = {}

    # Patient Name
    name = re.search(r"Patient Name[:\-]?\s*(.*)", text)
    data["patient_name"] = name.group(1).strip() if name else "Not Found"

    # Bill Number
    bill = re.search(r"Bill No[:\-]?\s*(\w+)", text)
    data["bill_no"] = bill.group(1) if bill else "Not Found"

    # Date
    date = re.search(r"Date[:\-]?\s*(\d{2}/\d{2}/\d{4})", text)
    data["date"] = date.group(1) if date else "Not Found"

    # Total Amount
    total = re.search(r"Total Amount\s*(\d+)", text)
    data["total_amount"] = int(total.group(1)) if total else 0

    return data
