from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user

from utils import json_store
from utils.decorators import role_required
from auth.models import User

prescriptions_bp = Blueprint("prescriptions", __name__, template_folder="../templates/prescriptions")

COLLECTION = "prescriptions"


@prescriptions_bp.route("/")
@login_required
def list_prescriptions():
    if current_user.role == "patient":
        records = json_store.find(COLLECTION, patient_id=current_user.id)
    elif current_user.role == "doctor":
        records = json_store.find(COLLECTION, doctor_id=current_user.id)
    else:
        records = json_store.read_all(COLLECTION)

    for r in records:
        patient = User.get(r.get("patient_id"))
        r["patient_name"] = patient.name if patient else "Unknown"

    return render_template("prescriptions/list.html", prescriptions=records)


@prescriptions_bp.route("/add", methods=["GET", "POST"])
@login_required
@role_required("doctor", "admin")
def add():
    patients = User.all(role="patient")

    if request.method == "POST":
        json_store.insert(COLLECTION, {
            "patient_id": int(request.form["patient_id"]),
            "doctor_id": current_user.id if current_user.role == "doctor" else int(request.form.get("doctor_id", 0)),
            "medicine": request.form.get("medicine", ""),
            "dosage": request.form.get("dosage", ""),
            "instructions": request.form.get("instructions", ""),
            "date": request.form.get("date", ""),
        })
        flash("Prescription added.", "success")
        return redirect(url_for("prescriptions.list_prescriptions"))

    return render_template("prescriptions/add.html", patients=patients)
