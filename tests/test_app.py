
import pytest
from app import create_app, db
from app.models import Todo


@pytest.fixture
def client():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite://",
    })

    with app.test_client() as client:
        with app.app_context():
            db.drop_all()
            db.create_all()

        yield client

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200


def test_add_todo(client):
    response = client.post(
        "/todos",
        json={"title": "Complete assignment"}
    )
    assert response.status_code == 201


def test_get_todos(client):
    client.post("/todos", json={"title": "Study Docker"})
    response = client.get("/todos")

    assert response.status_code == 200
    assert len(response.json) == 1


def test_update_todo(client):
    client.post("/todos", json={"title": "Learn Flask"})

    response = client.put(
        "/todos/1",
        json={"completed": True}
    )

    assert response.status_code == 200


def test_delete_todo(client):
    client.post("/todos", json={"title": "Delete me"})

    response = client.delete("/todos/1")

    assert response.status_code == 200


def test_add_empty_todo(client):
    response = client.post("/todos", json={"title": ""})

    assert response.status_code == 400


def test_todo_not_found(client):
    response = client.delete("/todos/999")

    assert response.status_code == 404
