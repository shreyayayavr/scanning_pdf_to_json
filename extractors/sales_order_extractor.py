from azure_client import get_client

def extract_sales_order(pdf_path):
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

    items = []
    for table in result.tables:
        headers = []
        rows = []
        for cell in table.cells:
            if cell.row_index == 0:
                headers.append(cell.content)
            else:
                while len(rows) <= cell.row_index - 1:
                    rows.append({})
                rows[cell.row_index - 1][headers[cell.column_index]] = cell.content
        items.extend(rows)

    return {
        "Sales Order Number": find(["sales order", "so number"]),
        "Sales Order Date": find(["date"]),
        "Sales Order Amount": find(["total", "amount"]),
        "Customer Name": find(["customer"]),
        "Items": items
    }
