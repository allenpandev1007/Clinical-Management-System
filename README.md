# Hospital Management System — MVP Skeleton

A complete, runnable Flask MVP using **JSON files instead of a database**
for storage. Built with Flask Blueprints, Flask-Login for auth, and
Jinja + Bootstrap templates.

## What's inside
- Auth (register / login / logout) with hashed passwords, 3 roles: `patient`, `doctor`, `admin`
- Role-based dashboards
- Appointments (book, view, update status, cancel)
- Medical Records (view, add)
- Prescriptions (view, add)
- Payments (view, simulated "pay")
- Notifications
- Admin: manage users, manage departments

Data is stored as plain JSON files in `data/` (e.g. `data/users.json`,
`data/appointments.json`, etc.) via the helper in `utils/json_store.py`.
No database server needed. This is intentionally simple — swap
`utils/json_store.py` for real SQLAlchemy models later without touching
route logic much, since all data access goes through that one module.

## Setup (2 minutes)

1. Extract this zip.
2. Open a terminal inside the extracted `project/` folder.
3. Create a virtual environment (recommended):
   ```
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```
4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
5. Seed sample data (creates data/*.json with demo users):
   ```
   python seed_data.py
   ```
6. Run the app:
   ```
   python app.py
   ```
7. Open http://127.0.0.1:5000 in your browser.

## Demo logins (after running seed_data.py)

| Role    | Email                  | Password   |
|---------|-------------------------|-----------|
| Admin   | admin@hospital.com      | admin123  |
| Doctor  | doctor1@hospital.com    | doctor123 |
| Doctor  | doctor2@hospital.com    | doctor123 |
| Patient | patient1@hospital.com   | patient123|
| Patient | patient2@hospital.com   | patient123|

You can also register new accounts directly from the app.

## Project structure

```
project/
├── app.py                 # App factory, blueprint registration, core routes
├── config.py               # Config (secret key, data dir)
├── seed_data.py             # Populates data/*.json with sample records
├── requirements.txt
├── data/                    # JSON "database" files (auto-created)
├── utils/
│   ├── json_store.py        # Generic JSON read/write/CRUD helpers
│   └── decorators.py        # @role_required decorator
├── auth/                     # models.py (User), forms.py, routes.py
├── patient/ doctor/ admin/    # dashboards & admin management routes
├── appointments/ medical_records/ prescriptions/ payments/ notifications/
│                                # each has its own routes.py
├── templates/                # Jinja templates, mirrors the folders above
└── static/css, static/js
```

## Notes / things marked for future work
- Payments use a simulated "pay" flow (no real gateway) — clearly marked in the code and UI.
- `utils/json_store.py` is not safe for high-concurrency writes; fine for MVP/dev use.
- No CSRF protection or rate limiting yet — add Flask-WTF / Flask-Limiter before production.
- Passwords are hashed with Werkzeug's `generate_password_hash` (good default, no extra deps).

## Resetting data
Just re-run `python seed_data.py` at any time to wipe and reseed all JSON files.
