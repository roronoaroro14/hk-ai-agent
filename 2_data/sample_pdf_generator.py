from fpdf import FPDF
import os

def create_sample_pdf():
    os.makedirs("2_data/raw", exist_ok=True)
    pdf_path = "2_data/raw/2025_annual_report.pdf"
    
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    # Page 1: Cover & Executive Summary
    pdf.cell(200, 10, txt="Asia Apex Logistics Ltd. - 2025 Annual Report", ln=True, align="C")
    pdf.ln(10)
    pdf.multi_cell(0, 10, txt="Executive Summary: The company achieved solid revenue growth of HK$ 120,000,000 in fiscal year 2025, driven by regional fleet expansion across Hong Kong and the Greater Bay Area.")
    
    # Page 2: Financial Highlights
    pdf.add_page()
    pdf.cell(200, 10, txt="Page 2: Financial Highlights & Debt Overview", ln=True, align="L")
    pdf.ln(5)
    pdf.multi_cell(0, 10, txt="EBITDA for 2025 stood at HK$ 18,500,000. Total assets reached HK$ 95,000,000 against total liabilities of HK$ 42,000,000. Short-term debt due within 12 months is HK$ 8,000,000.")
    
    # Page 3: Contingent Liabilities & Auditor Notes
    pdf.add_page()
    pdf.cell(200, 10, txt="Page 3: Notes to Financial Statements - Contingent Liabilities", ln=True, align="L")
    pdf.ln(5)
    pdf.multi_cell(0, 10, txt="Contingent liabilities relating to ongoing commercial litigation estimated at HK$ 1.2M. Management believes provisions are adequate. Auditor opinion is unmodified and clean.")
    
    pdf.output(pdf_path)
    print(f"Sample PDF created successfully at {pdf_path}")

if __name__ == "__main__":
    create_sample_pdf()
