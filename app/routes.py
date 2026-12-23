
from flask import Blueprint, jsonify, request

from app import db
from app.models import Todo

main = Blueprint("main", __name__)


@main.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Todo API is running"}), 200


@main.route("/todos", methods=["GET"])
def get_todos():
    todos = Todo.query.all()

    return jsonify([
        {
            "id": todo.id,
            "title": todo.title,
            "completed": todo.completed
        }
        for todo in todos
    ]), 200


@main.route("/todos", methods=["POST"])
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


@main.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todo(todo_id):
    todo = db.session.get(Todo, todo_id)

    if todo is None:
        return jsonify({"error": "Todo not found"}), 404

    data = request.get_json(silent=True) or {}

    if "title" in data:
        todo.title = data["title"]

    if "completed" in data:
        todo.completed = data["completed"]

    db.session.commit()

    return jsonify({
        "id": todo.id,
        "title": todo.title,
        "completed": todo.completed
    }), 200


@main.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    todo = db.session.get(Todo, todo_id)

    if todo is None:
        return jsonify({"error": "Todo not found"}), 404

    db.session.delete(todo)
    db.session.commit()

    return jsonify({"message": "Todo deleted successfully"}), 200
