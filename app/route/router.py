from fastapi import APIRouter

from app.route.dto.schema import CreateUserRequest, UserResponse
from app.services.service import UserService

import json
from pathlib import Path
import os

router = APIRouter(prefix="/users", tags={"users"})


@router.post("/data", response_model=UserResponse, status_code=201)
def create_user(body: CreateUserRequest) -> UserResponse:
    user = UserService()  

    filename = os.getenv("JSON_FILE", "user01.json")

    BASE_DIR = Path(__file__).parent.parent  

    JSON_PATH = BASE_DIR / "ml" / filename

    with open(JSON_PATH, "r", encoding="utf-8") as f:
        dataJs = json.load(f)
        print("dataJs", dataJs)


    return {
        "user": user.create_user(body),
        "info": dataJs
        }