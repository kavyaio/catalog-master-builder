import pytesseract
from pdf2image import convert_from_bytes
import streamlit as st
import pdfplumber
import pandas as pd
from io import BytesIO
import re
import sys

if sys.platform.startswith('win'):
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


st.set_page_config(page_title="Product Master Builder", layout="wide")

st.title("📦 Product Master Builder")

uploaded_files = st.file_uploader(
    "Upload PDF files",
    type=["pdf"],
    accept_multiple_files=True
)

products = []

def extract_taparia_products(text, filename):

    found_products = []

    lines = text.split("\n")

    current_category = ""

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Detect category headings
        if (
            len(line) > 5
            and line.upper() == line
            and not re.search(r"\d", line)
        ):
            current_category = line.title()
            continue

        # Product row
        match = re.search(
            r"^([A-Z0-9\/\-]+)\s+(.+?)\s+(\d+)\s+(\d+)\s+(\d+)$",
            line
        )

        if match:

            model = match.group(1)

            description = match.group(2)

            price = match.group(5)

            product_name = (
                current_category
                if current_category
                else description
            )

            found_products.append({
                "Product Name": product_name,
                "Brand": "Taparia",
                "Category": current_category,
                "Product Model": model,
                "Price": price,
                "Stock": "In Stock",
                "Description": description,
                "Specifications": "",
                "Image Name": "",
                "Image Path": "",
                "Source File": filename
            })

    return found_products

def extract_gravity_products(text, filename):

    found_products = []

    lines = text.split("\n")

    current_category = ""

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Category lines
        if (
            len(line) > 3
            and not re.search(r"\d+\.\d+$", line)
            and not re.search(r"\d{10}", line)
            and len(line.split()) < 6
        ):
            current_category = line
            continue

        # Product with numeric price
        match = re.search(
            r"^([A-Z0-9\-\/]+)\s+(.+?)\s+(\d{10})\s+(\d+\.\d+)$",
            line
        )

        if match:

            model = match.group(1)
            description = match.group(2)
            price = match.group(4)

            found_products.append({
                "Product Name": description,
                "Brand": "Gravity",
                "Category": current_category,
                "Product Model": model,
                "Price": price,
                "Stock": "In Stock",
                "Description": description,
                "Specifications": "",
                "Image Name": "",
                "Image Path": "",
                "Source File": filename
            })

        # ON DEMAND products
        match2 = re.search(
            r"^([A-Z0-9\-\/]+)\s+(.+?)\s+(\d{10})\s+ON DEMAND$",
            line
        )

        if match2:

            model = match2.group(1)
            description = match2.group(2)

            found_products.append({
                "Product Name": description,
                "Brand": "Gravity",
                "Category": current_category,
                "Product Model": model,
                "Price": "ON DEMAND",
                "Stock": "In Stock",
                "Description": description,
                "Specifications": "",
                "Image Name": "",
                "Image Path": "",
                "Source File": filename
            })

    return found_products
def extract_ralliwolf_products(text, filename):

    found_products = []

    blocks = text.split("MODEL NAME")

    current_category = "Power Tools"

    product_keywords = [
        "DRIVER DRILL",
        "IMPACT WRENCH",
        "BRUSHLESS ANGLE GRINDER",
        "AIR INFLATOR",
        "VACUUM CLEANER",
        "JUMP STARTER",
        "ROTARY DRILL",
        "PLAIN DRILL",
        "COMPACT DRILL",
        "IMPACT DRILL",
        "SCREW DRIVER DRILL",
        "IMPACT DRIVER",
        "DIE GRINDER",
        "ANGLE GRINDER",
        "ROTARY HAMMER",
        "DEMOLITION HAMMER",
        "PRESSURE WASHER",
        "CONCRETE VIBRATOR",
        "WALL CHASER",
        "MARBLE CUTTER",
        "CIRCULAR SAW",
        "CHAIN SAW",
        "HEAT GUN",
        "ELECTRIC BLOWER",
        "POLISHER",
        "PLANER",
        "ROUTER",
        "JIG SAW",
        "CUT OFF MACHINE",
        "BENCH GRINDER"
    ]

    for block in blocks[1:]:

        block = block.strip()

        if len(block) < 20:
            continue

        model_match = re.search(
            r":\s*([A-Z0-9\-\/]+)",
            block
        )

        if not model_match:
            continue

        model = model_match.group(1)

        model_upper = model.upper()

        product_name = "Unknown Product"

        # Cordless Tools

        if model_upper.startswith("RCD"):
            product_name = "Driver Drill"

        elif model_upper.startswith("RIW"):
            product_name = "Impact Wrench"

        elif model_upper.startswith("RCG"):
            product_name = "Brushless Angle Grinder"

        elif model_upper.startswith("RCAI"):
            product_name = "Air Inflator"

        elif model_upper.startswith("RCVC"):
            product_name = "Vacuum Cleaner"

        elif model_upper.startswith("RJS"):
            product_name = "Jump Starter Cum Inflator"

        # Electric Drills

        elif model_upper in ["RW10", "RED10"]:
            product_name = "Rotary Drill"

        elif model_upper == "RD10":
            product_name = "Plain Drill"

        elif model_upper == "12110":
            product_name = "Compact Drill"

        elif model_upper in ["16130", "18130", "RW13"]:
            product_name = "Impact Drill"

        elif model_upper == "RW-SD10":
            product_name = "Screw Driver Drill"

        elif model_upper == "RID6":
            product_name = "Impact Driver"

        # Die Grinder

        elif model_upper.startswith("RDG"):
            product_name = "Die Grinder"

        # Angle Grinder

        elif (
            model_upper.startswith("RG")
            or model_upper.startswith("RF")
            or model_upper.startswith("AG")
        ):
            product_name = "Angle Grinder"

        # Hammer Series

        elif model_upper.startswith("RW-22H"):
            product_name = "Rotary Hammer"

        elif model_upper.startswith("RW-26H"):
            product_name = "Demolition Hammer"

        elif model_upper.startswith("RW-5EH"):
            product_name = "Rotary Hammer"

        elif model_upper.startswith("RW-15H"):
            product_name = "Concrete Vibrator"

        # Pressure Washers

        elif (
            model_upper.startswith("RHP")
            or model_upper.startswith("RW-CV")
        ):
            product_name = "Pressure Washer"

        # Wall Chaser

        elif model_upper.startswith("RWS"):
            product_name = "Wall Chaser"

        # Marble Cutter

        elif model_upper.startswith("RMS"):
            product_name = "Marble Cutter"
if uploaded_files:

    for file in uploaded_files:

        text = ""

        try:
            with pdfplumber.open(file) as pdf:

                page_count = len(pdf.pages)

            # OCR TEST FOR IMAGE PDFs

            if "Ralli" in file.name or "Wolf" in file.name:

                file_bytes = file.getvalue()

                st.write("📦 PDF Size:", len(file_bytes))

                images = convert_from_bytes(
                    file_bytes,
                    first_page=1,
                    last_page=10,
                    dpi=400,
                    grayscale=True
                )
                for i, img in enumerate(images):
                    img.save(f"debug_page_{i+1}.jpg")
                st.write("🖼️ Images Generated:", len(images))

                for i, img in enumerate(images):

                    custom_config = r'--oem 3 --psm 4'

                    from PIL import Image

                    width, height = img.size

                    left_half = img.crop((0, 0, width // 2, height))

                    right_half = img.crop((width // 2, 0, width, height))

                    left_text = pytesseract.image_to_string(
                        left_half,
                        config=custom_config
                    )

                    right_text = pytesseract.image_to_string(
                        right_half,
                        config=custom_config
                    )

                    page_text = left_text + "\n" + right_text
                    if i == 1:
                        st.text(page_text[:5000])

                    st.write(
                        f"Page {i+1} OCR Characters:",
                        len(page_text)
                    )

                    text += page_text + "\n"
            else:

                with pdfplumber.open(file) as pdf:

                    for page in pdf.pages:

                        page_text = page.extract_text()

                        if page_text:
                            text += page_text + "\n"

            # TAPARIA
            if "Tapari" in file.name or "Taparia" in file.name:
                st.text(text[:5000])
                taparia_products = extract_taparia_products(
                    text,
                    file.name
                )

                products.extend(taparia_products)

            # GRAVITY
            if "Gravity" in file.name:

                gravity_products = extract_gravity_products(
                    text,
                    file.name
                )

                products.extend(gravity_products)
            # RALLI WOLF
            # RALLI WOLF
            if "Ralli" in file.name or "Wolf" in file.name:

                st.success("Ralli Wolf file detected")

                ralli_products = extract_ralliwolf_products(
                    text,
                    file.name
                )

                products.extend(ralli_products)
            # DEBUG PREVIEW
            # DEBUG PREVIEW

            st.subheader(file.name)

            st.write("📄 Pages Found:", page_count)

            st.write("📝 Characters Extracted:", len(text))

            st.write("🔍 First 1000 Characters:")

            st.text(text[:1000])

            st.write("🔍 Raw Text Preview:")

            st.text(text[:20000])

        except Exception as e:

            st.error(f"{file.name}: {e}")

    if products:

        df = pd.DataFrame(products)

        st.success(f"{len(df)} products extracted")

        edited_df = st.data_editor(
            df,
            use_container_width=True,
            num_rows="dynamic"
        )

        output = BytesIO()

        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            edited_df.to_excel(writer, index=False)

        st.download_button(
            "📥 Download Product Master Excel",
            data=output.getvalue(),
            file_name="Product_Master.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    else:

        st.warning("No products extracted.")