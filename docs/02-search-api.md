# 02. Openverse Search API Integration

## Overview
Integrated the Openverse image search API into the FastAPI backend via a new `GET /search` endpoint that queries external images and returns normalized metadata fields.

## What Was Done
1. **Verified Openverse Endpoint via CLI**:
   - Tested `https://api.openverse.org/v1/images/?q=dog&page_size=3` with `curl` and confirmed valid JSON responses containing `results` without needing an initial token.
2. **Selected Openverse Over Pexels**:
   - Pexels API key issuance was unavailable at setup time, so Openverse was adopted as a practical alternative source that supports search queries without blocking initial development.
   - Kept optional `OPENVERSE_TOKEN` support via `python-dotenv` (`os.getenv("OPENVERSE_TOKEN")`) so a token can be added later if rate limits or `401` responses occur.
3. **Implemented `GET /search` in `backend/main.py`**:
   - Added query parameters `q: str` (required search keyword) and `page: int = 1` (default page `1`, fixed `page_size=20`).
   - Sent HTTP GET requests with `httpx.get(..., timeout=15)` and raised `HTTPException` when the upstream status code is not `200`.
   - Filtered each result item down to `id`, `title`, `thumbnail`, `url`, `creator`, `license`, and `source_page`.
4. **Tested & Documented**:
   - Verified `http://127.0.0.1:8000/search?q=dog` and interactive testing via `/docs` (`Try it out`).
   - Recorded this chapter in `docs/02-search-api.md`.

## Verification & Output
- Confirmed `curl` against Openverse returned `results` data.
- Confirmed `GET /search?q=dog` returns HTTP `200` with a JSON list of formatted image metadata objects.
- Confirmed `/docs` displays `/search` and executes requests cleanly through `Try it out`.