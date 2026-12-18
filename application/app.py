from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>DevOps Project Dashboard</h1>
    <h2>Welcome!</h2>
    <p>Application Status: Running</p>
    <p>Environment: Development</p>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "DevOps Project Dashboard"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
