from app.services.gst_service import GSTService


class InvoiceService:

    @staticmethod
    def calculate_row(qty, rate, gst):

        return GSTService.calculate_line(
            qty,
            rate,
            gst
        )

    @staticmethod
    def calculate_invoice(rows):

        return GSTService.calculate_invoice(rows)
        from app.services.gst_service import GSTService


class InvoiceService:

    @staticmethod
    def calculate_row(qty, rate, gst):
        return GSTService.calculate_line(qty, rate, gst)

    @staticmethod
    def calculate_invoice(rows):
        return GSTService.calculate_totals(rows)