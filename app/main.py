from fastapi import FastAPI
from app.routes import items

app = FastAPI(
    title="API de Items",
    description="Esta API permite consultar información sobre items de ejemplo.",
    version="1.0.0"
)

app.include_router(items.router)
