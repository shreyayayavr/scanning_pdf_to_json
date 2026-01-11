from azure_client import get_client

def extract_purchase_order(pdf_path):
    client = get_client()

    with open(pdf_path, "rb") as f:
        poller = client.begin_analyze_document(
            model_id="prebuilt-document",
            document=f
        )

    result = poller.result()

    def find(keys):
        for kv in result.key_value_pairs:
            if kv.key and kv.value:
                if any(k in kv.key.content.lower() for k in keys):
                    return kv.value.content
        return ""

    return {
        "Purchase Order Number": find(["purchase order", "po number"]),
        "Purchase Order Date": find(["date"]),
        "Purchase Order Amount": find(["total", "amount"]),
        "Customer Name": find(["customer", "buyer"]),
        "Items": []
    }
