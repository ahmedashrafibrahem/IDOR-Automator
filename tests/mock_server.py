from flask import Flask, jsonify, request
import threading

app = Flask(__name__)

# Valid users data
users = {
    "100": {"name": "Alice", "role": "user", "secret": "alice_secret_data"},
    "101": {"name": "Bob", "role": "user", "secret": "bob_secret_data"},
    "102": {"name": "Charlie", "role": "user", "secret": "charlie_secret_data"},
}

@app.route('/api/users/<user_id>', methods=['GET'])
def get_user(user_id):
    # VULNERABLE ENDPOINT: No auth check on user_id vs current user
    # Ideally should check if request.headers.get("Authorization") matches user_id owner
    
    # Simulate Auth
    auth_header = request.headers.get("Authorization")
    if not auth_header:
        return jsonify({"error": "Unauthorized"}), 401
    
    # IDOR VULNERABILITY: We return data for ANY user_id as long as ANY valid token is present
    if user_id in users:
        return jsonify(users[user_id])
    else:
        return jsonify({"error": "User not found"}), 404

def run_server():
    app.run(port=5000)

if __name__ == "__main__":
    run_server()
