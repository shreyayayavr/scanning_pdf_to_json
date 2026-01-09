import re
from schemas.document_schemas import SCHEMAS

def extract_field(text, field_name):
    patterns = {
        "Invoice Number": r"Invoice\s*#?\s*[:\-]?\s*(\S+)",
        "Invoice Date": r"Invoice Date\s*[:\-]?\s*(.*)",
        "Invoice Amount": r"Total\s*[:\-]?\s*\$?([\d,\.]+)",
        "Customer Name": r"Bill To\s*(.*)",
        "Sales Order Number": r"SO[-\w]+",
        "Purchase Order Number": r"PO[-\w]+",
        "Purchase Order Date": r"PO Date\s*[:\-]?\s*(.*)",
        "Purchase Order Amount": r"Total\s*[:\-]?\s*\$?([\d,\.]+)",
        "Sales Order Number": r"SO[-\w]+",
        "Sales Order Date": r"Order Date\s*[:\-]?\s*(.*)",
        "Sales Order Amount": r"Total\s*[:\-]?\s*\$?([\d,\.]+)",
        "Delivery Order Number": r"BOL\s*#?\s*[:\-]?\s*(\S+)",
        "Delivery Order Date": r"Date\s*[:\-]?\s*(.*)"
    }

    pattern = patterns.get(field_name)
    if not pattern:
        return ""

    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1).strip() if match else ""
