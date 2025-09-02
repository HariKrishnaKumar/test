from fastapi import APIRouter

router = APIRouter()

@router.get("/users")
def get_users():
    return {"users": ["John", "Jane", "Bob"]}

@router.post("/users")
def create_user(name: str, email: str):
    return {"message": f"User {name} created with email {email}"}
