from contextlib import asynccontextmanager
from typing import Union

from fastapi import FastAPI
from src.api.db.session import init_db
from fastapi.middleware.cors import CORSMiddleware
from src.api.events import router as event_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # before app startup up
    init_db()
    yield
    # clean up


app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET","POST"],
    allow_credntials=["*"]
)

app.include_router(event_router, prefix='/api/events')
# /api/events


@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/health")
def read_api_health():
    return {"status": "ok"}