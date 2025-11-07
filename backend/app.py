
from flask import Flask, jsonify
import os
import mysql.connector

app = Flask(__name__)

@app.route('/')
def index():
    return jsonify({"message": "Hello from Flask backend!"})

@app.route('/db')
def db_connection():
    try:
        conn = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER', 'root'),
            password=os.environ.get('DB_PASSWORD', 'password'),
            database=os.environ.get('DB_NAME', 'testdb')
        )
        return jsonify({"status": "Connected to MySQL!"})
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
