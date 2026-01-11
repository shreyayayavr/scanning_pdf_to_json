from azure_client import get_client

def extract_invoice(pdf_path):
    client = get_client()

    with open(pdf_path, "rb") as f:
        poller = client.begin_analyze_document(
            model_id="prebuilt-invoice",
            document=f
        )

    result = poller.result()
    doc = result.documents[0]

    def val(key):
        field = doc.fields.get(key)
        return str(field.value) if field and field.value else ""

    # items from tables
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

    def invoice_amount():
        for k in ["InvoiceTotal", "Total", "AmountDue", "SubTotal"]:
            v = val(k)
            if v:
                return v
        return ""

    return {
        "Invoice Number": val("InvoiceId"),
        "Invoice Date": val("InvoiceDate"),
        "Invoice Amount": invoice_amount(),
        "Customer Name": val("CustomerName"),
        "Sales Order Number": val("PurchaseOrder"),
        "Items": items
    }
