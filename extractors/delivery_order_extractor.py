from azure_client import get_client
import re

def extract_delivery_order(pdf_path):
    client = get_client()

    with open(pdf_path, "rb") as f:
        poller = client.begin_analyze_document(
            model_id="prebuilt-document",
            document=f
        )

    result = poller.result()
    text = (result.content or "")

    def find(patterns):
        for p in patterns:
            m = re.search(p, text, re.IGNORECASE)
            if m:
                return m.group(1)
        return ""

    return {
        "Delivery Order Number": find([
            r"(?:delivery\s*(?:order|challan)|do|dc|bol|bill\s*of\s*lading)\s*(?:no|#)?\s*[:\-]?\s*([A-Z0-9\-\/]+)"
        ]),
        "Delivery Order Date": find([
            r"(?:date|dated)\s*[:\-]?\s*([A-Za-z]+\s+\d{1,2},\s+\d{4})"
        ]),
        "Invoice Number": "",
        "Invoice Amount": ""
    }
