from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# 連線字串範例 (Windows + SQL Server)
server = 'localhost'
database = 'FlaskDB'
username = 'sa'       # 你的 SQL Server 帳號
password = '你的密碼'
driver = 'ODBC Driver 18 for SQL Server'

app.config['SQLALCHEMY_DATABASE_URI'] = f'mssql+pyodbc://sa:sf123456789@sky-pc/skysql?driver=ODBC+Driver+17+for+SQL+Server'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# 定義資料模型
class Task(db.Model):
    __tablename__ = 'Tasks'
    id = db.Column(db.Integer, primary_key=True)
    task = db.Column(db.String(255), nullable=False)

# 初始化 DB (第一次用)
with app.app_context():
    db.create_all()

# GET 所有任務
@app.route('/tasks', methods=['GET'])
def get_tasks():
    tasks = Task.query.all()
    return jsonify([{"id": t.id, "task": t.task} for t in tasks])

# POST 新增任務
@app.route('/tasks', methods=['POST'])
def create_task():
    data = request.get_json()
    new_task = Task(task=data['task'])
    db.session.add(new_task)
    db.session.commit()
    return jsonify({"id": new_task.id, "task": new_task.task}), 201

if __name__ == '__main__':
    app.run(debug=True)