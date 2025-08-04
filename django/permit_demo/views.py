# views.py
import os
import json
import asyncio
from django.http import JsonResponse
from dotenv import load_dotenv
from permit import Permit
from pydantic import BaseModel, EmailStr, ValidationError

load_dotenv()

permit = Permit(
    token=os.getenv("PERMIT_API_KEY"),
    pdp="http://localhost:7766",
)

class UserIn(BaseModel):
    email: EmailStr
    first_name: str
    last_name: str
class Posts(BaseModel):
    user: str

# Root endpoint
async def root(request):
    return JsonResponse({"message": "Hello, Permit-Django!"})

# Register a new user
async def register(request):
    try:
        data = json.loads(request.body)
        user = UserIn(**data)
    except ValidationError as e:
        return JsonResponse(e.errors(), status=422, safe=False)

    # Sync user with Permit
    synced = await permit.api.users.sync({
        "key": user.email,
        "email": user.email,
        "first_name": user.first_name,
        "last_name": user.last_name,
    })

    # Assign role as part of registration
    role_assignment = await permit.api.users.assign_role({
        "user": user.email,
        "role": "Reader",
        "tenant": "default",
    })

    return JsonResponse({
        "message": "User registered and role assigned",
        "user": synced.dict() if hasattr(synced, "dict") else vars(synced),
        "role_assignment": role_assignment.dict() if hasattr(role_assignment, "dict") else vars(role_assignment),
    }, status=201)

async def posts(request):
    action = 'create'
    resource = 'Post'
    try:
        data = json.loads(request.body)
        check = Posts(**data)
    except ValidationError as e:
        return JsonResponse(e.errors(), status=422, safe=False)
    except Exception as e:
        print("Error in posts:", str(e))
        return JsonResponse({"error": str(e)}, status=500)

    try:
        permitted = await permit.check(check.user, action, resource)
    except Exception as e:
        print("Error during permission check:", str(e))
        return JsonResponse({"error": "Permission check failed"}, status=500)

    if permitted:
        return JsonResponse({"message": "User is permitted"})
    else:
        return JsonResponse({"message": "User is not permitted"}, status=403)
