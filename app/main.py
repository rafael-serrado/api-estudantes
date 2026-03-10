from fastapi import FastAPI
from app.database import engine, Base
from app.routers import estudantes_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Estudantes",
    description="API REST para gerenciamento de estudantes usando FastAPI e SQLAlchemy",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"mensagem": "API de estudantes funcionando"}


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(estudantes_router.router)