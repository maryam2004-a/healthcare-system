def mark_invoice_paid(invoice):
    invoice.is_paid = True
    invoice.save()