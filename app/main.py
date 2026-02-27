from fastapi import FastAPI
from app.routers.blog import router as blog_router
from app.db.session import engine
from app.db.models import Base

app = FastAPI(title="Blogicum API", version="0.1.0")


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


app.include_router(blog_router, prefix="/api/v1", tags=["blog"])


@app.get("/api/v1/health")
def health():
    return {"status": "ok"}
