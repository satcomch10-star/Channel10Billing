from pathlib import Path

APP_NAME = "Channel 10 Billing & Accounts Manager"
APP_VERSION = "1.0.0"

BASE_DIR = Path(__file__).resolve().parent

DATABASE_DIR = BASE_DIR / "database"
DATABASE_DIR.mkdir(exist_ok=True)

DATABASE_FILE = DATABASE_DIR / "channel10.db"

COMPANY = {
    "name": "Channel 10 News Network Private Limited",
    "cin": "U60200WB2026PTC287231",
    "gstin": "19AANCC5793J1ZV",
    "pan": "AANCC5793J",
    "address": (
        "1/25, Arobindo Nagar, 3rd Floor,\n"
        "Jadavpur University,\n"
        "Kolkata - 700032"
    )
}