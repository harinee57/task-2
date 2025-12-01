from fpdf import FPDF
import csv

# Read CSV
data = []
with open('data.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        data.append(row)

# Analyze data
total_students = len(data)
average_score = sum(int(student['Score']) for student in data) / total_students
highest_score = max(int(student['Score']) for student in data)
lowest_score = min(int(student['Score']) for student in data)

# Generate PDF
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", 'B', 16)

pdf.cell(0, 10, "Student Performance Report", ln=True, align="C")
pdf.ln(10)

pdf.set_font("Arial", '', 12)
pdf.cell(0, 10, f"Total Students: {total_students}", ln=True)
pdf.cell(0, 10, f"Average Score: {average_score:.2f}", ln=True)
pdf.cell(0, 10, f"Highest Score: {highest_score}", ln=True)
pdf.cell(0, 10, f"Lowest Score: {lowest_score}", ln=True)
pdf.ln(10)

pdf.set_font("Arial", 'B', 12)
pdf.cell(50, 10, "Name", 1)
pdf.cell(30, 10, "Score", 1)
pdf.cell(30, 10, "Grade", 1)
pdf.ln()

pdf.set_font("Arial", '', 12)
for student in data:
    pdf.cell(50, 10, student['Name'], 1)
    pdf.cell(30, 10, student['Score'], 1)
    pdf.cell(30, 10, student['Grade'], 1)
    pdf.ln()

pdf.output("Student_Report.pdf")
print("PDF report generated successfully!")
