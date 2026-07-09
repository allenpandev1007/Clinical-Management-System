import os
from flask import Flask, render_template, redirect, url_for
from flask_login import LoginManager, login_required, current_user

from config import Config
from auth.models import User

from auth.routes import auth_bp
from patient.routes import patient_bp
from doctor.routes import doctor_bp
from admin.routes import admin_bp
from appointments.routes import appointments_bp
from medical_records.routes import records_bp
from prescriptions.routes import prescriptions_bp
from payments.routes import payments_bp
from notifications.routes import notifications_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    os.makedirs(Config.DATA_DIR, exist_ok=True)

    # ---- Flask-Login setup ----
    login_manager = LoginManager()
    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "info"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.get(user_id)

    # ---- Blueprints ----
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(patient_bp, url_prefix="/patient")
    app.register_blueprint(doctor_bp, url_prefix="/doctor")
    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(appointments_bp, url_prefix="/appointments")
    app.register_blueprint(records_bp, url_prefix="/medical-records")
    app.register_blueprint(prescriptions_bp, url_prefix="/prescriptions")
    app.register_blueprint(payments_bp, url_prefix="/payments")
    app.register_blueprint(notifications_bp, url_prefix="/notifications")

    # ---- Core routes ----
    @app.route("/")
    def index():
        if current_user.is_authenticated:
            return redirect(url_for("dashboard_redirect"))
        return render_template("index.html")

    @app.route("/dashboard")
    @login_required
    def dashboard_redirect():
        """Send the logged-in user to their role-specific dashboard."""
        if current_user.role == "patient":
            return redirect(url_for("patient.dashboard"))
        elif current_user.role == "doctor":
            return redirect(url_for("doctor.dashboard"))
        elif current_user.role == "admin":
            return redirect(url_for("admin.dashboard"))
        return redirect(url_for("index"))

    # ---- Error handlers ----
    @app.errorhandler(404)
    def not_found(e):
        return render_template("errors/404.html"), 404

    @app.errorhandler(403)
    def forbidden(e):
        return render_template("errors/403.html"), 403

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
