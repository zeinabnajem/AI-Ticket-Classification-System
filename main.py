from fastapi import FastAPI
from app.routes.ml_routes import router as ml_router
from app.database import Base, engine

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(
    ml_router
)