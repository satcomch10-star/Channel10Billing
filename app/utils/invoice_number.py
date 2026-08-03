from database import Database


class InvoiceNumber:

    def __init__(self):
        self.db = Database()

    def get_next_number(self):

        cur = self.db.conn.cursor()

        cur.execute("""
        SELECT invoice_no
        FROM invoices
        ORDER BY id DESC
        LIMIT 1
        """)

        row = cur.fetchone()

        if row is None:
            return "INV-000001"

        number = int(row["invoice_no"].replace("INV-", ""))

        number += 1

        return f"INV-{number:06d}"