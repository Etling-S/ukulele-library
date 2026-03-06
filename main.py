from typing import Annotated

from fastapi import APIRouter, FastAPI, HTTPException, Path
from fastapi.responses import FileResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from ukulele_routes import ukulele_router

app = FastAPI(title="Ukulele Library", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def home():  # returns the frontend html folder
    return FileResponse("./frontend/index.html")


# Router need to be before the mount,
# Otherwise the route can not be found
app.include_router(ukulele_router, tags=["Library"], prefix="/library")
# This mounts frontend to backend
app.mount("/", StaticFiles(directory="frontend"), name="static")
