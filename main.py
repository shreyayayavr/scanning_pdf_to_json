import os, json
from doc_type_detector import detect_document_type
from extractors.invoice_extractor import extract_invoice
from extractors.purchase_order_extractor import extract_purchase_order
from extractors.sales_order_extractor import extract_sales_order
from extractors.delivery_order_extractor import extract_delivery_order
from linker.document_linker import link_documents

EXTRACTORS = {
    "invoice": extract_invoice,
    "purchase_order": extract_purchase_order,
    "sales_order": extract_sales_order,
    "delivery_order": extract_delivery_order
}

documents = []

for file in os.listdir("input_files"):
    if file.endswith(".pdf"):
        path = os.path.join("input_files", file)
        doc_type = detect_document_type(path)
        if doc_type in EXTRACTORS:
            data = EXTRACTORS[doc_type](path)
            documents.append({
                "document_type": doc_type,
                "extracted_fields": data
            })

os.makedirs("output_files", exist_ok=True)

with open("output_files/extracted_documents.json", "w") as f:
    json.dump(documents, f, indent=2)

linked = link_documents(documents)

with open("output_files/linked_documents.json", "w") as f:
    json.dump(linked, f, indent=2)
