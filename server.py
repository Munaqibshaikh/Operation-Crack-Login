from flask import Flask, request, jsonify, session
import os
import hmac

app = Flask(__name__)

app.secret_key = os.environ.get("CTF_SECRET_KEY")

CTF_USERNAME = os.environ.get("CTF_USERNAME")
CTF_PASSWORD = os.environ.get("CTF_PASSWORD")
CTF_FLAG = os.environ.get("CTF_FLAG")


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Operation Crack Login API",
        "status": "running"
    })


@app.route("/login", methods=["POST"])
def login():

    username = request.form.get("username", "")
    password = request.form.get("password", "")

    if not all([
        app.secret_key,
        CTF_USERNAME,
        CTF_PASSWORD,
        CTF_FLAG
    ]):
        return jsonify({
            "message": "Challenge configuration missing"
        }), 503

    if (
        hmac.compare_digest(username, CTF_USERNAME)
        and hmac.compare_digest(password, CTF_PASSWORD)
    ):
        session.clear()
        session["authenticated"] = True

        return jsonify({
            "success": True,
            "message": "Access granted"
        })

    return jsonify({
        "success": False,
        "message": "Authentication failed"
    }), 401


@app.route("/flag", methods=["GET"])
def get_flag():

    if not session.get("authenticated"):
        return jsonify({
            "message": "Unauthorized"
        }), 401

    return jsonify({
        "flag": CTF_FLAG
    })


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
