from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QMessageBox,
)

import bcrypt

from database import Database
from app.ui.dashboard import DashboardWindow


class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.db = Database()

        self.setWindowTitle("Channel 10 Billing & Accounts Manager")
        self.setFixedSize(420, 280)

        self.build_ui()

    def build_ui(self):
        title = QLabel("CHANNEL 10")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(
            "font-size:28px;font-weight:bold;color:#1E3A8A;"
        )

        subtitle = QLabel("Billing & Accounts Manager")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.username = QLineEdit()
        self.username.setPlaceholderText("Username")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)

        login_btn = QPushButton("Login")
        login_btn.clicked.connect(self.login)

        layout = QVBoxLayout()
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(self.username)
        layout.addWidget(self.password)
        layout.addWidget(login_btn)

        self.setLayout(layout)

    def login(self):
        cur = self.db.conn.cursor()

        cur.execute(
            "SELECT * FROM users WHERE username=?",
            (self.username.text().strip(),)
        )

        user = cur.fetchone()

        if user is None:
            QMessageBox.warning(self, "Login", "Invalid Username")
            return

        if not bcrypt.checkpw(
            self.password.text().encode(),
            user["password_hash"].encode()
        ):
            QMessageBox.warning(self, "Login", "Invalid Password")
            return

        self.dashboard = DashboardWindow()
        self.dashboard.show()
        self.close()