from flask import Blueprint, request, jsonify
import logging
import datetime
from config import Config
from jose import jwt #same as Flask-jwt 
#Kani akoang gegamit sir kay python 3.13 akoang gamit di compatible ang flask-jwt sa akoang interpreter

auth = Blueprint('auth', __name__)

USERNAME = "admin"
PASSWORD = "admin"

@auth.route('/login', methods = ['POST'])
def login():
    infos = request.get_json()

    if not infos or not infos.get('username') or not infos.get('password'):
        logging.warning(f"{datetime.datetime.now()} Username or Password Empty")
        return jsonify({'message': 'Username and password are required'}), 400
    
    username = infos['username']
    password = infos['password']

    if username == USERNAME and password == PASSWORD:
        token = jwt.encode({
            'username': username,
            'exp': datetime.datetime.now() + datetime.timedelta(minutes=20)
        }, Config.SECRET_KEY, algorithm = 'HS256')
        logging.info(f"{datetime.datetime.now()}[Login Successful] Username: {username}")
        logging.info(f"{datetime.datetime.now()}[Token Created] Username: {username}")
        return jsonify({f'message': 'Login Successful', 'token': token}), 200
    
    logging.warning(f"{datetime.datetime.now()} Login Failed for user: {username}")
    return jsonify({'message': 'Invalid credentials'}), 401