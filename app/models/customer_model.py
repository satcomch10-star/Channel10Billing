from database import Database


class CustomerModel:

    def __init__(self):
        self.db = Database()

    def add_customer(self, customer_name, company_name, gstin, phone, email):

        cur = self.db.conn.cursor()

        cur.execute("""
        INSERT INTO customers
        (customer_name, company_name, gstin, phone, email)
        VALUES (?, ?, ?, ?, ?)
        """, (
            customer_name,
            company_name,
            gstin,
            phone,
            email
        ))

        self.db.conn.commit()

    def get_customers(self):

        cur = self.db.conn.cursor()

        cur.execute("""
        SELECT *
        FROM customers
        ORDER BY customer_name
        """)

        return cur.fetchall()

    def update_customer(self, customer_id, customer_name, company_name, gstin, phone, email):

        cur = self.db.conn.cursor()

        cur.execute("""
        UPDATE customers
        SET
            customer_name=?,
            company_name=?,
            gstin=?,
            phone=?,
            email=?
        WHERE id=?
        """, (
            customer_name,
            company_name,
            gstin,
            phone,
            email,
            customer_id
        ))

        self.db.conn.commit()

    def delete_customer(self, customer_id):

        cur = self.db.conn.cursor()

        cur.execute(
            "DELETE FROM customers WHERE id=?",
            (customer_id,)
        )

        self.db.conn.commit()