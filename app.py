import os
from flask import Flask, render_template, request, send_file
from converter import *

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/convert", methods=["POST"])
def convert_file():
    file = request.files["file"]
    conversion_type = request.form["conversion_type"]

    # Save file
    input_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(input_path)

    filename = file.filename
    name, ext = os.path.splitext(filename)

    # Output file naming
    if conversion_type == "txt_to_pdf":
        output_filename = name + ".pdf"

    elif conversion_type == "pdf_to_txt":
        output_filename = name + ".txt"

    elif conversion_type == "docx_to_txt":
        output_filename = name + ".txt"

    elif conversion_type == "txt_to_docx":
        output_filename = name + ".docx"

    elif conversion_type == "docx_to_pdf":
        output_filename = name + ".pdf"

    elif conversion_type == "image_sketch":
        output_filename = name + "_sketch.jpg"

    else:
        return "Invalid conversion type"

    output_path = os.path.join(OUTPUT_FOLDER, output_filename)

    # Conversion logic
    if conversion_type == "txt_to_pdf":
        txt_to_pdf(input_path, output_path)

    elif conversion_type == "pdf_to_txt":
        pdf_to_txt(input_path, output_path)

    elif conversion_type == "docx_to_txt":
        docx_to_txt(input_path, output_path)

    elif conversion_type == "txt_to_docx":
        txt_to_docx(input_path, output_path)

    elif conversion_type == "docx_to_pdf":
        docx_to_pdf(input_path, output_path)

    elif conversion_type == "image_sketch":
        image_to_sketch(input_path, output_path)

    return send_file(output_path, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)