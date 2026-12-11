import os

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from ranker import rerank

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


def fetch_page(q: str, page: int, headers: dict) -> list[dict]:
    params = {"q": q, "page": page, "page_size": 20}
    r = httpx.get(OPENVERSE_URL, params=params, headers=headers, timeout=15)
    if r.status_code != 200:
        raise HTTPException(
            status_code=r.status_code,
            detail=f"Openverse returned {r.status_code}: {r.text[:200]}",
        )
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
        for x in r.json().get("results", [])
    ]


@app.get("/search")
def search(q: str, page: int = 1, mode: str = "basic"):
    headers = {}
    token = os.getenv("OPENVERSE_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    if mode == "ai":
        items = fetch_page(q, page * 2 - 1, headers) + fetch_page(q, page * 2, headers)
        return rerank(q, items)[:20]
    return fetch_page(q, page, headers)