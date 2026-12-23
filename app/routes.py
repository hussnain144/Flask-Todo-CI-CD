
from flask import Blueprint, request, jsonify
from app import db
from app.models import Todo

todo_bp = Blueprint("todos", __name__)


@todo_bp.route("/")
def home():
    return jsonify({"message": "Todo API is running"})


@todo_bp.route("/todos", methods=["GET"])
def get_todos():
    todos = Todo.query.all()
    return jsonify([
        {
            "id": todo.id,
            "title": todo.title,
            "completed": todo.completed
        }
        for todo in todos
    ])


@todo_bp.route("/todos", methods=["POST"])
def add_todo():
    data = request.get_json(silent=True) or {}
    title = data.get("title", "").strip()

    if not title:
        return jsonify({"error": "Title is required"}), 400

    todo = Todo(title=title)
    db.session.add(todo)
    db.session.commit()

    return jsonify({
        "id": todo.id,
        "title": todo.title,
        "completed": todo.completed
    }), 201


@todo_bp.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todo(todo_id):
    todo = db.session.get(Todo, todo_id)

    if not todo:
        return jsonify({"error": "Todo not found"}), 404

    data = request.get_json(silent=True) or {}

    if "title" in data:
        title = data["title"].strip()
        if not title:
            return jsonify({"error": "Title cannot be empty"}), 400
        todo.title = title

    if "completed" in data:
        if not isinstance(data["completed"], bool):
            return jsonify({"error": "Completed must be boolean"}), 400
        todo.completed = data["completed"]

    db.session.commit()

    return jsonify({"message": "Todo updated successfully"})


@todo_bp.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    todo = db.session.get(Todo, todo_id)

    if not todo:
        return jsonify({"error": "Todo not found"}), 404

    db.session.delete(todo)
    db.session.commit()

    return jsonify({"message": "Todo deleted successfully"})
