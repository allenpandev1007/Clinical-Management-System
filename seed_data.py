"""
Run this once to populate data/*.json with sample data so the app
is immediately usable after installation.

Usage:
    python seed_data.py
"""
import os
from config import DATA_DIR
from utils import json_store
from auth.models import User

os.makedirs(DATA_DIR, exist_ok=True)


def seed():
    # Wipe existing data files clean
    for collection in [
        "users", "departments", "appointments", "medical_records",
        "prescriptions", "payments", "notifications",
    ]:
        json_store.write_all(collection, [])

    # Departments
    json_store.insert("departments", {"name": "Cardiology", "description": "Heart & vascular care"})
    json_store.insert("departments", {"name": "General Medicine", "description": "General checkups & treatment"})
    json_store.insert("departments", {"name": "Pediatrics", "description": "Child healthcare"})

    # Admin
    User.create(name="System Admin", email="admin@hospital.com", password="admin123", role="admin")

    # Doctors
    doc1 = User.create(name="Dr. Sarah Lee", email="doctor1@hospital.com", password="doctor123",
                        role="doctor", department="Cardiology")
    doc2 = User.create(name="Dr. James Okoro", email="doctor2@hospital.com", password="doctor123",
                        role="doctor", department="General Medicine")

    # Patients
    pat1 = User.create(name="John Smith", email="patient1@hospital.com", password="patient123",
                        role="patient", phone="555-1000")
    pat2 = User.create(name="Emily Davis", email="patient2@hospital.com", password="patient123",
                        role="patient", phone="555-2000")

    # Sample appointment
    json_store.insert("appointments", {
        "patient_id": pat1.id, "doctor_id": doc1.id,
        "date": "2026-07-10", "time": "10:00", "reason": "Routine checkup",
        "status": "confirmed",
    })

    # Sample medical record
    json_store.insert("medical_records", {
        "patient_id": pat1.id, "doctor_id": doc1.id,
        "diagnosis": "Mild hypertension", "notes": "Advised low-sodium diet.",
        "date": "2026-06-01",
    })

    # Sample prescription
    json_store.insert("prescriptions", {
        "patient_id": pat1.id, "doctor_id": doc1.id,
        "medicine": "Amlodipine 5mg", "dosage": "Once daily",
        "instructions": "Take in the morning with food.", "date": "2026-06-01",
    })

    # Sample payment
    json_store.insert("payments", {
        "patient_id": pat1.id, "amount": "150.00", "purpose": "Consultation fee", "status": "paid",
    })

    # Sample notification
    json_store.insert("notifications", {
        "user_id": pat1.id, "message": "Your appointment on 2026-07-10 is confirmed.", "read": False,
    })

    print("Sample data seeded successfully!")
    print("\nLogin credentials:")
    print("  Admin:   admin@hospital.com / admin123")
    print("  Doctor:  doctor1@hospital.com / doctor123  (Dr. Sarah Lee)")
    print("  Doctor:  doctor2@hospital.com / doctor123  (Dr. James Okoro)")
    print("  Patient: patient1@hospital.com / patient123  (John Smith)")
    print("  Patient: patient2@hospital.com / patient123  (Emily Davis)")


if __name__ == "__main__":
    seed()
