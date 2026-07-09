from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user

from utils import json_store
from utils.decorators import role_required
from auth.models import User

admin_bp = Blueprint("admin", __name__, template_folder="../templates/admin")


@admin_bp.route("/dashboard")
@login_required
@role_required("admin")
def dashboard():
    stats = {
        "patients": len(json_store.find("users", role="patient")),
        "doctors": len(json_store.find("users", role="doctor")),
        "appointments": len(json_store.read_all("appointments")),
        "payments": len(json_store.read_all("payments")),
        "departments": len(json_store.read_all("departments")),
    }
    return render_template("admin/dashboard.html", stats=stats)


@admin_bp.route("/users")
@login_required
@role_required("admin")
def users():
    all_users = User.all()
    return render_template("admin/users.html", users=all_users)


@admin_bp.route("/departments", methods=["GET", "POST"])
@login_required
@role_required("admin")
def departments():
    if request.method == "POST":
        json_store.insert("departments", {
            "name": request.form["name"],
            "description": request.form.get("description", ""),
        })
        flash("Department added.", "success")
        return redirect(url_for("admin.departments"))

    depts = json_store.read_all("departments")
    return render_template("admin/departments.html", departments=depts)


@admin_bp.route("/departments/<int:dept_id>/delete", methods=["POST"])
@login_required
@role_required("admin")
def delete_department(dept_id):
    json_store.delete("departments", dept_id)
    flash("Department removed.", "info")
    return redirect(url_for("admin.departments"))
