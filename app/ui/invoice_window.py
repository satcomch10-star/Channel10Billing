from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QComboBox,
    QDateEdit,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QLineEdit
)

from PySide6.QtCore import QDate

from app.utils.invoice_number import InvoiceNumber


class InvoiceWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("GST Service Invoice")
        self.resize(1100,700)

        self.invoice = InvoiceNumber()

        self.build_ui()

    def build_ui(self):

        layout = QVBoxLayout()

        # --------------------------
        # Heading
        # --------------------------

        heading = QLabel("GST SERVICE INVOICE")
        heading.setStyleSheet("""
            font-size:24px;
            font-weight:bold;
        """)

        layout.addWidget(heading)

        # --------------------------
        # Invoice Details
        # --------------------------

        top = QHBoxLayout()

        top.addWidget(QLabel("Invoice No"))

        self.invoice_no = QLineEdit()

        self.invoice_no.setReadOnly(True)

        self.invoice_no.setText(
            self.invoice.get_next_number()
        )

        top.addWidget(self.invoice_no)

        top.addWidget(QLabel("Date"))

        self.date = QDateEdit()

        self.date.setDate(QDate.currentDate())

        top.addWidget(self.date)

        top.addWidget(QLabel("Customer"))

        self.customer = QComboBox()

        self.customer.addItem("Select Customer")

        top.addWidget(self.customer)

        layout.addLayout(top)

        # --------------------------
        # Invoice Items
        # --------------------------

        self.table = QTableWidget()

        self.table.setColumnCount(6)

        self.table.setHorizontalHeaderLabels([
            "Service",
            "Qty",
            "Rate",
            "GST %",
            "Amount",
            "Remarks"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        layout.addWidget(self.table)

        # --------------------------
        # Totals
        # --------------------------

        totalLayout = QHBoxLayout()

        totalLayout.addStretch()

        self.total = QLabel("Grand Total : ₹0.00")

        self.total.setStyleSheet("""
            font-size:20px;
            font-weight:bold;
        """)

        totalLayout.addWidget(self.total)

        layout.addLayout(totalLayout)

        # --------------------------
        # Buttons
        # --------------------------

        buttons = QHBoxLayout()

        self.addRow = QPushButton("Add Row")

        self.save = QPushButton("Save Invoice")

        self.print = QPushButton("Print")

        buttons.addWidget(self.addRow)
        buttons.addWidget(self.save)
        buttons.addWidget(self.print)

        layout.addLayout(buttons)

        self.setLayout(layout)