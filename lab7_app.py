from flask import Flask, jsonify, request, Response
import os
from functools import wraps

app = Flask(__name__)

# Task 2: Password code me nahi, Environment Variable se aayega
APP_USERNAME = os.environ.get("APP_USERNAME")
APP_PASSWORD = os.environ.get("APP_PASSWORD")

def check_auth(username, password):
    return username == APP_USERNAME and password == APP_PASSWORD

def authenticate():
    return Response(
        'Login Required', 401,
        {'WWW-Authenticate': 'Basic realm="Login Required"'}
    )

def requires_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth = request.authorization
        if not auth or not check_auth(auth.username, auth.password):
            return authenticate()
        return f(*args, **kwargs)
    return decorated

@app.route('/')
def home():
    return "Lab 7 - Flask App is Running. Go to /records"

@app.route('/records')
@requires_auth
def records():
    data = [
        {"id": 1, "name": "Ali", "course": "Cloud Computing"},
        {"id": 2, "name": "Ayesha", "course": "Cloud Computing"},
        {"id": 3, "name": "Ahmed", "course": "Cloud Computing"}
    ]
    return jsonify(data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)