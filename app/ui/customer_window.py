from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QMessageBox,
    QTableWidget,
    QTableWidgetItem,
    QHBoxLayout,
)

from app.models.customer_model import CustomerModel


class CustomerWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.model = CustomerModel()
        self.selected_id = None

        self.setWindowTitle("Customer Master")
        self.resize(900, 600)

        self.build_ui()
        self.load_customers()

    def build_ui(self):

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Customer Name"))
        self.name = QLineEdit()
        layout.addWidget(self.name)

        layout.addWidget(QLabel("Company Name"))
        self.company = QLineEdit()
        layout.addWidget(self.company)

        layout.addWidget(QLabel("GSTIN"))
        self.gstin = QLineEdit()
        layout.addWidget(self.gstin)

        layout.addWidget(QLabel("Phone"))
        self.phone = QLineEdit()
        layout.addWidget(self.phone)

        layout.addWidget(QLabel("Email"))
        self.email = QLineEdit()
        layout.addWidget(self.email)

        button_layout = QHBoxLayout()

        self.saveButton = QPushButton("Save")
        self.updateButton = QPushButton("Update")
        self.deleteButton = QPushButton("Delete")

        self.saveButton.clicked.connect(self.save_customer)
        self.updateButton.clicked.connect(self.update_customer)
        self.deleteButton.clicked.connect(self.delete_customer)

        button_layout.addWidget(self.saveButton)
        button_layout.addWidget(self.updateButton)
        button_layout.addWidget(self.deleteButton)

        layout.addLayout(button_layout)

        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "ID",
            "Customer",
            "Company",
            "GSTIN",
            "Phone",
            "Email"
        ])

        self.table.cellClicked.connect(self.select_customer)

        layout.addWidget(QLabel("Saved Customers"))
        layout.addWidget(self.table)

        self.setLayout(layout)

    def load_customers(self):

        rows = self.model.get_customers()

        self.table.setRowCount(len(rows))

        for row_no, row in enumerate(rows):

            self.table.setItem(row_no, 0, QTableWidgetItem(str(row["id"])))
            self.table.setItem(row_no, 1, QTableWidgetItem(row["customer_name"] or ""))
            self.table.setItem(row_no, 2, QTableWidgetItem(row["company_name"] or ""))
            self.table.setItem(row_no, 3, QTableWidgetItem(row["gstin"] or ""))
            self.table.setItem(row_no, 4, QTableWidgetItem(row["phone"] or ""))
            self.table.setItem(row_no, 5, QTableWidgetItem(row["email"] or ""))

    def clear_form(self):
        self.selected_id = None
        self.name.clear()
        self.company.clear()
        self.gstin.clear()
        self.phone.clear()
        self.email.clear()

    def save_customer(self):

        if self.name.text().strip() == "":
            QMessageBox.warning(self, "Required", "Customer Name is required.")
            return

        self.model.add_customer(
            self.name.text(),
            self.company.text(),
            self.gstin.text(),
            self.phone.text(),
            self.email.text()
        )

        QMessageBox.information(self, "Success", "Customer saved successfully.")

        self.clear_form()
        self.load_customers()

    def select_customer(self, row, column):

        self.selected_id = int(self.table.item(row, 0).text())

        self.name.setText(self.table.item(row, 1).text())
        self.company.setText(self.table.item(row, 2).text())
        self.gstin.setText(self.table.item(row, 3).text())
        self.phone.setText(self.table.item(row, 4).text())
        self.email.setText(self.table.item(row, 5).text())

    def update_customer(self):

        if self.selected_id is None:
            QMessageBox.warning(self, "Select", "Please select a customer.")
            return

        self.model.update_customer(
            self.selected_id,
            self.name.text(),
            self.company.text(),
            self.gstin.text(),
            self.phone.text(),
            self.email.text()
        )

        QMessageBox.information(self, "Updated", "Customer updated successfully.")

        self.clear_form()
        self.load_customers()

    def delete_customer(self):

        if self.selected_id is None:
            QMessageBox.warning(self, "Select", "Please select a customer.")
            return

        self.model.delete_customer(self.selected_id)

        QMessageBox.information(self, "Deleted", "Customer deleted successfully.")

        self.clear_form()
        self.load_customers()