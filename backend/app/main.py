from fastapi import FastAPI
from app.api.routes import router
from app.db.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Multi Agent System")

app.include_router(router)

@app.get("/")
def root():
    return {
        "message": "multi-agent-system running"
    }
