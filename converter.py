import os
from docx import Document
from reportlab.pdfgen import canvas
import pdfplumber
import cv2
import numpy as np


# ✅ TXT → PDF
def txt_to_pdf(input_file, output_file):
    c = canvas.Canvas(output_file)

    with open(input_file, "r", encoding="utf-8") as f:
        lines = f.readlines()

    y = 800
    for line in lines:
        c.drawString(50, y, line.strip())
        y -= 15

        if y < 50:
            c.showPage()
            y = 800

    c.save()


# ✅ PDF → TXT
def pdf_to_txt(input_file, output_file):
    text = ""

    with pdfplumber.open(input_file) as pdf:
        for page in pdf.pages:
            t = page.extract_text()
            if t:
                text += t + "\n"

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(text)


# ✅ DOCX → TXT
def docx_to_txt(input_file, output_file):
    doc = Document(input_file)
    text = "\n".join([para.text for para in doc.paragraphs])

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(text)


# ✅ TXT → DOCX
def txt_to_docx(input_file, output_file):
    doc = Document()

    with open(input_file, "r", encoding="utf-8") as f:
        for line in f:
            doc.add_paragraph(line.strip())

    doc.save(output_file)


# ✅ DOCX → PDF (WITHOUT MS WORD)
def docx_to_pdf(input_file, output_file):
    doc = Document(input_file)
    c = canvas.Canvas(output_file)

    y = 800

    for para in doc.paragraphs:
        text = para.text

        lines = [text[i:i+90] for i in range(0, len(text), 90)]

        for line in lines:
            c.drawString(50, y, line)
            y -= 15

            if y < 50:
                c.showPage()
                y = 800

    c.save()


# ✅ IMAGE → REALISTIC PENCIL SKETCH (OpenCV)
def image_to_sketch(input_file, output_file):
    img = cv2.imread(input_file)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    inverted = 255 - gray

    blurred = cv2.GaussianBlur(inverted, (21, 21), 0)

    inverted_blur = 255 - blurred

    sketch = cv2.divide(gray, inverted_blur, scale=256.0)

    sketch = cv2.convertScaleAbs(sketch, alpha=1.3, beta=10)

    cv2.imwrite(output_file, sketch)