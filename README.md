# 📄 Placement Question Bank Converter

> **A production-ready web application that automates the conversion of placement question documents into a structured Placement System (PS) import format with optional image extraction and batch processing.**

Built using **Python**, **Flask**, **PyMuPDF**, **Pandas**, **HTML/CSS/JavaScript**, and **Regular Expressions** to eliminate repetitive question bank preparation inside the **Training and Placement Cell**.

---

## 📸 Application Preview

<p align="center">

<img width="1919" height="871" alt="image" src="https://github.com/user-attachments/assets/52b739d1-cb73-4ac5-8beb-c7fbc577dd11" />


<br><br>

<img width="1917" height="864" alt="image" src="https://github.com/user-attachments/assets/c05aa3f3-a6da-45d2-aaec-07aa26757300" />


<br><br>

<img width="1919" height="870" alt="image" src="https://github.com/user-attachments/assets/616e9e91-d538-4e22-9d5c-09f4c8df1da5" />


</p>

---

# 🚀 Project Overview

During my internship at the **Training and Placement Cell, Bannari Amman Institute of Technology**, I observed that preparing placement question banks required a significant amount of repetitive manual work.

The team frequently had to:

- Read question PDFs manually.
- Copy every question into CSV templates.
- Enter options and correct answers individually.
- Extract embedded images separately.
- Format the data according to the Placement System import specification.
- Repeat the process for hundreds of questions across multiple documents.

These repetitive activities consumed several hours and increased the possibility of formatting errors.

To solve this problem, I designed and developed a complete web-based automation solution that converts placement question documents into structured Placement System-compatible datasets.

---

# 💡 Solution

The application automates the complete question bank preparation workflow.

## 📄 PDF Question Processing

Automatically extracts structured data from one or multiple PDF documents.

### Features

- Batch PDF Processing
- Automatic Question Detection
- Description Extraction
- MCQ Option Parsing
- Correct Answer Identification
- Embedded Image Detection
- Placement System CSV Generation
- Multiple File Processing

---

## 📦 Output Generation

Generates standardized outputs ready for direct usage.

### Features

- CSV Export
- Optional Image Extraction
- ZIP Packaging
- Consolidated Result Download
- Individual File Downloads
- Automatic File Organization

---

# 📈 Impact

The application significantly reduced manual effort in preparing placement question banks.

| Before | After |
|---------|--------|
| Manual extraction of every question | Automatic extraction |
| Manual CSV preparation | Instant CSV generation |
| Separate image handling | Automatic image extraction |
| Hours of repetitive documentation | Completed in minutes |
| High probability of formatting errors | Standardized output |

---

# 🏗 Architecture

```
                Placement Question Bank Converter

                      Flask Web Application
                              │
         ┌────────────────────┴────────────────────┐
         │                                         │
         ▼                                         ▼
    PDF Processing                         Image Extraction
         │                                         │
         ▼                                         ▼
  Question Parsing                      Embedded Image Export
         │
         ▼
    CSV Generator
         │
         ▼
 ZIP Packaging & Downloads
```

---

# ⚙ Workflow

```
Upload PDF(s)

        │

        ▼

Read PDF using PyMuPDF

        │

        ▼

Extract

• Questions
• Descriptions
• Options
• Answers
• Images (Optional)

        │

        ▼

Generate Placement System CSV

        │

        ▼

Package Images (Optional)

        │

        ▼

Create ZIP Archive

        │

        ▼

Download Results
```

---

# 🛠 Technology Stack

| Category | Technologies |
|------------|----------------|
| Programming Language | Python 3 |
| Backend Framework | Flask |
| Frontend | HTML, CSS, JavaScript |
| PDF Processing | PyMuPDF (fitz) |
| Data Processing | Pandas |
| Pattern Matching | Regular Expressions |
| File Handling | ZIP Utilities |
| Web Server | Werkzeug |

---

# 📂 Project Structure

```
placement-question-bank-converter/

├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── uploads/
├── results/
├── temp_images/
│
└── screenshots/
```

---

# 🚀 Installation

```bash
git clone https://github.com/mukeshkannanpk/placement-question-bank-converter.git

cd placement-question-bank-converter

python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate

pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

# 🔨 How to Use

1. Launch the Flask application.
2. Open the web interface.
3. Drag and drop one or multiple PDF files.
4. Select image extraction for documents containing embedded images.
5. Click **Extract Files**.
6. Download:
   - Individual CSV / ZIP outputs.
   - Consolidated ZIP containing all processed files.

---

# 🧠 Technical Highlights

- Batch processing of multiple PDF documents
- Regular expression-based structured question parsing
- Embedded image extraction using PyMuPDF
- Dynamic CSV generation using Pandas
- Secure file handling with Werkzeug
- Automatic ZIP archive generation
- Drag-and-drop upload interface
- Placement System compatible output generation
- Modular Flask backend architecture
- Local document processing with no external dependencies


---

## 👨‍💻 Author

**Mukesh Kannan P K**

Designed, developed, tested, and deployed as an end-to-end automation solution during my internship at the **Training and Placement Cell, Bannari Amman Institute of Technology**, to automate placement question bank preparation and eliminate repetitive manual documentation tasks.
