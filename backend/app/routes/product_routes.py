from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_products():
    return {"message": "List of products"}

@router.post("/")
def create_product():
    return {"message": "Product created"}
