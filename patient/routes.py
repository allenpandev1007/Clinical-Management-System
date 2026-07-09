from flask import Blueprint, render_template
from flask_login import login_required, current_user

from utils import json_store
from utils.decorators import role_required

patient_bp = Blueprint("patient", __name__, template_folder="../templates/patient")


@patient_bp.route("/dashboard")
@login_required
@role_required("patient")
def dashboard():
    appointments = json_store.find("appointments", patient_id=current_user.id)
    records = json_store.find("medical_records", patient_id=current_user.id)
    prescriptions = json_store.find("prescriptions", patient_id=current_user.id)
    payments = json_store.find("payments", patient_id=current_user.id)
    notifications = json_store.find("notifications", user_id=current_user.id, read=False)

    return render_template(
        "patient/dashboard.html",
        appointments=appointments,
        records=records,
        prescriptions=prescriptions,
        payments=payments,
        unread_notifications=len(notifications),
    )
