
from fastapi import APIRouter
from schemas.user_schema import UserCreate

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/")
def create_user(user: UserCreate):
    return {
        "message": "User created",
        "data": user
    }
