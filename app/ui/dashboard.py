from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QHBoxLayout,
    QVBoxLayout,
    QFrame,
)

from app.ui.customer_window import CustomerWindow
from app.ui.service_window import ServiceWindow
from app.ui.invoice_window import InvoiceWindow


class DashboardWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.customer_window = None
        self.service_window = None
        self.invoice_window = None

        self.setWindowTitle("Channel 10 Billing & Accounts Manager")
        self.resize(1300, 750)

        self.build_ui()

    def build_ui(self):

        central = QWidget()
        self.setCentralWidget(central)

        main = QHBoxLayout()

        # Left Menu
        left = QFrame()
        left.setFixedWidth(230)
        left.setStyleSheet("background:#1f2937;")

        menu = QVBoxLayout()

        title = QLabel("CHANNEL 10")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            color:white;
            font-size:24px;
            font-weight:bold;
            padding:20px;
        """)

        menu.addWidget(title)

        buttons = [
            ("Customers", self.open_customers),
            ("Services", self.open_services),
            ("GST Invoice", self.open_invoice),
        ]

        for text, func in buttons:
            btn = QPushButton(text)
            btn.setMinimumHeight(45)
            btn.clicked.connect(func)

            btn.setStyleSheet("""
                QPushButton{
                    background:#374151;
                    color:white;
                    border:none;
                    text-align:left;
                    padding-left:20px;
                }

                QPushButton:hover{
                    background:#2563EB;
                }
            """)

            menu.addWidget(btn)

        menu.addStretch()

        left.setLayout(menu)

        # Right Side
        right = QWidget()

        rightLayout = QVBoxLayout()

        welcome = QLabel("Welcome to Channel 10 Billing System")
        welcome.setStyleSheet("""
            font-size:26px;
            font-weight:bold;
        """)

        rightLayout.addWidget(welcome)
        rightLayout.addStretch()

        right.setLayout(rightLayout)

        main.addWidget(left)
        main.addWidget(right)

        central.setLayout(main)

    def open_customers(self):
        if self.customer_window is None:
            self.customer_window = CustomerWindow()

        self.customer_window.show()

    def open_services(self):
        if self.service_window is None:
            self.service_window = ServiceWindow()

        self.service_window.show()

    def open_invoice(self):
        if self.invoice_window is None:
            self.invoice_window = InvoiceWindow()

        self.invoice_window.show()