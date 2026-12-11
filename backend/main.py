import os

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

OPENVERSE_URL = "https://api.openverse.org/v1/images/"


@app.get("/")
def root():
    return {"message": "Hello, Image Search!"}


@app.get("/search")
def search(q: str, page: int = 1):
    headers = {}
    token = os.getenv("OPENVERSE_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    params = {"q": q, "page": page, "page_size": 20}
    r = httpx.get(OPENVERSE_URL, params=params, headers=headers, timeout=15)

    if r.status_code != 200:
        raise HTTPException(status_code=r.status_code, detail="Openverse error")

    data = r.json()
    return [
        {
            "id": x["id"],
            "title": x.get("title"),
            "thumbnail": x.get("thumbnail"),
            "url": x.get("url"),
            "creator": x.get("creator"),
            "license": x.get("license"),
            "source_page": x.get("foreign_landing_url"),
        }
        for x in data.get("results", [])
    ]