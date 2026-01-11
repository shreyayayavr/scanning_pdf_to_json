def link_documents(documents):
    invoices = [d for d in documents if d["document_type"] == "invoice"]

    for d in documents:
        if d["document_type"] == "delivery_order" and invoices:
            inv = invoices[0]["extracted_fields"]
            d["extracted_fields"]["Invoice Number"] = inv["Invoice Number"]
            d["extracted_fields"]["Invoice Amount"] = inv["Invoice Amount"]

    return documents
