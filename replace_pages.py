"""
PDF Page Replacement Tool
-------------------------
This script replaces specific pages in a PDF with pages from other PDFs.
Example: Replace page 15 and page 16 of input.pdf with replacement15.pdf and replacement16.pdf.
"""

from PyPDF2 import PdfReader, PdfWriter

# File paths (adjust to your folder structure)
original_pdf = r"input.pdf" #Original Pdf which you want to replace
replacement15_pdf = r"replacement15.pdf"
replacement16_pdf = r"replacement16.pdf"
output_pdf = r"Result.pdf"

# Load the PDFs
reader = PdfReader(original_pdf)
replacement15_reader = PdfReader(replacement15_pdf)
replacement16_reader = PdfReader(replacement16_pdf)

# Create a writer object to build the new PDF
writer = PdfWriter()

# Step 1: Add all pages before page 15 (index 0–13 → pages 1–14)
for page_num in range(0, 14):
    writer.add_page(reader.pages[page_num])

# Step 2: Replace page 15 with the first page of replacement15.pdf
writer.add_page(replacement15_reader.pages[0])

# Step 3: Replace page 16 with the first page of replacement16.pdf
writer.add_page(replacement16_reader.pages[0])

# Step 4: Add the rest of the original PDF (from page 17 onward)
for page_num in range(16, len(reader.pages)):
    writer.add_page(reader.pages[page_num])

# Step 5: Save the new PDF
with open(output_pdf, "wb") as f:
    writer.write(f)

print("✅ PDF created successfully: page 15 and 16 replaced!")
