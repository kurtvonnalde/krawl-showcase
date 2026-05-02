from fastapi import FastAPI
from app.routes import product_routes, seller_routes


app = FastAPI()

app.include_router(product_routes.router, prefix="/products", tags=["Products"])
app.include_router(seller_routes.router, prefix="/sellers", tags=["Sellers"])
