"""User 'model' backed by the JSON store, wired into Flask-Login."""
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from utils import json_store

COLLECTION = "users"


class User(UserMixin):
    def __init__(self, record):
        self.id = record["id"]
        self.name = record.get("name")
        self.email = record.get("email")
        self.role = record.get("role","patient") # 'patient' | 'doctor' | 'admin' - changed to Patient
        self.password_hash = record.get("password_hash")
        self.department = record.get("department")
        self.phone = record.get("phone")

    # --- Flask-Login required ---
    def get_id(self):
        return str(self.id)

    # --- password helpers ---
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    # --- lookups ---
    @staticmethod
    def get(user_id):
        record = json_store.get_by_id(COLLECTION, user_id)
        return User(record) if record else None

    @staticmethod
    def get_by_email(email):
        record = json_store.find_one(COLLECTION, email=email)
        return User(record) if record else None

    @staticmethod
    def create(name, email, password, role, department=None, phone=None):
        if User.get_by_email(email):
            return None  # already exists
        record = {
            "name": name,
            "email": email,
            "password_hash": generate_password_hash(password),
            "role": role,
            "department": department,
            "phone": phone,
        }
        saved = json_store.insert(COLLECTION, record)
        return User(saved)

    @staticmethod
    def all(role=None):
        records = json_store.find(COLLECTION, role=role) if role else json_store.read_all(COLLECTION)
        return [User(r) for r in records]
