from flask import Blueprint, render_template
from flask_login import login_required, current_user

from utils import json_store
from utils.decorators import role_required
from auth.models import User

doctor_bp = Blueprint("doctor", __name__, template_folder="../templates/doctor")


@doctor_bp.route("/dashboard")
@login_required
@role_required("doctor")
def dashboard():
    appointments = json_store.find("appointments", doctor_id=current_user.id)
    for a in appointments:
        patient = User.get(a.get("patient_id"))
        a["patient_name"] = patient.name if patient else "Unknown"

    records = json_store.find("medical_records", doctor_id=current_user.id)
    prescriptions = json_store.find("prescriptions", doctor_id=current_user.id)
    notifications = json_store.find("notifications", user_id=current_user.id, read=False)

    return render_template(
        "doctor/dashboard.html",
        appointments=appointments,
        records=records,
        prescriptions=prescriptions,
        unread_notifications=len(notifications),
    )
