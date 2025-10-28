from flask import Blueprint, request, jsonify
import logging
# We can use request.remote_addr instead of importing os and getting the IP manually
from datetime import datetime

auth_bp = Blueprint('auth_bp', __name__)

# static auth: CHANGED to conventional admin/password123 for easier testing
VALID_USERNAME = "admin"
VALID_PASSWORD = "password123"

# Get a logger instance
logger = logging.getLogger(__name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    # Attempt to get the remote IP address, fall back to 'Unknown'
    remote_ip = request.remote_addr if request.remote_addr else 'Unknown'

    try:
        data = request.get_json()
        # If data is None (e.g., bad Content-Type), get_json() failed
        if data is None:
            logger.warning(f"Login attempt with bad JSON payload from IP {remote_ip}.")
            return jsonify({'message': 'Invalid JSON request payload'}), 400

        username = data.get('username')
        password = data.get('password')

        # Missing fields
        if not username or not password:
            logger.warning(f"Login attempt with missing fields from user: {username} (IP {remote_ip})")
            return jsonify({'message': 'Username and password required'}), 400

        # Successful login
        if username == VALID_USERNAME and password == VALID_PASSWORD:
            # Note: We now use the standard logger instance
            logger.info(f"Successful login for user: {username} from IP {remote_ip}")
            return jsonify({'message': 'Login successful', 'user': username}), 200
        else:
            # Failed login
            logger.warning(f"Failed login attempt for user: {username} from IP {remote_ip}")
            return jsonify({'message': 'Invalid username or password.'}), 401

    except Exception as e:
        logger.error(f"Internal server error during login for IP {remote_ip}: {e}", exc_info=True)
        return jsonify({'message': 'Internal server error'}), 500