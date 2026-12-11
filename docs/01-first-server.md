# 01. Virtual Environment & First FastAPI Server

## Overview
Created an isolated Python virtual environment, installed backend dependencies, configured environment variable templates safely, and ran the first FastAPI server.

## What Was Done
1. **Created & Activated Virtual Environment**:
   - Navigated to `~/Documents/image-search-app`.
   - Created `.venv` (`python3 -m venv .venv`) and activated it (`source .venv/bin/activate`).
2. **Installed Backend Packages**:
   - Installed `fastapi[standard]`, `python-dotenv`, and `httpx` via `pip install`.
   - Exported exact dependency versions to `backend/requirements.txt` (`pip freeze > backend/requirements.txt`).
3. **Configured Environment Files Safely**:
   - Created an empty `.env` file at the project root (proceeding without a Pexels API key for now).
   - Verified `.env` is listed in `.gitignore` so secrets are never tracked by Git.
   - Created `.env.example` containing `OPENVERSE_TOKEN=` as a public template.
4. **Built & Ran the First Server**:
   - Created `backend/main.py` with a root `GET /` endpoint returning `{"message": "Hello, Image Search!"}`.
   - Started the development server with `fastapi dev backend/main.py`.
5. **Committed & Pushed Changes**:
   - Documented progress in `docs/01-first-server.md` and pushed with `feat: add first FastAPI server`.

## Verification & Output
- Confirmed `(.venv)` appears in the terminal prompt and `backend/requirements.txt` contains `fastapi`, `httpx`, and `python-dotenv`.
- Confirmed `git status` ignores `.env` and verified on GitHub that `.env` was not uploaded.
- Verified `http://127.0.0.1:8000` returns `{"message": "Hello, Image Search!"}` and `http://127.0.0.1:8000/docs` loads the interactive Swagger UI.