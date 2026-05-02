from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_sellers():
    return {"message": "List of sellers"}

@router.post("/")
def create_seller():
    return {"message": "Seller created"}
