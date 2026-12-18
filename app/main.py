from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to Wealth Management Platform</h1>
    <h2>Application Status: Running</h2>
    <p>Environment: Development</p>
    <p>Health Check: OK</p>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)