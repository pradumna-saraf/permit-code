# app.py
from flask import Flask, request, jsonify
from permit import Permit
import os
import asyncio
from pydantic import BaseModel, EmailStr, ValidationError

app = Flask(__name__)

permit = Permit(
    token=os.getenv("PERMIT_API_KEY"),
    pdp=os.getenv("PDP_URL", ""),
)

class UserIn(BaseModel):
    email: EmailStr
    first_name: str
    last_name: str

@app.route("/", methods=["GET"])
def root():
    return jsonify({"message": "Hello, Flask with Permit!"})

@app.route("/register", methods=["POST"])
def register():
    try:
        user_in = UserIn(**request.get_json())
    except ValidationError as e:
        return jsonify(e.errors()), 422

    # Sync user with Permit
    user = asyncio.run(permit.api.users.sync({
        "key": user_in.email,
        "email": user_in.email,
        "first_name": user_in.first_name,
        "last_name": user_in.last_name,
    }))

    # Assign Reader role to the user in the 'default' tenant
    role_assignment = asyncio.run(permit.api.users.assign_role({
        "user": user_in.email,
        "role": "Reader",
        "tenant": "default",
    }))

    return jsonify({
        "message": "User registered and role assigned",
        "user": user.dict() if hasattr(user, "dict") else user.__dict__,
        "role_assignment": role_assignment.dict() if hasattr(role_assignment, "dict") else role_assignment,
    }), 201

class Posts(BaseModel):
    user: str


@app.route("/posts", methods=["POST"])
def posts():
    action = 'create'
    resource = 'Post'
    try:
        check = Posts(**request.get_json())
    except ValidationError as e:
        return jsonify(e.errors()), 422

    permitted = asyncio.run(permit.check(check.user, action, resource))
    if permitted:
        return jsonify({"message": "User is permitted"})
    else:
        return jsonify({"message": "User is not permitted"}), 403

if __name__ == "__main__":
    app.run(debug=True, port=8000)