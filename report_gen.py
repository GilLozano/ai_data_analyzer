from fpdf import FPDF
from datetime import datetime
import os

class AIAnalysisReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Business Analysis Report - AI Engine', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()} - Generated on {datetime.now().strftime("%d/%m/%Y")}', 0, 0, 'C')

def generate_pdf_report(ai_text, filename="analysis_report.pdf"):
    try:
        if not os.path.exists('reports'):
            os.makedirs('reports')
        
        final_path = os.path.join('reports', filename)
        
        # Engineering tip: 'latin-1' ensures special characters such as accents and 'ñ' are correctly rendered in FPDF
        clean_text = ai_text.encode('latin-1', 'replace').decode('latin-1')
        
        pdf = AIAnalysisReport()
        pdf.add_page()
        
        # Section title
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 10, "Artificial Intelligence Conclusions:", 0, 1, 'L')
        pdf.ln(2)

        # Main content
        pdf.set_font('Arial', '', 11)
        pdf.multi_cell(0, 7, clean_text)

        pdf.output(final_path)
        print(f"✅ PDF successfully generated at: {final_path}")
        
    except Exception as e:
        print(f"❌ Error generating PDF: {e}")