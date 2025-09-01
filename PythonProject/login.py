from flask import Flask, jsonify, request
import requests as re


app = Flask(__name__)

@app.route('/login', methods=['GET'])
def login():
    username = request.args.get('username')
    password = request.args.get('password')
    with open('users.txt', 'r') as f:
        users = f.readlines()
    user_names = [line.split(':')[0] for line in users]
    passwords = [line.split(':')[1].strip() for line in users]
    if username in user_names:
        index = user_names.index(username)
        if passwords[index] == password:
            return jsonify({"message": "Login successful"}), 200
        else:
            return jsonify({"message": "Invalid credentials"}), 401
    else:
        return jsonify({"message": "User not found"}), 404
    
@app.route('/users', methods=['GET'])
def get_users():
    with open('users.txt', 'r') as f:
        users = f.readlines()
    user_list = [line.strip() for line in users]
    return jsonify({"users": user_list}), 200

@app.route('/add_user', methods=['POST'])
def add_user():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if username and password:
        with open('users.txt', 'a') as f:
            f.write(f"{username}:{password}\n")
        return jsonify({"message": f"User {username} added successfully"}), 201
    else:
        return jsonify({"message": "Invalid input"}), 400
    
@app.route('/update_user', methods=['PUT'])
def update_user():
    data = request.get_json()
    username = data.get('username')
    old_password = data.get('old_password')
    new_password = data.get('new_password')
    if username is None or old_password is None or new_password is None:
        return jsonify({"message": "Username and old password and new password are required"}), 400
    response = re.get(f'http://localhost:5000/login?username={username}&password={old_password}')
    if response.status_code != 200:
        return jsonify({"message": "Unauthorized"}), 401
    new_password = data.get('new_password')
    if new_password == old_password:
        return jsonify({"message": "New password cannot be the same as old password"}), 400

    if username and new_password:
        with open('users.txt', 'r') as f_read:
            users = f_read.readlines()
        with open('users.txt', 'w') as f_write:
            for line in users:
                if line.startswith(username + ':'):
                    f_write.write(f"{username}:{new_password}\n")
                else:
                    f_write.write(line)
        return jsonify({"message": f"User {username} updated successfully"}), 200
    else:
        return jsonify({"message": "Invalid input"}), 400
    
if __name__ == '__main__':
    app.run(debug=True)