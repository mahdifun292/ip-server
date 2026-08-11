from flask import Flask, request, jsonify

app = Flask(__name__)

last_ip = None


@app.route("/")
def home():
    return "Server OK"


@app.route("/update", methods=["POST"])
def update():
    global last_ip

    last_ip = request.headers.get(
        "X-Forwarded-For",
        request.remote_addr
    ).split(",")[0].strip()

    return jsonify({
        "ip": last_ip
    })


@app.route("/ip", methods=["GET"])
def ip():
    if last_ip is None:
        return jsonify({
            "error": "No IP received yet"
        }), 404

    return jsonify({
        "ip": last_ip
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
