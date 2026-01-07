from ocr_engine import extract_text_from_pdf
from bill_parser import parse_bill
from claim_rules import claim_decision
from phi_redaction import redact_phi
import json

pdf_path = "sample_bill.pdf"

print("📄 Extracting text...")
text = extract_text_from_pdf(pdf_path)

print("🔍 Parsing bill...")
bill_data = parse_bill(text)

print("🛡️ Applying claim rules...")
claim_result = claim_decision(bill_data)

print("🔒 Redacting PHI...")
safe_text = redact_phi(text)

final_output = {
    "bill_data": bill_data,
    "claim_result": claim_result
}

# Save outputs
with open("output.json", "w") as f:
    json.dump(final_output, f, indent=4)

with open("redacted.txt", "w") as f:
    f.write(safe_text)

print("✅ Processing completed")
print(json.dumps(final_output, indent=4))
