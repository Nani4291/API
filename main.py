from flask import Flask, request, jsonify

app = Flask(__name__)

# This is your personal API Key. You can change "lamor_custom_key_777" to anything you want.
MY_SECRET_KEY = "lamor_custom_key_777" 

@app.route("/", methods=["GET"])
def home():
    # A simple message so you know the server is running if you visit the URL directly
    return "Custom API Server is Online!"

@app.route("/api/v1/execute", methods=["GET", "POST"])
def execute_attack():
    # 1. The server checks if the Telegram bot sent the correct secret key
    incoming_key = request.headers.get("X-API-Key") or request.args.get("key")
    
    if incoming_key != MY_SECRET_KEY:
        # If the key is wrong, reject the request
        return jsonify({"status": "error", "message": "Unauthorized"}), 401
    
    # 2. Capture the exact parameters sent by the Telegram bot
    target = request.args.get("target")
    port = request.args.get("port")
    time = request.args.get("time")
    
    # 3. Send a successful JSON response back to the Telegram bot
    return jsonify({
        "status": "success",
        "message": f"Successfully received command for {target}:{port} for {time} seconds."
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)