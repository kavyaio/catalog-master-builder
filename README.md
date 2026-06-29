# 📦 Product Catalog Master Builder

A desktop-focused automation tool that processes PDF catalog sheets, performs OCR (Optical Character Recognition) on scanned text, parses specific data rows (e.g., brand-specific lines), and structures product parameters into Excel/CSV spreadsheets.

---

## 📸 Screenshots

> [!TIP]
> Add a screenshot of the Streamlit interface here:
> Save your image as `screenshot.png` inside an `images` folder in this project.
>
> ![Streamlit App Interface](images/screenshot.png)

---

## 🛠️ Features

*   📂 **Multi-File Uploads**: Drag-and-drop multiple PDF catalogs simultaneously.
*   🔍 **Advanced Tesseract OCR**: Uses pytesseract to extract text even from image-only scanned documents.
*   🧬 **Brand-Specific Parsing Rules**: Predefined regular expressions optimized to clean and structure rows for brands like *Taparia*, *Gravity*, and others.
*   📊 **Streamlit UI Grid**: Displays products in a searchable, filterable data grid for instant review.
*   📥 **Excel & CSV Exporting**: Single-click downloads of structured catalogs.

---

## 💻 Tech Stack

*   **Core Logic**: Python 3
*   **Web Interface**: Streamlit
*   **Data Structure**: Pandas
*   **PDF Extraction**: pdfplumber & pdf2image
*   **Text Recognition**: pytesseract (Tesseract OCR wrapper)

---

## ⚙️ Installation & How to Use

Get the parsing server running locally:

### 1. Prerequisites
You must install the Tesseract OCR engine on your system:
*   **Windows**: Download and run the installer from [UB-Mannheim Tesseract](https://github.com/UB-Mannheim/tesseract/wiki).
*   *Note: Update the Tesseract absolute path on line 8 of `app.py` if it differs from the default `C:\Program Files\Tesseract-OCR\tesseract.exe`.*

### 2. Setup Commands
```bash
# [1] Navigate to this project folder
cd catalog-master-builder

# [2] Install dependencies
pip install -r requirements.txt

# [3] Start the application
streamlit run app.py
```

```
 ↳  🚀 Streamlit server online!
 ↳  🌐 Dashboard opened at http://localhost:8501
```

### 3. Usage
1. Upload your product catalog PDF files.
2. Select your brand templates or view parsed data tables.
3. Click "Download Excel" or "Download CSV" to retrieve structured product grids!
