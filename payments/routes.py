from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user

from utils import json_store
from utils.decorators import role_required
from auth.models import User

payments_bp = Blueprint("payments", __name__, template_folder="../templates/payments")

COLLECTION = "payments"


@payments_bp.route("/")
@login_required
def list_payments():
    if current_user.role == "patient":
        records = json_store.find(COLLECTION, patient_id=current_user.id)
    else:
        records = json_store.read_all(COLLECTION)

    for r in records:
        patient = User.get(r.get("patient_id"))
        r["patient_name"] = patient.name if patient else "Unknown"

    return render_template("payments/list.html", payments=records)


@payments_bp.route("/pay", methods=["GET", "POST"])
@login_required
@role_required("patient", "admin")
def pay():
    if request.method == "POST":
        # Feature reserved for future implementation: real payment gateway integration.
        json_store.insert(COLLECTION, {
            "patient_id": current_user.id if current_user.role == "patient" else int(request.form["patient_id"]),
            "amount": request.form.get("amount", "0"),
            "purpose": request.form.get("purpose", ""),
            "status": "paid",  # simulated success
        })
        flash("Payment recorded successfully (simulated).", "success")
        return redirect(url_for("payments.list_payments"))

    patients = User.all(role="patient") if current_user.role == "admin" else []
    return render_template("payments/pay.html", patients=patients)
