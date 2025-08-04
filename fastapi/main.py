# main.py
from fastapi import FastAPI, Request, status
from permit import Permit
from pydantic import BaseModel, EmailStr, ValidationError
import os
from dotenv import load_dotenv
from fastapi.responses import JSONResponse

load_dotenv()

app = FastAPI()

class UserIn(BaseModel):
    email: EmailStr
    first_name: str
    last_name: str

class Posts(BaseModel):
    user: str

permit = Permit(
    token=os.getenv("PERMIT_API_KEY"),
    pdp="http://localhost:7766",  # Replace with your PDP URL
)

@app.get("/")
async def root():
    return {"message": "Hello, FastAPI!"}

@app.post("/register")
async def register(user_in: UserIn):
    try:
        user = await permit.api.users.sync(
            {
                "key": user_in.email,
                "email": user_in.email,
                "first_name": user_in.first_name,
                "last_name": user_in.last_name,
            }
        )
        # Assign role as part of registration
        role_assignment = await permit.api.users.assign_role({
            "user": user_in.email,
            "role": "Reader",
            "tenant": "default",
        })
        return {
            "message": "User registered and role assigned",
            "user": user,
            "role_assignment": role_assignment
        }
    except ValidationError as e:
        return JSONResponse(content=e.errors(), status_code=422)
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)

@app.post("/posts")
async def posts(request: Request):
    action = 'create'
    resource = 'Post'
    try:
        data = await request.json()
        check = Posts(**data)
    except ValidationError as e:
        return JSONResponse(content=e.errors(), status_code=422)
    except Exception as e:
        print("Error in posts:", str(e))
        return JSONResponse(content={"error": str(e)}, status_code=500)

    try:
        permitted = await permit.check(check.user, action, resource)
    except Exception as e:
        print("Error during permission check:", str(e))
        return JSONResponse(content={"error": "Permission check failed"}, status_code=500)

    if permitted:
        return {"message": "User is permitted"}
    else:
        return JSONResponse(content={"message": "User is not permitted"}, status_code=403)