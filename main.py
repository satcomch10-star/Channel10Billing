import sys

from PySide6.QtWidgets import QApplication

from database import Database
from login import LoginWindow


def main():

    db = Database()
    db.initialize()
    db.close()

    app = QApplication(sys.argv)

    window = LoginWindow()

    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()