from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

class ReportGenerator:
    def __init__(self, output_dir="reports"):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

    def generate_pdf_report(self, findings, filename="IDOR_Report.pdf"):
        path = os.path.join(self.output_dir, filename)
        c = canvas.Canvas(path, pagesize=letter)
        w, h = letter

        c.setFont("Helvetica-Bold", 16)
        c.drawString(100, h - 50, "IDOR Automator Report")
        
        c.setFont("Helvetica", 12)
        y = h - 80
        
        if not findings:
            c.drawString(100, y, "No vulnerabilities detected.")
        else:
            for finding in findings:
                if y < 100:
                    c.showPage()
                    y = h - 50
                
                c.drawString(100, y, f"Vulnerability detected at: {finding.get('url')}")
                y -= 20
                c.drawString(120, y, f"Mutation: {finding.get('mutation')}")
                y -= 20
                c.drawString(120, y, f"Status: {finding.get('status')}")
                y -= 30

        c.save()
        return path
