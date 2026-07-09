from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user

from utils import json_store

notifications_bp = Blueprint("notifications", __name__, template_folder="../templates/notifications")

COLLECTION = "notifications"


@notifications_bp.route("/")
@login_required
def list_notifications():
    records = json_store.find(COLLECTION, user_id=current_user.id)
    records.sort(key=lambda r: r.get("id", 0), reverse=True)
    return render_template("notifications/list.html", notifications=records)


@notifications_bp.route("/<int:notification_id>/read", methods=["POST"])
@login_required
def mark_read(notification_id):
    note = json_store.get_by_id(COLLECTION, notification_id)
    if note and note.get("user_id") == current_user.id:
        json_store.update(COLLECTION, notification_id, {"read": True})
    return redirect(url_for("notifications.list_notifications"))
