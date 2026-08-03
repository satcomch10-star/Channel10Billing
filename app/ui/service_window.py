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
    QDoubleSpinBox,
)

from app.models.service_model import ServiceModel


class ServiceWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.model = ServiceModel()
        self.selected_id = None

        self.setWindowTitle("Service Master")
        self.resize(900, 600)

        self.build_ui()
        self.load_services()

    def build_ui(self):

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Service Name"))
        self.service_name = QLineEdit()
        layout.addWidget(self.service_name)

        layout.addWidget(QLabel("SAC Code"))
        self.sac_code = QLineEdit()
        layout.addWidget(self.sac_code)

        layout.addWidget(QLabel("GST %"))
        self.gst = QDoubleSpinBox()
        self.gst.setMaximum(100)
        self.gst.setValue(18)
        layout.addWidget(self.gst)

        layout.addWidget(QLabel("Rate"))
        self.rate = QDoubleSpinBox()
        self.rate.setMaximum(99999999)
        layout.addWidget(self.rate)

        buttons = QHBoxLayout()

        self.saveButton = QPushButton("Save")
        self.updateButton = QPushButton("Update")
        self.deleteButton = QPushButton("Delete")

        self.saveButton.clicked.connect(self.save_service)
        self.updateButton.clicked.connect(self.update_service)
        self.deleteButton.clicked.connect(self.delete_service)

        buttons.addWidget(self.saveButton)
        buttons.addWidget(self.updateButton)
        buttons.addWidget(self.deleteButton)

        layout.addLayout(buttons)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels([
            "ID",
            "Service",
            "SAC",
            "GST %",
            "Rate"
        ])

        self.table.cellClicked.connect(self.select_service)

        layout.addWidget(QLabel("Saved Services"))
        layout.addWidget(self.table)

        self.setLayout(layout)

    def load_services(self):

        rows = self.model.get_services()

        self.table.setRowCount(len(rows))

        for r, row in enumerate(rows):

            self.table.setItem(r,0,QTableWidgetItem(str(row["id"])))
            self.table.setItem(r,1,QTableWidgetItem(row["service_name"]))
            self.table.setItem(r,2,QTableWidgetItem(row["sac_code"] or ""))
            self.table.setItem(r,3,QTableWidgetItem(str(row["gst_percent"])))
            self.table.setItem(r,4,QTableWidgetItem(str(row["rate"])))

    def clear_form(self):

        self.selected_id = None

        self.service_name.clear()
        self.sac_code.clear()
        self.gst.setValue(18)
        self.rate.setValue(0)

    def save_service(self):

        if self.service_name.text().strip()=="":
            QMessageBox.warning(
                self,
                "Required",
                "Please enter Service Name."
            )
            return

        self.model.add_service(
            self.service_name.text(),
            self.sac_code.text(),
            self.gst.value(),
            self.rate.value()
        )

        QMessageBox.information(
            self,
            "Success",
            "Service Saved."
        )

        self.clear_form()
        self.load_services()

    def select_service(self,row,column):

        self.selected_id = int(
            self.table.item(row,0).text()
        )

        self.service_name.setText(
            self.table.item(row,1).text()
        )

        self.sac_code.setText(
            self.table.item(row,2).text()
        )

        self.gst.setValue(
            float(self.table.item(row,3).text())
        )

        self.rate.setValue(
            float(self.table.item(row,4).text())
        )

    def update_service(self):

        if self.selected_id is None:
            QMessageBox.warning(
                self,
                "Select",
                "Select a service first."
            )
            return

        self.model.update_service(
            self.selected_id,
            self.service_name.text(),
            self.sac_code.text(),
            self.gst.value(),
            self.rate.value()
        )

        QMessageBox.information(
            self,
            "Updated",
            "Service Updated."
        )

        self.clear_form()
        self.load_services()

    def delete_service(self):

        if self.selected_id is None:
            QMessageBox.warning(
                self,
                "Select",
                "Select a service first."
            )
            return

        self.model.delete_service(
            self.selected_id
        )

        QMessageBox.information(
            self,
            "Deleted",
            "Service Deleted."
        )

        self.clear_form()
        self.load_services()