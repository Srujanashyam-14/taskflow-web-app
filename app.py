from flask import Flask, request, jsonify

app = Flask(__name__)

tasks = []

@app.route('/')
def home():
    return "TaskFlow Web App Running"

@app.route('/add', methods=['POST'])
def add_task():
    data = request.json
    task = data.get("task")
    tasks.append(task)
    return jsonify({"message": "Task added", "tasks": tasks})

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

if __name__ == '__main__':
    app.run(debug=True)
