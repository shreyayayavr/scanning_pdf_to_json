from azure_client import get_client

def detect_document_type(pdf_path):
    client = get_client()

    with open(pdf_path, "rb") as f:
        poller = client.begin_analyze_document(
            model_id="prebuilt-document",
            document=f
        )

    result = poller.result()
    text = (result.content or "").lower()

    if "sales order" in text:
        return "sales_order"
    if "purchase order" in text:
        return "purchase_order"
    if "delivery" in text or "bill of lading" in text or "challan" in text:
        return "delivery_order"
    if "invoice" in text:
        return "invoice"

    return "unknown"
