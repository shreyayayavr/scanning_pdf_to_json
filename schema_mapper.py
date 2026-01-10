import re

def extract_field(text, field_name):
    patterns = {
        "Invoice Number": r"Invoice\s*(?:#|No\.?)\s*[:\-]?\s*(\S+)",
        "Invoice Date": r"Invoice Date\s*[:\-]?\s*([A-Za-z0-9,\/\- ]+)",
        "Invoice Amount": r"Total\s*[:\-]?\s*\$?([\d,\.]+)",
        "Customer Name": r"Bill To\s*[:\-]?\s*(.+)",

        "Sales Order Number": r"(SO[-\w]+)",
        "Sales Order Date": r"Order Date\s*[:\-]?\s*([A-Za-z0-9,\/\- ]+)",
        "Sales Order Amount": r"Total\s*[:\-]?\s*\$?([\d,\.]+)",

        "Purchase Order Number": r"(PO[-\w]+)",
        "Purchase Order Date": r"PO Date\s*[:\-]?\s*([A-Za-z0-9,\/\- ]+)",
        "Purchase Order Amount": r"Total\s*[:\-]?\s*\$?([\d,\.]+)",

        "Delivery Order Number": r"(BOL[-\w]+)",
        "Delivery Order Date": r"Date\s*[:\-]?\s*([A-Za-z0-9,\/\- ]+)"
    }

    pattern = patterns.get(field_name)
    if not pattern:
        return ""

    match = re.search(pattern, text, re.IGNORECASE)
    if not match:
        return ""

    # SAFE: if regex has capture groups → group(1), else group(0)
    return match.group(1).strip() if match.lastindex else match.group(0).strip()
