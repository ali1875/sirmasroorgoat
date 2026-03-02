from flask import Flask, request, jsonify
app = Flask(__name__)
# GET request
@app.route('/users', methods=['GET'])
def get_users():
    users = [
{"id": 1, "name": "Ali"},
{"id": 2, "name": "Sara"},
{"id": 3, "name": "Talal"},
{"id": 4, "name": "Areeba"},
{"id": 3, "name": "Aleena"}
]
    return jsonify(users)
# GET request with parameter
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = {"id": user_id, "name": "Ali"}
    return jsonify(user)
# POST request
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    new_user = {
"id": 3,
"name": data.get('name')
}
    return jsonify(new_user), 201

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)