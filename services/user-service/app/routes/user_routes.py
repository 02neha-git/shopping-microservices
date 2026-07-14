from flask import Blueprint
from app.controllers.user_controller import (
    home,
    health,
    register_user
)

user_bp = Blueprint("user", __name__)

user_bp.route("/", methods=["GET"])(home)
user_bp.route("/health", methods=["GET"])(health)
user_bp.route("/users/register", methods=["POST"])(register_user)