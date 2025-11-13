import csv, os
from typing import List, Dict

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "users.csv")

os.makedirs(DATA_DIR, exist_ok=True)
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "email", "dob"])

def save_user(name: str, email: str, dob: str):
    with open(DATA_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, email, dob])

def read_all_users() -> List[Dict[str, str]]:
    with open(DATA_FILE, "r") as f:
        reader = csv.DictReader(f)
        return list(reader)
