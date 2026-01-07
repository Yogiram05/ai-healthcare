from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

def create_sample_medical_bill():
    pdf_file = "sample_bill.pdf"
    c = canvas.Canvas(pdf_file, pagesize=letter)
    width, height = letter
    
    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(1*inch, height - 1*inch, "MEDICAL BILL")
    
    # Hospital Info
    c.setFont("Helvetica-Bold", 12)
    c.drawString(1*inch, height - 1.5*inch, "Apollo Hospital")
    c.setFont("Helvetica", 10)
    c.drawString(1*inch, height - 1.7*inch, "123 Health Street, Chennai, TN 600001")
    c.drawString(1*inch, height - 1.9*inch, "Phone: (044) 1234-5678")
    
    # Patient Info
    c.setFont("Helvetica-Bold", 12)
    c.drawString(1*inch, height - 2.5*inch, "Patient Information:")
    c.setFont("Helvetica", 10)
    c.drawString(1*inch, height - 2.7*inch, "Name: Rajesh Kumar")
    c.drawString(1*inch, height - 2.9*inch, "DOB: 05/15/1985")
    c.drawString(1*inch, height - 3.1*inch, "Patient ID: P123456")
    c.drawString(1*inch, height - 3.3*inch, "Address: 456 Main Road, Chennai")
    
    # Bill Details
    c.setFont("Helvetica-Bold", 12)
    c.drawString(1*inch, height - 4*inch, "Bill Details:")
    c.setFont("Helvetica", 10)
    c.drawString(1*inch, height - 4.2*inch, "Date: January 3, 2026")
    c.drawString(1*inch, height - 4.4*inch, "Bill Number: INV-2026-001")
    
    # Services
    c.setFont("Helvetica-Bold", 11)
    c.drawString(1*inch, height - 5*inch, "Services Rendered:")
    c.setFont("Helvetica", 10)
    
    services = [
        ("Consultation", "Rs. 500"),
        ("Blood Test - Complete Blood Count", "Rs. 800"),
        ("X-Ray Chest", "Rs. 1200"),
        ("Medication - Antibiotics", "Rs. 350"),
        ("Room Charges (1 day)", "Rs. 2000")
    ]
    
    y_pos = height - 5.3*inch
    for service, price in services:
        c.drawString(1.2*inch, y_pos, f"• {service}")
        c.drawString(5*inch, y_pos, price)
        y_pos -= 0.25*inch
    
    # Total
    c.setFont("Helvetica-Bold", 12)
    c.drawString(1*inch, y_pos - 0.3*inch, "Total Amount:")
    c.drawString(5*inch, y_pos - 0.3*inch, "Rs. 4,850")
    
    # Payment Info
    c.setFont("Helvetica", 9)
    c.drawString(1*inch, 1.5*inch, "Payment Method: Insurance - Star Health")
    c.drawString(1*inch, 1.3*inch, "Insurance ID: SH987654321")
    c.drawString(1*inch, 1.1*inch, "Claim Reference: CLM-2026-0123")
    
    c.save()
    print(f"✅ Created {pdf_file}")

if __name__ == "__main__":
    create_sample_medical_bill()
