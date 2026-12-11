# 03. Search Frontend & CORS Configuration

## Overview
Built a lightweight browser search interface (`index.html`, `style.css`, `app.js`) served on port `5500` and enabled CORS on the FastAPI backend so the frontend can fetch image search results from port `8000`.

## What Was Done
1. **Created Frontend Files in `frontend/`**:
   - `frontend/index.html`: Added the search form (`#search-form`), input (`#query`), status area (`#status`), results container (`#results`), stylesheet link, and script tag.
   - `frontend/style.css`: Styled the container layout, flex search bar, responsive grid for result cards, and cropped thumbnails.
   - `frontend/app.js`: Handled form submission, called `http://127.0.0.1:8000/search?q=...` via `fetch`, and rendered `figure` cards with `img` and source links.
2. **Enabled CORS in `backend/main.py`**:
   - Added `CORSMiddleware` allowing `GET` requests from `http://127.0.0.1:5500` and `http://localhost:5500`.
3. **Ran & Verified Full Flow**:
   - Started FastAPI in one terminal (`fastapi dev backend/main.py`) and served `frontend/` on port `5500` in a second terminal (`python3 -m http.server 5500 --directory frontend`).
   - Tested searching for `dog` in the browser at `http://127.0.0.1:5500`.

## Interaction Flow (Customer, Waiter & Warehouse Analogy)
Think of the **Frontend (Browser)** as a **customer**, the **FastAPI Backend** as a **waiter**, and **Openverse** as the **warehouse**:

```text
[Customer: Browser UI @ :5500]
   │  1. Types query (e.g. "dog") and submits form
   ▼
[Waiter: FastAPI @ :8000/search]  <── CORS allows :5500 -> :8000
   │  2. Requests images from Openverse API
   ▼
[Warehouse: Openverse API]
   │  3. Returns raw image results
   ▼
[Waiter: FastAPI @ :8000/search]
   │  4. Filters & returns clean JSON list
   ▼
[Customer: Browser UI @ :5500]
   └─ 5. Renders photo cards & source links
```

## Verification & Output
- Confirmed `http://127.0.0.1:5500` loads the Image Search page and styles.
- Confirmed searching `dog` displays image cards without CORS or fetch errors in the browser console (`Command + Option + J`).