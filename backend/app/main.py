from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import models  # noqa: F401  (registers the tables)
from app.database import Base, engine
from app.routes import jobs


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)   # creates tables on first run
    yield


app = FastAPI(
    title="Hyra API",
    description="Your AI interviewer. Reads the resume, asks the right questions, sounds human.",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(jobs.router)


@app.get("/", tags=["Health"])
def health():
    return {"app": "Hyra", "status": "running"}