pytesseract.pytesseract.tesseract_cmd = 'C:\users\pc\.conda\envs\cyberbullying\lib\site-packages\tesseract.exe'
import pytesseract
from PIL import Image
from openpyxl import Workbook

# Load the image using PIL
img = Image.open('1903.png')

# Extract text from the image using pytesseract
text = pytesseract.image_to_string(img)

# Convert the text into a list of rows
rows = text.split('\n')

# Remove any empty rows
rows = [row for row in rows if row.strip()]

# Split each row into cells
cells = [row.split('\t') for row in rows]

# Create a new Excel workbook and sheet
workbook = Workbook()
sheet = workbook.active

# Write the cells to the sheet
for row in cells:
    sheet.append(row)

# Save the workbook to an Excel file
workbook.save('table.xlsx')
