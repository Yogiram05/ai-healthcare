def claim_decision(bill_data):
    amount = bill_data.get("total_amount", 0)

    if amount <= 10000:
        return {
            "claim_status": "Eligible",
            "confidence": 0.92
        }
    elif amount <= 20000:
        return {
            "claim_status": "Query",
            "confidence": 0.75
        }
    else:
        return {
            "claim_status": "Reject",
            "confidence": 0.60
        }
