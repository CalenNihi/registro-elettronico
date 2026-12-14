from flask import Blueprint, Flask
import json

bp = Blueprint("student", __name__)


@bp.route("/all", methods=["GET"])
def get_students():
    students = [
        {"nome": "Mario", "cognome": "Rossi", "data_nascita": "2000-05-12"}
    ]
    return json.dumps(students)

