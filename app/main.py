from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

@app.route("/")
def home():
    return """
    <h1>Welcome to Wealth Management Platform</h1>
    <h2>Application Status: Running</h2>
    <p>Environment: Development</p>
    <p>Database: MySQL</p>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}

@app.route("/customers")
def customers():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM customers")
    data = cursor.fetchall()

    cursor.close()
    connection.close()

    return data

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)