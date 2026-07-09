from flask import Flask, render_template, request, send_from_directory
import os 
import zipfile
import shutil
import fitz
import pandas as pd
import re
from werkzeug.utils import secure_filename

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
RESULT_FOLDER = 'results'
TEMP_IMAGE_FOLDER = 'temp_images'

# Ensure directories exist
for folder in [UPLOAD_FOLDER, RESULT_FOLDER, TEMP_IMAGE_FOLDER]:
    os.makedirs(folder, exist_ok=True)

# --- Utility: Extract CSV + Optional Images ---
def extract_from_pdf(pdf_path, output_name, with_images=False):
    pdf = fitz.open(pdf_path)
    pdf_text = "\n".join([page.get_text() for page in pdf])

    image_filenames = []
    if with_images:
        for page_num in range(len(pdf)):
            for img_index, img in enumerate(pdf[page_num].get_images(full=True), start=1):
                xref = img[0]
                base_image = pdf.extract_image(xref)
                ext = base_image["ext"]
                img_bytes = base_image["image"]
                img_name = f"{output_name}_img{page_num+1}_{img_index}.{ext}"
                img_path = os.path.join(TEMP_IMAGE_FOLDER, img_name)
                with open(img_path, "wb") as f:
                    f.write(img_bytes)
                image_filenames.append(img_path)

    # --- Extract Questions ---
    question_blocks = re.findall(r'Question:.*?(?=Question:|$)', pdf_text, re.DOTALL)
    final_data = []
    img_pointer = 0

    for i, block in enumerate(question_blocks, start=1):
        question = re.search(r'Question:\s*(.*?)(?=Description:|Image:|Options:|Answer:)', block, re.DOTALL)
        description = re.search(r'Description:\s*(.*?)(?=Image:|Options:|Answer:)', block, re.DOTALL)
        option_a = re.search(r'a\)\s*(.*)', block)
        option_b = re.search(r'b\)\s*(.*)', block)
        option_c = re.search(r'c\)\s*(.*)', block)
        option_d = re.search(r'd\)\s*(.*)', block)
        answer = re.search(r'Answer:\s*([a-dA-D])\)', block)

        image_filename = ""
        if "Image:" in block and img_pointer < len(image_filenames):
            image_filename = os.path.basename(image_filenames[img_pointer])
            img_pointer += 1

        correct_answer = answer.group(1).lower() if answer else ""
        options = {
            "a": option_a.group(1).strip() if option_a else "",
            "b": option_b.group(1).strip() if option_b else "",
            "c": option_c.group(1).strip() if option_c else "",
            "d": option_d.group(1).strip() if option_d else ""
        }
        scores = {key: ("1" if key == correct_answer else "0") for key in ['a', 'b', 'c', 'd']}

        final_data.append({
            "question": question.group(1).strip() if question else "",
            "description_if_needed": description.group(1).strip() if description else "",
            "img_file_name_if_needed": image_filename,
            "difficulty_level": "Medium",
            "max_score": "1",
            "option_1": options["a"],
            "option_1_score": scores["a"],
            "option_2": options["b"],
            "option_2_score": scores["b"],
            "option_3": options["c"],
            "option_3_score": scores["c"],
            "option_4": options["d"],
            "option_4_score": scores["d"]
        })

    csv_path = os.path.join(RESULT_FOLDER, f"{output_name}.csv")
    pd.DataFrame(final_data).to_csv(csv_path, index=False, encoding="utf-8")

    # --- If image mode, zip everything ---
    if with_images:
        zip_path = os.path.join(RESULT_FOLDER, f"{output_name}.zip")
        with zipfile.ZipFile(zip_path, 'w') as zipf:
            zipf.write(csv_path, os.path.basename(csv_path))
            for img_file in image_filenames:
                zipf.write(img_file, os.path.basename(img_file))
        return f"{output_name}.zip"
    else:
        return f"{output_name}.csv"

# --- Clean image folder after use ---
def clean_temp_images():
    shutil.rmtree(TEMP_IMAGE_FOLDER)
    os.makedirs(TEMP_IMAGE_FOLDER)

# --- Route ---
@app.route('/', methods=['GET', 'POST'])
def index():
    files_data = []
    all_result_paths = []

    if request.method == 'POST':
        uploaded_files = request.files.getlist('pdfs')
        checkbox_data = request.form.getlist('with_images[]')

        for i, file in enumerate(uploaded_files):
            if file.filename == '':
                continue
            filename = secure_filename(file.filename)
            base_name = os.path.splitext(filename)[0]
            pdf_path = os.path.join(UPLOAD_FOLDER, filename)
            file.save(pdf_path)

            with_images = str(i) in checkbox_data
            output_file = extract_from_pdf(pdf_path, base_name, with_images)
            files_data.append({
                "filename": base_name,
                "output": output_file,
                "type": "zip" if with_images else "csv"
            })
            all_result_paths.append(os.path.join(RESULT_FOLDER, output_file))

        # Make zip of all results
        master_zip = os.path.join(RESULT_FOLDER, "all_results.zip")
        with zipfile.ZipFile(master_zip, 'w') as zipf:
            for result_file in all_result_paths:
                zipf.write(result_file, os.path.basename(result_file))

        clean_temp_images()
        return render_template("index.html", files=files_data, master_zip="all_results.zip")

    return render_template("index.html", files=None)

@app.route('/download/<filename>')
def download(filename):
    return send_from_directory(RESULT_FOLDER, filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
