import logging
from flask import Blueprint, request, jsonify

auth_bp = Blueprint('auth_bp', __name__)

# Temporary static credentials
VALID_USERNAME = "zander"
VALID_PASSWORD = "zander123"

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()

    if not data or 'username' not in data or 'password' not in data:
        logging.warning("Login attempt with missing fields")
        return jsonify({"message": "Username and password are required"}), 400

    username = data['username']
    password = data['password']

    if username == VALID_USERNAME and password == VALID_PASSWORD:
        logging.info(f"Successful login for user: {username}")
        return jsonify({"message": "Login successful"}), 200
    else:
        logging.warning(f"Failed login attempt for user: {username}")
        return jsonify({"message": "Invalid username or password"}), 401
