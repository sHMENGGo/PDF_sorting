import os
import shutil
import pytesseract
from pdf2image import convert_from_path

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Poppler do the conversion of scanned pdfs to text
poppler_path = r"C:\Users\jayso\Downloads\Poppler\Release-25.12.0-0\poppler-25.12.0\Library\bin"

SOURCE_DIR = "./all_files"
DEST_MAPPING = {
    "case": "./CASE",
    "memorandum": "./MEMORANDUM",
    "subpoena": "./SUBPOENA"
}

# Create destination folders if they don't exist
for folder in DEST_MAPPING.values():
    os.makedirs(folder, exist_ok=True)

def process_pdfs():
    for filename in os.listdir(SOURCE_DIR):
        if filename.lower().endswith(".pdf"):
            file_path = os.path.join(SOURCE_DIR, filename)
            print(f"Processing: {filename}...")

            try:
                # Convert only the first page to save time/memory
                images = convert_from_path(file_path, poppler_path=poppler_path, dpi=300, first_page=1, last_page=1)

                if images:
                    # Perform OCR on the first page
                    text = pytesseract.image_to_string(images[0])

                    # Check for keywords
                    found = False
                    for keyword, dest_folder in DEST_MAPPING.items():
                        if keyword.lower() in text.lower():
                            shutil.move(file_path, os.path.join(dest_folder, filename))
                            print(f"Moved to: {dest_folder}")
                            found = True
                            break
                    
                    if not found:
                        shutil.move(file_path, os.path.join("./UNKNOWN", filename))
                        print(f"No keywords found in {filename}. Moved to UNKNOWN folder.")
                              
            except Exception as e:
                print(f"Error processing {filename}: {e}")

if __name__ == "__main__":
    process_pdfs()
