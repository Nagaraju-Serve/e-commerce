
from fastapi import FastAPI
from routes.product_routes import router as product_router
from routes.user_routes import router as user_router
from core.database import Base, engine

app = FastAPI(title="E-Commerce FastAPI")

Base.metadata.create_all(bind=engine)

app.include_router(product_router)
app.include_router(user_router)

@app.get("/")
def home():
    return {"message": "E-Commerce FastAPI Running"}
