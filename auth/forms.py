"""Minimal form validation helpers (no Flask-WTF dependency, kept simple)."""


def validate_registration(form, role):
    errors = []
    role = role or form.get("role")
    if not form.get("name", "").strip():
        errors.append("Name is required.")
    if not form.get("email", "").strip():
        errors.append("Email is required.")
    if not form.get("password") or len(form.get("password", "")) < 6:
        errors.append("Password must be at least 6 characters.")
    if role not in ("patient", "doctor", "admin"):
        errors.append("Invalid role selected.")
    return errors


def validate_login(form):
    errors = []
    if not form.get("email", "").strip():
        errors.append("Email is required.")
    if not form.get("password"):
        errors.append("Password is required.")
    return errors
