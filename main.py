import os
import json
import zipfile
from extract_text import extract_text_from_pdf
from schema_mapper import extract_field
from schemas.document_schemas import SCHEMAS

INPUT_FOLDER = "input_files"
OUTPUT_FILE = "output_files/final_output.json"

documents = []

# Handle ZIP files
for file in os.listdir(INPUT_FOLDER):
    if file.endswith(".zip"):
        with zipfile.ZipFile(f"{INPUT_FOLDER}/{file}", 'r') as zip_ref:
            zip_ref.extractall(INPUT_FOLDER)

# Process PDFs
for file in os.listdir(INPUT_FOLDER):
    if file.endswith(".pdf"):
        print(f"\nProcessing {file}")
        doc_type = input("Enter document type (invoice / purchase_order / sales_order / delivery_order): ")

        text = extract_text_from_pdf(f"{INPUT_FOLDER}/{file}")

        extracted_fields = {}
        for field in SCHEMAS[doc_type]:
            extracted_fields[field] = extract_field(text, field)

        documents.append({
            "document_type": doc_type,
            "extracted_fields": extracted_fields
        })

final_json = {
    "documents": documents
}

with open(OUTPUT_FILE, "w") as f:
    json.dump(final_json, f, indent=2)

print("\nJSON generated successfully")
