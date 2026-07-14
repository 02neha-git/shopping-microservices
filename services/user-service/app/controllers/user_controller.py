from flask import jsonify, request
from app.services.user_service import create_user


def home():
    return jsonify({
        "message": "Welcome to Shopping Microservices",
        "service": "User Service"
    })


def health():
    return jsonify({
        "status": "UP",
        "service": "User Service"
    })


def register_user():
    data = request.get_json()

    response = create_user(data)

    return jsonify(response), 201