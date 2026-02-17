from flask import Flask, jsonify, request, Response
#from response import Response
import json

app = Flask(__name__)

# 假資料
tasks = [
    {"id": 1, "task": "學習 Python"},
    {"id": 2, "task": "寫 Flask API"}
]

# GET - 取得所有任務
@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

# GET - 取得單一任務
@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    task = next((t for t in tasks if t["id"] == task_id), None)
    if task:
        return jsonify(task)
    else:
        return jsonify({"error": "Task not found"}), 404

# POST - 新增任務


@app.route('/tasks', methods=['POST'])
def create_task():
    data = request.get_json()
    new_task = {
        "id": len(tasks) + 1,
        "task": data.get("task")
    }
    tasks.append(new_task)

    # 使用 Response + json.dumps + ensure_ascii=False
    return Response(
        json.dumps(new_task, ensure_ascii=False),
        status=201,
        mimetype="application/json; charset=utf-8"
    )


if __name__ == '__main__':
    app.run(debug=True)
