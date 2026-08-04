class GSTService:
    """GST calculation helper."""

    @staticmethod
    def calculate_line(qty, rate, gst_percent):
        qty = float(qty)
        rate = float(rate)
        gst_percent = float(gst_percent)

        taxable = qty * rate
        gst = taxable * gst_percent / 100
        total = taxable + gst

        return {
            "taxable": round(taxable, 2),
            "gst": round(gst, 2),
            "total": round(total, 2),
        }

    @staticmethod
    def calculate_totals(rows):
        subtotal = 0
        gst_total = 0

        for row in rows:
            subtotal += row["taxable"]
            gst_total += row["gst"]

        return {
            "subtotal": round(subtotal, 2),
            "cgst": round(gst_total / 2, 2),
            "sgst": round(gst_total / 2, 2),
            "igst": 0.00,
            "grand_total": round(subtotal + gst_total, 2),
        }