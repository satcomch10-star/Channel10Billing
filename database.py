import sqlite3
import bcrypt

from config import DATABASE_FILE, COMPANY


class Database:

    def __init__(self):
        self.conn = sqlite3.connect(DATABASE_FILE)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()

    def create_tables(self):

        self.cursor.executescript("""

        CREATE TABLE IF NOT EXISTS company(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT,
            cin TEXT,
            gstin TEXT,
            pan TEXT,
            address TEXT
        );

        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password_hash TEXT,
            full_name TEXT,
            role TEXT,
            active INTEGER DEFAULT 1
        );

        CREATE TABLE IF NOT EXISTS customers(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            company_name TEXT,
            gstin TEXT,
            phone TEXT,
            email TEXT
        );

        CREATE TABLE IF NOT EXISTS services(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            service_name TEXT NOT NULL,
            sac_code TEXT,
            gst_percent REAL,
            rate REAL
        );

        CREATE TABLE IF NOT EXISTS invoices(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            invoice_no TEXT UNIQUE,
            invoice_date TEXT,
            customer_id INTEGER,
            subtotal REAL,
            cgst REAL,
            sgst REAL,
            igst REAL,
            grand_total REAL
        );

        CREATE TABLE IF NOT EXISTS invoice_items(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            invoice_id INTEGER,
            service_id INTEGER,
            qty REAL,
            rate REAL,
            gst_percent REAL,
            amount REAL
        );

        """)

        self.conn.commit()

    def seed_company(self):

        self.cursor.execute("SELECT COUNT(*) FROM company")

        if self.cursor.fetchone()[0] == 0:

            self.cursor.execute("""
            INSERT INTO company
            (company_name,cin,gstin,pan,address)
            VALUES(?,?,?,?,?)
            """, (
                COMPANY["name"],
                COMPANY["cin"],
                COMPANY["gstin"],
                COMPANY["pan"],
                COMPANY["address"]
            ))

            self.conn.commit()

    def seed_admin(self):

        self.cursor.execute(
            "SELECT COUNT(*) FROM users WHERE username='admin'"
        )

        if self.cursor.fetchone()[0] == 0:

            password = bcrypt.hashpw(
                "admin123".encode(),
                bcrypt.gensalt()
            ).decode()

            self.cursor.execute("""
            INSERT INTO users
            (username,password_hash,full_name,role)
            VALUES(?,?,?,?)
            """, (
                "admin",
                password,
                "Administrator",
                "Admin"
            ))

            self.conn.commit()

    def initialize(self):

        self.create_tables()
        self.seed_company()
        self.seed_admin()

    def close(self):
        self.conn.close()


if __name__ == "__main__":

    db = Database()
    db.initialize()
    db.close()

    print("Database initialized successfully.")