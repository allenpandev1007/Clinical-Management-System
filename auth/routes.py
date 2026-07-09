from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required, current_user

from auth.models import User
from auth.forms import validate_registration, validate_login

auth_bp = Blueprint("auth", __name__, template_folder="../templates/auth")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard_redirect"))

    if request.method == "POST":
        errors = validate_registration(request.form, role="patient")
        if errors:
            for e in errors:
                flash(e, "danger")
            return render_template("auth/register.html")

        user = User.create(
            name=request.form["name"].strip(),
            email=request.form["email"].strip().lower(),
            password=request.form["password"],
            role="patient",
            department=request.form.get("department"),
            phone=request.form.get("phone"),
        )
        if user is None:
            flash("An account with that email already exists.", "danger")
            return render_template("auth/register.html")

        flash("Registration successful. Please log in.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html")

@auth_bp.route("/doctor-register", methods=["GET", "POST"])
def doctor_register():

    if request.method == "POST":
        errors = validate_registration(request.form, role="doctor")
        if errors:
            for e in errors:
                flash(e, "danger")
            return render_template("auth/doctor_register.html")

        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()
        password = request.form["password"]
        department = request.form["department"].strip()
        phone = request.form["phone"]

        doctor = User.create(
            name=name,
            email=email,
            password=password,
            role="doctor",
            department=department,
            phone=phone
        )

        if doctor is None:
            flash("An account with that email already exists.", "danger")
            return render_template("auth/doctor_register.html")

        flash("Doctor registration successful.")
        return redirect(url_for("auth.login"))

    return render_template("auth/doctor_register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard_redirect"))

    if request.method == "POST":
        errors = validate_login(request.form)
        if errors:
            for e in errors:
                flash(e, "danger")
            return render_template("auth/login.html")

        email = request.form["email"].strip().lower()
        password = request.form["password"]
        user = User.get_by_email(email)

        if user is None or not user.check_password(password):
            flash("Invalid email or password.", "danger")
            return render_template("auth/login.html")

        login_user(user)
        flash(f"Welcome back, {user.name}!", "success")
        return redirect(url_for("dashboard_redirect"))

    return render_template("auth/login.html")


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("auth.login"))
