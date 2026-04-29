from flask import Flask, jsonify, render_template
from monitor import get_system_stats, check_alerts

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/stats")
def stats():
    stats = get_system_stats()
    check_alerts(stats)  
    return jsonify(stats)

@app.route("/alerts")
def alerts():
    stats = get_system_stats()
    return jsonify(check_alerts(stats))

if __name__ == "__main__":
    app.run(debug=True)