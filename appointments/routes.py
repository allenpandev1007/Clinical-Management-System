from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user

from utils import json_store
from utils.decorators import role_required
from auth.models import User

appointments_bp = Blueprint("appointments", __name__, template_folder="../templates/appointments")

COLLECTION = "appointments"


@appointments_bp.route("/")
@login_required
def list_appointments():
    if current_user.role == "patient":
        records = json_store.find(COLLECTION, patient_id=current_user.id)
    elif current_user.role == "doctor":
        records = json_store.find(COLLECTION, doctor_id=current_user.id)
    else:  # admin sees everything
        records = json_store.read_all(COLLECTION)

    # attach readable names
    for r in records:
        patient = User.get(r.get("patient_id"))
        doctor = User.get(r.get("doctor_id"))
        r["patient_name"] = patient.name if patient else "Unknown"
        r["doctor_name"] = doctor.name if doctor else "Unknown"

    records.sort(key=lambda r: r.get("date", ""), reverse=True)
    return render_template("appointments/list.html", appointments=records)


@appointments_bp.route("/book", methods=["GET", "POST"])
@login_required
@role_required("patient", "admin")
def book():
    doctors = User.all(role="doctor")

    if request.method == "POST":
        doctor_id = int(request.form["doctor_id"])
        date = request.form["date"]
        time = request.form["time"]
        reason = request.form.get("reason", "")

        record = json_store.insert(COLLECTION, {
            "patient_id": current_user.id if current_user.role == "patient" else int(request.form["patient_id"]),
            "doctor_id": doctor_id,
            "date": date,
            "time": time,
            "reason": reason,
            "status": "pending",
        })

        json_store.insert("notifications", {
            "user_id": doctor_id,
            "message": f"New appointment request on {date} at {time}.",
            "read": False,
        })

        flash("Appointment requested successfully.", "success")
        return redirect(url_for("appointments.list_appointments"))

    patients = User.all(role="patient") if current_user.role == "admin" else []
    return render_template("appointments/book.html", doctors=doctors, patients=patients)


@appointments_bp.route("/<int:appointment_id>/status", methods=["POST"])
@login_required
@role_required("doctor", "admin")
def update_status(appointment_id):
    new_status = request.form.get("status", "pending")
    updated = json_store.update(COLLECTION, appointment_id, {"status": new_status})
    if updated:
        json_store.insert("notifications", {
            "user_id": updated["patient_id"],
            "message": f"Your appointment on {updated['date']} is now '{new_status}'.",
            "read": False,
        })
        flash("Appointment status updated.", "success")
    else:
        flash("Appointment not found.", "danger")
    return redirect(url_for("appointments.list_appointments"))


@appointments_bp.route("/<int:appointment_id>/delete", methods=["POST"])
@login_required
def delete(appointment_id):
    appt = json_store.get_by_id(COLLECTION, appointment_id)
    if appt and (current_user.role == "admin" or appt.get("patient_id") == current_user.id):
        json_store.delete(COLLECTION, appointment_id)
        flash("Appointment cancelled.", "info")
    else:
        flash("Not allowed.", "danger")
    return redirect(url_for("appointments.list_appointments"))
