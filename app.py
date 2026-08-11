from flask import Flask, request, jsonify

app = Flask(__name__)

latest_ip = None


@app.route("/")
def home():
    return "IP Server is running!"


@app.route("/update", methods=["POST"])
def update():
    global latest_ip

    forwarded = request.headers.get("X-Forwarded-For")

    if forwarded:
        latest_ip = forwarded.split(",")[0].strip()
    else:
        latest_ip = request.remote_addr

    return jsonify({
        "success": True,
        "ip": latest_ip
    })


@app.route("/ip")
def get_ip():
    if latest_ip is None:
        return jsonify({
            "success": False,
            "message": "No IP received yet"
        }), 404

    return jsonify({
        "success": True,
        "ip": latest_ip
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)